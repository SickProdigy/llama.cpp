import copy
import unittest
from types import SimpleNamespace

from actor_network import create_outbound_network


class Engine:
    def __init__(self, *, fail=False, existing=None):
        self.fail = fail
        self.existing = existing
        self.calls = []

    def request(self, method, path, body=None):
        self.calls.append((method, path, body))
        if method == "POST":
            if self.fail:
                raise ConnectionError("Lost create reply")
            return {"Id": "new-network-id"}
        if self.existing is None:
            raise LookupError("No network found")
        return self.existing


class NetworkLifecycleTests(unittest.TestCase):
    def episode(self, engine):
        records = {}
        episode = SimpleNamespace(engine=engine, token="own-token", networks={})
        episode.save = lambda name, value: records.update({name: copy.deepcopy(value)})
        return episode, records

    def test_outbound_creation_is_owned_and_registered_for_cleanup(self):
        engine = Engine()
        episode, records = self.episode(engine)
        ident = create_outbound_network(episode, "task-outbound")
        self.assertEqual(ident, "new-network-id")
        body = engine.calls[0][2]
        self.assertIs(body["Internal"], False)
        self.assertEqual(body["Driver"], "bridge")
        self.assertEqual(body["Labels"]["hermes.supervised.episode"], episode.token)
        self.assertEqual(records["networks.json"], {"task-outbound": ident})

    def test_lost_reply_adopts_only_our_label_and_reraises_without_retry(self):
        engine = Engine(fail=True, existing={"Id": "owned-id", "Labels": {
            "hermes.supervised.episode": "own-token"}})
        episode, records = self.episode(engine)
        with self.assertRaisesRegex(ConnectionError, "Lost create reply"):
            create_outbound_network(episode, "task-outbound")
        self.assertEqual(episode.networks, {"task-outbound": "owned-id"})
        self.assertEqual([c[0] for c in engine.calls], ["POST", "GET"])
        self.assertEqual(records["networks.json"], episode.networks)

    def test_conflicting_foreign_network_is_never_adopted(self):
        engine = Engine(fail=True, existing={"Id": "foreign-id", "Labels": {
            "hermes.supervised.episode": "another-token"}})
        episode, records = self.episode(engine)
        with self.assertRaises(ConnectionError):
            create_outbound_network(episode, "task-outbound")
        self.assertEqual(episode.networks, {})
        self.assertNotIn("networks.json", records)

    def test_lookup_failure_preserves_original_error(self):
        episode, _ = self.episode(Engine(fail=True))
        with self.assertRaises(ConnectionError):
            create_outbound_network(episode, "task-outbound")
        self.assertEqual(episode.networks, {})

    def test_registered_network_cannot_be_reused(self):
        engine = Engine()
        episode, _ = self.episode(engine)
        episode.networks["task-outbound"] = "existing-id"
        with self.assertRaises(ValueError):
            create_outbound_network(episode, "task-outbound")
        self.assertEqual(engine.calls, [])

    def test_invalid_names_never_reach_docker(self):
        for name in ["", "../other", "two words", None, "a" * 129]:
            with self.subTest(name=name):
                engine = Engine()
                episode, _ = self.episode(engine)
                with self.assertRaises(ValueError):
                    create_outbound_network(episode, name)
                self.assertEqual(engine.calls, [])


if __name__ == "__main__":
    unittest.main()
