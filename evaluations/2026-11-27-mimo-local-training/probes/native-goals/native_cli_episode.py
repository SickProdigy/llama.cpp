"""One isolated native CLI goal; caller owns GPU/services and freezes inputs.

No retry, model selection, grading, provider reconfiguration or auto-resume.
Raw terminal output is opaque after goal submission. Only native goal metadata
and the qualified observer's boolean result flags determine runtime stops.
"""
from __future__ import annotations

import errno
import fcntl
import json
import os
from pathlib import Path
import pty
import re
import select
import signal
import sqlite3
import struct
import subprocess
import termios
import time


def goal_rows(profile):
    """Read only goal metadata, never session messages or model reasoning."""
    rows = []
    for path in [Path(profile) / 'state.db']:
        if not path.is_file() or path.suffix not in {'.db', '.sqlite', '.sqlite3'}:
            continue
        try:
            with sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True, timeout=.2) as db:
                for (table,) in db.execute("SELECT name FROM sqlite_master WHERE type='table'"):
                    quoted = '"' + table.replace('"', '""') + '"'
                    columns = [row[1] for row in db.execute('PRAGMA table_info(' + quoted + ')')]
                    key = next((v for v in ('key', 'meta_key', 'name') if v in columns), None)
                    value = next((v for v in ('value', 'value_json', 'data') if v in columns), None)
                    if not key or not value:
                        continue
                    query = f'SELECT "{key}","{value}" FROM {quoted} WHERE "{key}" LIKE ?'
                    for name, encoded in db.execute(query, ('goal:%',)):
                        try:
                            state = json.loads(encoded)
                            if isinstance(state, str):
                                state = json.loads(state)
                            if isinstance(state, dict) and 'goal' in state and 'status' in state:
                                rows.append({'key': name, 'state': state})
                        except (ValueError, TypeError):
                            pass
        except sqlite3.Error:
            pass
    return rows


def current_goal_rows(profile, rows):
    """Follow one native compression lineage; unrelated goals remain an error.

    Native migration copies the goal onto a child session before clearing its
    parent's goal. Both records are legitimate, and can briefly both be active.
    Session parent links and compression end reasons provide the authority.
    """
    if len(rows) <= 1:
        return rows
    keys = [row['key'].removeprefix('goal:') for row in rows]
    if len(set(keys)) != len(keys):
        raise ValueError('Duplicate goal metadata keys')
    path = (Path(profile) / 'state.db').resolve()
    with sqlite3.connect(path.as_uri() + '?mode=ro', uri=True) as db:
        sessions = {ident: (parent, reason) for ident, parent, reason in db.execute(
            'SELECT id,parent_session_id,end_reason FROM sessions')}
    candidates = []
    for leaf in keys:
        lineage = set()
        cursor = leaf
        while cursor is not None:
            if cursor in lineage:
                raise ValueError('Native session lineage cycle')
            lineage.add(cursor)
            if cursor not in sessions:
                break
            parent = sessions[cursor][0]
            if parent is not None and (parent not in sessions or sessions[parent][1] != 'compression'):
                break
            cursor = parent
        if set(keys) <= lineage:
            candidates.append(leaf)
    if len(candidates) != 1:
        raise ValueError('Ambiguous unrelated native goals')
    fingerprints = {(row['state'].get('goal'), row['state'].get('created_at'),
                     row['state'].get('max_turns')) for row in rows}
    if len(fingerprints) != 1:
        raise ValueError('Goal identity changed across compression lineage')
    return [rows[keys.index(candidates[0])]]


def turn_metadata(path):
    if not path.exists():
        return []
    # Ignore only an incomplete final append; malformed completed records fail closed.
    raw = path.read_bytes()
    lines = raw.split(b'\n')[:-1]
    return [json.loads(line) for line in lines if line]


def run_episode(*, profile, workspace, output, observer, goal=None, resume=None,
                public_gates=(), timeout=1800, startup_delay=40):
    profile, workspace, output, observer = map(lambda p: Path(p).resolve(),
                                               (profile, workspace, output, observer))
    if not profile.is_dir() or not workspace.is_dir() or not observer.is_file():
        raise ValueError('Profile, workspace and qualified observer must exist')
    if output.exists():
        raise ValueError('Output must be fresh; no conversation replay')
    if bool(goal) == bool(resume):
        raise ValueError('Provide one fresh goal or one explicit paused-session resume')
    if goal and any(ord(c) < 32 or ord(c) == 127 for c in goal):
        raise ValueError('Freeze a single-line goal without terminal control characters')
    if public_gates and not resume:
        raise ValueError('Public gate setup currently requires a paused native session')
    for command in public_gates:
        if not command or any(ord(c) < 32 or ord(c) == 127 for c in command):
            raise ValueError('Invalid gate command')
    if timeout <= startup_delay or startup_delay < 0:
        raise ValueError('Invalid wall/startup budget')
    existing = current_goal_rows(profile, goal_rows(profile))
    if goal and existing:
        raise ValueError('Fresh goal requires a profile without prior goals')
    if resume and (len(existing) != 1 or existing[0]['key'] != 'goal:' + resume or existing[0]['state']['status'] != 'paused'):
        raise ValueError('Resume requires exactly the declared paused native goal')
    if public_gates and existing[0]['state'].get('gates'):
        raise ValueError('Gate qualification requires an initially empty gate list')
    output.mkdir(mode=0o700)
    metadata_path = output / 'turn-metadata.jsonl'
    # Observer path/output are supplied explicitly; installed source remains untouched.
    bootstrap = ("import os,site,sys,runpy;sys.argv[0]='hermes';"
                 "site.addsitedir('/opt/hermes/.venv/lib/python3.14/site-packages');"
                 f"runpy.run_path({str(observer)!r});"
                 "from hermes_cli.main import main;sys.exit(main())")
    argv = ['/opt/hermes/.venv/bin/python', '-P', '-c', bootstrap,
            'chat', '--cli', '--in', str(workspace), '--accept-hooks']
    if resume:
        argv += ['--resume', resume]
    env = dict(os.environ, PYTHONPATH='/opt/hermes:/opt/hermes/.venv/lib/python3.14/site-packages',
               HOME=str(profile), HERMES_HOME=str(profile), TERMINAL_CWD=str(workspace),
               HERMES_WRITE_SAFE_ROOT=f'{workspace}:{profile}/cache/scratch',
               HERMES_EPISODE_METADATA=str(metadata_path), TERM='xterm-256color',
               PROMPT_TOOLKIT_NO_CPR='1')
    master, slave = pty.openpty()
    fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack('HHHH', 40, 160, 0, 0))

    def child_setup():
        os.setsid()
        fcntl.ioctl(0, termios.TIOCSCTTY, 0)

    process = None
    status, error = 'wall_deadline', None
    started = time.monotonic()
    startup = bytearray()
    sent = []
    submitted = False
    resume_pending = bool(resume)
    resume_before = existing[0]['state'] if resume else None
    last_input = 0
    pending_gate = None
    next_gate = 0
    rows, metadata = [], []
    old_handlers = {}

    def interrupted(signum, frame):
        raise InterruptedError(f'Controller signal {signum}')

    try:
        for signum in (signal.SIGINT, signal.SIGTERM):
            old_handlers[signum] = signal.signal(signum, interrupted)
        process = subprocess.Popen(argv, stdin=slave, stdout=slave, stderr=slave,
                                   env=env, cwd=workspace, preexec_fn=child_setup)
        os.close(slave)
        slave = None
        os.set_blocking(master, False)
        (output / 'launch.json').write_text(json.dumps({'argv': argv, 'pid': process.pid,
                                                       'resume': resume, 'timeout': timeout}, indent=2))
        with (output / 'console.opaque').open('xb') as console:
            while time.monotonic() - started < timeout:
                readable, _, _ = select.select([master], [], [], .1)
                if readable:
                    try:
                        chunk = os.read(master, 65536)
                    except OSError as exc:
                        if exc.errno != errno.EIO:
                            raise
                        chunk = b''
                    console.write(chunk)
                    console.flush()
                    if console.tell() > 64 * 1024**2:
                        status = 'terminal_capture_limit'
                        break
                    if not submitted:
                        startup.extend(chunk)
                        startup = startup[-65536:]
                rows = current_goal_rows(profile, goal_rows(profile))
                metadata = turn_metadata(metadata_path)
                if any(row.get('failed') or row.get('native_failed_flag') for row in metadata):
                    status = 'native_failed_turn'
                    break
                if any(row.get('interrupted') for row in metadata):
                    status = 'native_interrupted_turn'
                    break
                if not submitted:
                    clean = re.sub(r'\x1b\[[0-?]*[ -/]*[@-~]', '', startup.decode(errors='replace'))
                    ready = ('No active goal' in clean if goal else
                             any(line.startswith('  ⏸ Goal (paused') for line in clean.splitlines()))
                    if not sent and time.monotonic() - started > startup_delay:
                        os.write(master, b'/goal status\r')
                        sent.append('read-only status')
                        last_input = time.monotonic()
                    elif ready and time.monotonic() - last_input >= 2:
                        if pending_gate is not None:
                            if len(rows) == 1 and len(rows[0]['state'].get('gates', [])) > pending_gate:
                                pending_gate = None
                                next_gate += 1
                        elif next_gate < len(public_gates):
                            pending_gate = next_gate
                            os.write(master, ('/goal gate add ' + public_gates[next_gate] + '\r').encode())
                            sent.append('public gate add')
                            last_input = time.monotonic()
                        else:
                            command = '/goal -- ' + goal if goal else '/goal resume'
                            os.write(master, (command + '\r').encode())
                            sent.append('fresh goal' if goal else 'explicit goal resume')
                            submitted = True
                            startup.clear()
                else:
                    if len(rows) > 1:
                        raise ValueError('Ambiguous goal state')
                    if resume_pending and rows and rows[0]['state'] != resume_before:
                        resume_pending = False
                    if not resume_pending and rows and rows[0]['state']['status'] in {'done', 'paused', 'cleared'}:
                        status = 'native_goal_' + rows[0]['state']['status']
                        break
                if process.poll() is not None:
                    status = 'native_cli_exit'
                    break
    except BaseException as exc:
        status, error = 'controller_error', type(exc).__name__ + ': ' + str(exc)
    finally:
        # A second external signal must not bypass child cleanup.
        for signum in old_handlers:
            signal.signal(signum, signal.SIG_IGN)
        if process is not None and process.poll() is None:
            os.killpg(process.pid, signal.SIGTERM)
            try:
                process.wait(10)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.wait()
        os.close(master)
        if slave is not None:
            os.close(slave)
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
    result = {'status': status, 'error': error, 'goal_submitted': submitted, 'sent': sent,
              'goal_rows': rows, 'turn_metadata': metadata,
              'resume_acknowledged': bool(resume) and not resume_pending,
              'elapsed_seconds': time.monotonic() - started,
              'CLI_exit': None if process is None else process.returncode,
              'operator_stopped_idle_UI': submitted and status.startswith('native_goal_')}
    (output / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
    return result


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', required=True)
    args = parser.parse_args()
    config = json.loads(Path(args.config).read_text())
    result = run_episode(**config)
    print(json.dumps({'status': result['status'], 'goal_submitted': result['goal_submitted']}), flush=True)
    return {'native_goal_done': 0, 'native_goal_paused': 2, 'native_goal_cleared': 2,
            'native_failed_turn': 3, 'native_interrupted_turn': 3, 'wall_deadline': 124}.get(result['status'], 1)


if __name__ == '__main__':
    raise SystemExit(main())
