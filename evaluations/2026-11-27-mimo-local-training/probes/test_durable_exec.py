import json
from pathlib import Path
import tempfile
import time
import unittest
import subprocess
import sys

from durable_exec import WRAPPER, inspect_same_exec, load_journal, observe, start_once


class Engine:
    api_version = 'fake'

    def __init__(self):
        self.calls = []
        self.running = True
        self.exit_code = None
        self.command = None
        self.fail_start = False

    def request(self, method, path, body=None):
        self.calls.append((method, path))
        if path.endswith('/exec'):
            self.command = body['Cmd']
            return {'Id': 'exec-one'}
        if path.endswith('/start'):
            if self.fail_start:
                raise TimeoutError('Accepted start may have lost its reply')
            return None
        if '/exec/' in path:
            return {'ContainerID': 'container-one', 'Running': self.running,
                    'ExitCode': self.exit_code,
                    'ProcessConfig': {'entrypoint': self.command[0], 'arguments': self.command[1:]}}
        if '/stop?' in path:
            self.running = False
            self.exit_code = 143
            return None
        return {'Id': 'container-one', 'State': {'Running': True}}


class DurableExecTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.journal = Path(self.temp.name) / 'journal.json'
        self.output = Path(self.temp.name) / 'terminal.json'
        self.engine = Engine()

    def start(self, seconds=30):
        return start_once(self.engine, self.journal, 'container-one', ['example', 'literal'],
                          '/data/input', '/data/output', time.time() + seconds)

    def test_existing_journal_refuses_command_replay(self):
        self.start()
        before = list(self.engine.calls)
        with self.assertRaises(FileExistsError):self.start()
        self.assertEqual(before, self.engine.calls)

    def test_ambiguous_start_is_never_retried(self):
        self.engine.fail_start = True
        with self.assertRaises(TimeoutError):self.start()
        self.assertEqual(load_journal(self.journal)['phase'], 'start-requested')
        self.engine.running = False;self.engine.exit_code = 0
        result = observe(self.engine, self.journal, self.output, interval=0)
        self.assertEqual(result['exit_code'], 0)
        self.assertEqual(sum(p.endswith('/start') for _, p in self.engine.calls), 1)

    def test_observer_recovers_terminal_without_starting_again(self):
        self.start();self.engine.running = False;self.engine.exit_code = 7
        self.engine.calls.clear()
        result = observe(self.engine, self.journal, self.output, interval=0)
        self.assertEqual(result['exit_code'], 7)
        self.assertTrue(all(method == 'GET' for method, _ in self.engine.calls))

    def test_wrong_container_cannot_be_observed_or_stopped(self):
        value = self.start();value['container_id'] = 'unrelated'
        with self.assertRaises(ValueError):inspect_same_exec(self.engine, value)
        self.assertFalse(any('/stop?' in p for _, p in self.engine.calls))

    def test_changed_command_is_rejected(self):
        value = self.start();self.engine.command[-1] = '/different-output'
        with self.assertRaises(ValueError):inspect_same_exec(self.engine, value)

    def test_absolute_deadline_is_not_reset_by_new_observer(self):
        self.start();value = load_journal(self.journal);value['deadline_epoch'] = time.time() - 1
        self.journal.write_text(json.dumps(value))
        result = observe(self.engine, self.journal, self.output, interval=0)
        self.assertEqual(result['interruption'], 'absolute-deadline')
        self.assertEqual(result['exit_code'], 143)

    def test_resource_guard_stops_only_journal_container(self):
        self.start()
        result = observe(self.engine, self.journal, self.output, interval=0, guard=lambda:'RAM-limit')
        self.assertEqual(result['interruption'], 'RAM-limit')
        self.assertIn(('POST', '/containers/container-one/stop?t=1'), self.engine.calls)

    def test_guard_reason_survives_observer_loss_after_stop(self):
        value = self.start()
        Path(str(self.output)+'.stop-request.json').write_text(json.dumps({
            'container_id':value['container_id'],'exec_id':value['exec_id'],'reason':'RAM-limit'}))
        self.engine.running=False;self.engine.exit_code=143
        result=observe(self.engine,self.journal,self.output,interval=0)
        self.assertEqual(result['interruption'],'RAM-limit')

    def test_terminal_receipt_cannot_be_overwritten(self):
        self.start();self.output.write_text('preserved evidence')
        with self.assertRaises(FileExistsError):observe(self.engine,self.journal,self.output)
        self.assertEqual(self.output.read_text(),'preserved evidence')

    def test_real_wrapper_preserves_exit_and_signal_status(self):
        source=Path(self.temp.name)/'input';source.write_text('fixture')
        output=Path(self.temp.name)/'output'
        for code,expected in [('raise SystemExit(0)',0),('raise SystemExit(7)',7),
                              ('import os,signal;os.kill(os.getpid(),signal.SIGTERM)',143)]:
            with self.subTest(expected=expected):
                result=subprocess.run([sys.executable,'-c',WRAPPER,
                    json.dumps([sys.executable,'-c',code]),str(source),str(output)])
                self.assertEqual(result.returncode,expected)


if __name__ == '__main__':unittest.main()
