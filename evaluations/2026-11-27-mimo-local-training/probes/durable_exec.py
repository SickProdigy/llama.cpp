"""Journal one Docker exec, then observe that same exec across client loss.

This module does not start models, grant forge access, restore services or retry
commands. The owning experiment remains responsible for its resource guards and
cleanup. Journal files must live outside the actor's writable mounts.
"""
from __future__ import annotations

import argparse
import hashlib
from http import client as docker_http
import json
import os
from pathlib import Path
import socket
import time


WRAPPER = """import json,subprocess,sys
from pathlib import Path
argv=json.loads(sys.argv[1])
with open(sys.argv[2],'rb') as source, open(sys.argv[3],'ab',buffering=0) as output:
    result=subprocess.run(argv,stdin=source,stdout=output,stderr=subprocess.STDOUT)
raise SystemExit(result.returncode if result.returncode >= 0 else 128 - result.returncode)
"""


def atomic_json(path, value):
    path = Path(path)
    temporary = path.with_name(path.name + '.tmp')
    with temporary.open('w') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(path)


class Docker:
    def __init__(self, socket_path='/var/run/docker.sock', api_version='v1.52'):
        self.socket_path = socket_path
        self.api_version = api_version

    def request(self, method, path, body=None):
        connection = docker_http.HTTPConnection('localhost', timeout=30)
        connection.sock = socket.socket(socket.AF_UNIX)
        connection.sock.settimeout(30)
        try:
            connection.sock.connect(self.socket_path)
            connection.request(method, '/' + self.api_version + path,
                               body=None if body is None else json.dumps(body),
                               headers={'Content-Type': 'application/json', 'Connection': 'close'})
            response = connection.getresponse()
            raw = response.read()
            if not 200 <= response.status < 300:
                # Do not include arbitrary engine response contents or credentials.
                raise RuntimeError(f'Docker {method} {path.split("?")[0]} returned HTTP {response.status}')
            return json.loads(raw) if raw else None
        finally:
            connection.close()


def load_journal(path):
    value = json.loads(Path(path).read_text())
    if value.get('format') != 1 or not value.get('exec_id') or not value.get('container_id'):
        raise ValueError('Invalid exec journal')
    return value


def start_once(engine, journal, container_id, argv, stdin_path, stdout_path,
               deadline_epoch, python='/opt/hermes/.venv/bin/python', cwd='/workspace'):
    """Create/start exactly once; ambiguous starts are retained and never retried."""
    journal = Path(journal)
    if not argv or not all(isinstance(x, str) for x in argv):
        raise ValueError('Nonempty string argv required')
    if deadline_epoch <= time.time():
        raise ValueError('Deadline already expired')
    # Reserve before making any engine mutation; existing/partial journals refuse replay.
    with journal.open('x') as stream:
        stream.write(json.dumps({'format': 1, 'phase': 'reserving'}) + '\n')
        stream.flush()
        os.fsync(stream.fileno())
    container = engine.request('GET', f'/containers/{container_id}/json')
    if container['Id'] != container_id or not container['State']['Running']:
        raise ValueError('Exact running container identity required')
    command = [python, '-B', '-c', WRAPPER, json.dumps(argv), stdin_path, stdout_path]
    created = engine.request('POST', f'/containers/{container_id}/exec', {
        'AttachStdin': False, 'AttachStdout': False, 'AttachStderr': False,
        'Tty': False, 'WorkingDir': cwd, 'Cmd': command})
    value = {'format': 1, 'container_id': container_id, 'exec_id': created['Id'],
             'phase': 'created', 'created_epoch': time.time(), 'deadline_epoch': deadline_epoch,
             'python': python, 'stdin_path': stdin_path, 'stdout_path': stdout_path,
             'command_sha256': hashlib.sha256(json.dumps(command).encode()).hexdigest(),
             'api_version': getattr(engine, 'api_version', None)}
    atomic_json(journal, value)
    value['phase'] = 'start-requested'
    atomic_json(journal, value)
    # Do not retry on timeout/disconnect: the engine may have accepted this start.
    engine.request('POST', f'/exec/{created["Id"]}/start', {'Detach': True, 'Tty': False})
    value['phase'] = 'started'
    atomic_json(journal, value)
    return value


def inspect_same_exec(engine, value):
    state = engine.request('GET', f'/exec/{value["exec_id"]}/json')
    if state['ContainerID'] != value['container_id']:
        raise ValueError('Exec/container identity mismatch')
    process = state['ProcessConfig']
    command = [process['entrypoint'], *process.get('arguments', [])]
    digest = hashlib.sha256(json.dumps(command).encode()).hexdigest()
    if digest != value['command_sha256']:
        raise ValueError('Exec command differs from journal')
    return state


def observe(engine, journal, output, *, interval=1, guard=None):
    """Observe only: never creates/starts an exec, including after client failure."""
    value = load_journal(journal)
    if Path(output).exists():
        raise FileExistsError('Refusing to replace an existing terminal receipt')
    if value['phase'] not in {'start-requested', 'started'}:
        raise ValueError('Journal does not describe an attempted start')
    if value.get('api_version') != getattr(engine, 'api_version', None):
        raise ValueError('Use the journaled Docker API version')
    interrupted = None
    stop_path = Path(str(output) + '.stop-request.json')
    if stop_path.exists():
        previous = json.loads(stop_path.read_text())
        if (previous['container_id'], previous['exec_id']) != (value['container_id'], value['exec_id']):
            raise ValueError('Stop receipt belongs to a different exec')
        interrupted = previous['reason']
    while True:
        state = inspect_same_exec(engine, value)
        if not state['Running']:
            if state.get('ExitCode') is None:
                raise RuntimeError('Exec start/terminal state is ambiguous; never automatically retry')
            result = {'terminal': True, 'exec_id': value['exec_id'],
                      'container_id': value['container_id'], 'exit_code': state['ExitCode'],
                      'interruption': interrupted, 'new_exec_requests': 0,
                      'deadline_epoch': value['deadline_epoch'], 'observed_epoch': time.time()}
            atomic_json(output, result)
            return result
        reason = interrupted or (guard() if guard else None)
        if time.time() >= value['deadline_epoch']:
            reason = reason or 'absolute-deadline'
        if reason:
            container = engine.request('GET', f'/containers/{value["container_id"]}/json')
            if container['Id'] != value['container_id']:
                raise ValueError('Refusing to stop a different container')
            interrupted = str(reason)
            if not stop_path.exists():
                atomic_json(stop_path, {'container_id': value['container_id'],
                                       'exec_id': value['exec_id'], 'reason': interrupted,
                                       'epoch': time.time()})
            if container['State']['Running']:
                engine.request('POST', f'/containers/{value["container_id"]}/stop?t=1')
        time.sleep(interval)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('journal', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--socket', default='/var/run/docker.sock')
    parser.add_argument('--api-version', default='v1.52')
    args = parser.parse_args()
    result = observe(Docker(args.socket, args.api_version), args.journal, args.output)
    print(json.dumps(result))


if __name__ == '__main__':
    main()
