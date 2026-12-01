"""Fail-closed bind creation and inspection of the actual, unexposed actor.

This validates original source and generic project context, never feature answers
or private grading material. Use before any model task; use a separate disposable
actor for scripted native transport tests so its history cannot contaminate work.
"""
import json
from pathlib import PurePosixPath
import subprocess

from supervised_episode import Episode


def bind(source, target, *, readonly=False):
    if not PurePosixPath(source).is_absolute() or not PurePosixPath(target).is_absolute():
        raise ValueError('Absolute engine source and actor target required')
    # Docker's Mounts API rejects missing bind sources by default. Legacy Binds
    # silently creates directories and must never be used by this supervisor.
    return {'Type': 'bind', 'Source': source, 'Target': target, 'ReadOnly': readonly}


class StrictEpisode(Episode):
    def run_actor(self, ident, *args, **kwargs):
        proof = getattr(self, 'workspace_admissions', {}).get(ident)
        if not proof:
            raise ValueError('Actual actor workspace admission is required before a model task')
        container = self.inspect(ident)
        workspace = [m for m in container['Mounts'] if m['Destination'] == '/workspace']
        if (container['Id'] != ident or container['Image'] != proof['actual_image']
                or len(workspace) != 1 or workspace[0]['Source'] != proof['actual_mount_source']):
            raise ValueError('Actor identity or workspace changed after admission')
        return super().run_actor(ident, *args, **kwargs)

    def create(self, name, body):
        host = body.get('HostConfig', {})
        if host.get('Binds'):
            raise ValueError('Legacy Binds can create empty source directories; use Mounts')
        for mount in host.get('Mounts', []):
            if mount.get('Type') != 'bind':
                raise ValueError('Only explicit bind mounts are supported here')
            bind(mount['Source'], mount['Target'], readonly=mount.get('ReadOnly', False))
            if mount.get('BindOptions', {}).get('CreateMountpoint'):
                raise ValueError('Bind source creation is forbidden')
        return super().create(name, body)


WORKSPACE_CHECK = r'''from pathlib import Path
import hashlib,json,subprocess,sys
expected=json.loads(sys.argv[1]);root=Path('/workspace')
assert Path.cwd()==root,'Wrong exec cwd'
assert root.is_dir(),'Missing workspace'
for name,digest in expected['files'].items():
 p=root/name
 assert not p.is_symlink() and p.is_file(),'Missing/unsafe original file: '+name
 assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,'Original source mismatch: '+name
p=root/'AGENTS.md'
assert not p.is_symlink() and p.is_file(),'Missing project guide'
assert hashlib.sha256(p.read_bytes()).hexdigest()==expected['guide_sha256'],'Wrong guide'
def git(*args):return subprocess.check_output(['git','-C',str(root),*args],text=True).strip()
assert git('rev-parse','HEAD')==expected['head'],'Wrong HEAD'
assert git('rev-parse','HEAD^{tree}')==expected['tree'],'Wrong tree'
assert git('remote','get-url','origin')==expected['public_remote'],'Wrong/credential-bearing remote'
assert not git('status','--porcelain'),'Workspace not initially clean'
print(json.dumps({'passed':True,'cwd':str(root),'head':expected['head'],'tree':expected['tree'],
 'original_files_verified':len(expected['files']),'guide_sha256':expected['guide_sha256'],
 'credential_free_remote':True,'initial_git_status_clean':True}))
'''


def verify_workspace(episode, actor_id, *, source, image, expected):
    if actor_id not in episode.owned.values():
        raise ValueError('Workspace actor is not owned')
    container = episode.inspect(actor_id)
    if container['Id'] != actor_id or container['Image'] != image:
        raise ValueError('Wrong actor identity/image')
    mounts = container['Mounts']
    selected = [m for m in mounts if m['Destination'] == '/workspace']
    if len(selected) != 1 or selected[0]['Type'] != 'bind' or selected[0]['Source'] != source:
        raise ValueError('Actual workspace mount differs from declared source')
    if any('docker.sock' in m['Source'] or 'docker.sock' in m['Destination'] for m in mounts):
        raise ValueError('Actor must not have the Docker socket')
    if container['HostConfig']['Runtime'] != 'runc' or container['HostConfig'].get('DeviceRequests'):
        raise ValueError('Actor must not have GPU access')
    result = subprocess.run(['/usr/bin/docker', 'exec', '-w', '/workspace', actor_id,
        '/opt/hermes/.venv/bin/python', '-B', '-c', WORKSPACE_CHECK, json.dumps(expected)],
        capture_output=True, text=True, timeout=30)
    if result.returncode:
        # Never echo arbitrary actor output, source contents or credentials.
        raise ValueError('Actual actor workspace/source/guide/Git admission failed')
    value = json.loads(result.stdout)
    if value.get('passed') is not True:
        raise ValueError('Invalid workspace admission receipt')
    value.update(actor_id=actor_id, actual_mount_source=source, actual_image=image)
    episode.save('workspace-admission.json', value)
    if not hasattr(episode, 'workspace_admissions'):
        episode.workspace_admissions = {}
    episode.workspace_admissions[actor_id] = value
    return value
