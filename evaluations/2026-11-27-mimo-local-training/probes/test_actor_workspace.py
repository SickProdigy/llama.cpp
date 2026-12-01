from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from actor_workspace import StrictEpisode, bind, verify_workspace


class ActorWorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.episode = StrictEpisode(Path(self.temp.name)/'run', docker_cli_sha256='unused')

    def test_legacy_directory_creation_refused_before_any_engine_mutation(self):
        with patch.object(self.episode.engine, 'request') as request:
            with self.assertRaisesRegex(ValueError, 'Legacy Binds'):
                self.episode.create('actor', {'HostConfig': {'Binds': ['/missing:/workspace']}})
            request.assert_not_called()

    def test_mountpoint_creation_explicitly_refused(self):
        mount=bind('/missing', '/workspace');mount['BindOptions']={'CreateMountpoint':True}
        with patch.object(self.episode.engine, 'request') as request:
            with self.assertRaisesRegex(ValueError, 'creation is forbidden'):
                self.episode.create('actor', {'HostConfig': {'Mounts':[mount]}})
            request.assert_not_called()

    def test_relative_engine_or_actor_path_refused(self):
        for source,target in [('relative','/workspace'),('/source','relative')]:
            with self.subTest(source=source),self.assertRaises(ValueError):bind(source,target)

    def test_missing_actual_workspace_rejected_before_exec(self):
        e=self.episode;e.owned['actor']='actor-id'
        container={'Id':'actor-id','Image':'image','Mounts':[]}
        with patch.object(e,'inspect',return_value=container),patch('actor_workspace.subprocess.run') as run:
            with self.assertRaisesRegex(ValueError,'Actual workspace mount'):
                verify_workspace(e,'actor-id',source='/source',image='image',expected={})
            run.assert_not_called()

    def test_wrong_source_detected_even_if_directory_exists(self):
        e=self.episode;e.owned['actor']='actor-id'
        container={'Id':'actor-id','Image':'image','Mounts':[{'Destination':'/workspace','Source':'/wrong','Type':'bind'}]}
        with patch.object(e,'inspect',return_value=container),patch('actor_workspace.subprocess.run') as run:
            with self.assertRaisesRegex(ValueError,'Actual workspace mount'):
                verify_workspace(e,'actor-id',source='/prepared',image='image',expected={})
            run.assert_not_called()

    def test_model_task_refused_without_actual_workspace_admission(self):
        with patch.object(self.episode.engine, 'request') as request:
            with self.assertRaisesRegex(ValueError, 'admission is required'):
                self.episode.run_actor('actor', ['model-command'], '/input', '/output', 1)
            request.assert_not_called()

    def test_changed_actor_mount_refused_after_admission(self):
        e=self.episode
        e.workspace_admissions={'actor':{'actual_image':'image','actual_mount_source':'/prepared'}}
        container={'Id':'actor','Image':'image','Mounts':[{'Destination':'/workspace','Source':'/wrong'}]}
        with patch.object(e,'inspect',return_value=container),patch.object(e.engine,'request') as request:
            with self.assertRaisesRegex(ValueError, 'changed after admission'):
                e.run_actor('actor', ['model-command'], '/input', '/output', 1)
            request.assert_not_called()

    def test_unowned_actor_cannot_be_admitted(self):
        with self.assertRaisesRegex(ValueError,'not owned'):
            verify_workspace(self.episode,'other',source='/source',image='image',expected={})


if __name__=='__main__':unittest.main()
