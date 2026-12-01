from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from supervised_episode import Episode, SupervisorInterrupted


class Engine:
    api_version = 'fake'

    def __init__(self):
        self.calls = []
        self.lose_create_reply = False

    def request(self, method, path, body=None):
        self.calls.append((method, path, body))
        if path.startswith('/containers/create'):
            if self.lose_create_reply:
                raise TimeoutError('Accepted create lost reply')
            return {'Id': 'actor-id'}
        return None


class Fixture(Episode):
    def __init__(self, directory):
        super().__init__(directory, docker_cli_sha256='unused', engine=Engine())
        self.states = {}
        self.cli_calls = []
        self.inspects = []

    def inspect(self, ident):
        self.inspects.append(ident)
        actor = ident in ('actor-id', 'actor-name')
        service_id = 'service-id' if ident in ('owner', 'service-id') else ident.removesuffix('-id') + '-id'
        return {'Id': 'actor-id' if actor else service_id, 'Image': 'pinned-image',
                'Config': {'Labels': {'hermes.supervised.episode': self.token}},
                'HostConfig': {}, 'Mounts': [], 'State': {
                    'Running': True if actor else self.states.get(service_id, True)}}

    def cli(self, *args):
        self.cli_calls.append(args)
        if args[0] == 'stop':self.states[args[-1]] = False
        if args[0] == 'start':self.states[args[-1]] = True
        return ''


class EpisodeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.episode = Fixture(Path(self.temp.name) / 'run')

    def test_cleanup_logs_failure_still_removes_actor_and_restores_service(self):
        e = self.episode;e.pause('owner');e.owned['actor-name'] = 'actor-id'
        with patch('supervised_episode.subprocess.run', side_effect=TimeoutError('log timeout')):
            with self.assertRaises(RuntimeError):e.close()
        self.assertIn(('DELETE', '/containers/actor-id?force=true&v=true', None), e.engine.calls)
        self.assertTrue(e.states.get('service-id', True))
        self.assertIn(('start', 'service-id'), e.cli_calls)

    def test_signal_during_cleanup_does_not_interrupt_restoration(self):
        e = self.episode;e.pause('owner');e.cleaning = True
        e._signal(15, None);e.close()
        self.assertTrue(e.states.get('service-id', True))
        self.assertEqual(e.signals, [15])

    def test_signal_before_cleanup_unwinds_through_finally(self):
        e = self.episode;e.pause('owner')
        with self.assertRaises(SupervisorInterrupted):
            try:e._signal(15, None)
            finally:e.close()
        self.assertTrue(e.states.get('service-id', True))

    def test_accepted_create_reply_loss_is_adopted_only_for_cleanup(self):
        e = self.episode;e.engine.lose_create_reply = True
        with self.assertRaises(TimeoutError):e.create('actor-name', {'Image': 'pinned-image'})
        self.assertEqual(e.owned, {'actor-name': 'actor-id'})
        self.assertEqual(len(e.engine.calls), 1)
        self.assertFalse(any('/start' in path for _, path, _ in e.engine.calls))

    def test_unowned_actor_is_rejected_before_model_query(self):
        with self.assertRaises(ValueError):
            self.episode.run_actor('unrelated', ['hermes'], '/input', '/output', 1)
        self.assertEqual(self.episode.engine.calls, [])

    def test_restoration_readiness_failure_does_not_skip_other_service(self):
        e = self.episode;e.pause('client');e.pause('backend')
        calls = []
        def ready(entry):
            calls.append(entry['name'])
            if entry['name'] == 'backend':raise TimeoutError('not healthy')
        with self.assertRaises(RuntimeError):e.close(ready)
        self.assertEqual(calls, ['backend', 'client'])
        self.assertEqual(sum(call[0] == 'start' for call in e.cli_calls), 2)


if __name__ == '__main__':unittest.main()
