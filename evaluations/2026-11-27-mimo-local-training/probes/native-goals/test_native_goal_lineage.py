"""Regress native parent-cleared/child-active handoff and reject unrelated goals."""
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from native_cli_episode import current_goal_rows, goal_rows


class GoalLineageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.db = sqlite3.connect(self.root / 'state.db')
        self.addCleanup(self.db.close)
        self.db.executescript('CREATE TABLE sessions(id TEXT,parent_session_id TEXT,end_reason TEXT); CREATE TABLE state_meta(key TEXT,value TEXT);')

    def add(self, ident, parent=None, reason=None, status='active', goal='task', created=1):
        self.db.execute('INSERT INTO sessions VALUES(?,?,?)', (ident, parent, reason))
        state = {'goal': goal, 'status': status, 'created_at': created, 'max_turns': 3}
        self.db.execute('INSERT INTO state_meta VALUES(?,?)', ('goal:' + ident, json.dumps(state)))
        self.db.commit()

    def selected(self):
        return current_goal_rows(self.root, goal_rows(self.root))

    def test_observed_cleared_parent_active_child(self):
        self.add('old', reason='compression', status='cleared')
        self.add('new', parent='old')
        self.assertEqual(self.selected()[0]['key'], 'goal:new')
        self.assertEqual(self.selected()[0]['state']['status'], 'active')

    def test_transient_both_active_during_native_copy_then_clear(self):
        self.add('old', reason='compression')
        self.add('new', parent='old')
        self.assertEqual(self.selected()[0]['key'], 'goal:new')

    def test_multiple_compressions_reach_done_leaf(self):
        self.add('old', reason='compression', status='cleared')
        self.add('middle', parent='old', reason='compression', status='cleared')
        self.add('new', parent='middle', status='done')
        self.assertEqual(self.selected()[0]['state']['status'], 'done')

    def test_unrelated_active_goal_rejected(self):
        self.add('one'); self.add('two')
        with self.assertRaisesRegex(ValueError, 'Ambiguous'):
            self.selected()

    def test_branching_compression_rejected(self):
        self.add('old', reason='compression', status='cleared')
        self.add('one', parent='old'); self.add('two', parent='old')
        with self.assertRaisesRegex(ValueError, 'Ambiguous'):
            self.selected()

    def test_noncompression_parent_link_rejected(self):
        self.add('old', reason='other', status='cleared'); self.add('new', parent='old')
        with self.assertRaisesRegex(ValueError, 'Ambiguous'):
            self.selected()

    def test_changed_goal_identity_rejected(self):
        self.add('old', reason='compression', status='cleared'); self.add('new', parent='old', goal='another')
        with self.assertRaisesRegex(ValueError, 'identity changed'):
            self.selected()

    def test_backups_not_authoritative(self):
        self.add('old')
        backup = self.root / 'backup.db'
        with sqlite3.connect(backup) as copy:
            self.db.backup(copy)
        self.assertEqual(len(goal_rows(self.root)), 1)


if __name__ == '__main__':
    unittest.main()
