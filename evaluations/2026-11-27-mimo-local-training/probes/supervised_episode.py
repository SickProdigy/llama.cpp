"""One operator-controlled episode with durable exec and exact service restoration.

Run this in a detached, trusted Docker worker. Actors must not receive the Docker
socket, this journal directory, or operator credentials. Preparation, wire
admission and grading remain explicit caller responsibilities. No command retry
or automatic resume of an interrupted model conversation is provided.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import signal
import subprocess
import time
import uuid

from durable_exec import Docker, atomic_json, observe, start_once


class SupervisorInterrupted(Exception):
    pass


def signature(container):
    return hashlib.sha256(json.dumps({key: container[key] for key in
        ('Image', 'Config', 'HostConfig', 'Mounts')}, sort_keys=True).encode()).hexdigest()


class Episode:
    def __init__(self, directory, *, docker_cli_sha256, engine=None,
                 reserve_paths=('/config',), reserve_bytes=100 * 1024**3,
                 study_memory_bytes=8 * 1024**3, host_available_bytes=4 * 1024**3):
        self.directory = Path(directory)
        self.directory.mkdir(exist_ok=False)
        self.engine = engine or Docker()
        self.cli_sha256 = docker_cli_sha256
        self.reserve_paths = tuple(reserve_paths)
        self.reserve_bytes = reserve_bytes
        self.study_memory_bytes = study_memory_bytes
        self.host_available_bytes = host_available_bytes
        self.owned = {}
        self.networks = {}
        self.token = uuid.uuid4().hex
        self.services = []
        self.handlers = {}
        self.signals = []
        self.cleaning = False
        self.entered = False

    def save(self, name, value):
        atomic_json(self.directory / name, value)

    def cli(self, *args):
        # The same CLI serialization is essential for configuration signatures.
        result = subprocess.run(['/usr/bin/docker', *args], capture_output=True,
                                text=True, timeout=90)
        if result.returncode:
            raise RuntimeError('Docker CLI operation failed: ' + args[0])
        return result.stdout

    def inspect(self, ident):
        return json.loads(self.cli('inspect', ident))[0]

    def __enter__(self):
        if hashlib.sha256(Path('/usr/bin/docker').read_bytes()).hexdigest() != self.cli_sha256:
            raise ValueError('Docker CLI differs from pinned qualification')
        self.entered = True
        for sig in (signal.SIGINT, signal.SIGTERM):
            self.handlers[sig] = signal.signal(sig, self._signal)
        self.save('supervisor.json', {'started_epoch': time.time(), 'api_version': self.engine.api_version,
                                    'docker_cli_sha256': self.cli_sha256})
        return self

    def _signal(self, sig, frame):
        self.signals.append(sig)
        if not self.cleaning:
            raise SupervisorInterrupted('Supervisor received signal ' + str(sig))
        # Once cleanup begins, a second SIGTERM must not skip restoration.

    def pause(self, name):
        value = self.inspect(name)
        if not value['State']['Running']:
            raise ValueError('Refusing to take over an already stopped service')
        entry = {'name': name, 'id': value['Id'], 'image': value['Image'],
                 'signature': signature(value)}
        self.services.append(entry)
        self.save('paused-services.json', self.services)  # Before ambiguous stop.
        self.cli('stop', '-t', '60', entry['id'])

    def create_network(self, name):
        self.save('network-create-intent.json', {'name': name, 'token': self.token})
        try:
            created = self.engine.request('POST', '/networks/create', {
                'Name': name, 'Internal': True,
                'Labels': {'hermes.supervised.episode': self.token}})
        except BaseException:
            try:
                existing = self.engine.request('GET', '/networks/' + name)
                if existing.get('Labels', {}).get('hermes.supervised.episode') == self.token:
                    self.networks[name] = existing['Id']
                    self.save('networks.json', self.networks)
            except BaseException:
                pass
            raise
        self.networks[name] = created['Id']
        self.save('networks.json', self.networks)
        return created['Id']

    def create(self, name, body):
        # API create never implicitly pulls a missing image.
        body = dict(body)
        body['Labels'] = dict(body.get('Labels', {}), **{'hermes.supervised.episode': self.token})
        self.save('create-intent.json', {'name': name, 'token': self.token})
        try:
            created = self.engine.request('POST', '/containers/create?name=' + name, body)
        except BaseException:
            # An accepted create can lose its reply; adopt only our unique label.
            try:
                existing = self.inspect(name)
                if existing['Config'].get('Labels', {}).get('hermes.supervised.episode') == self.token:
                    self.owned[name] = existing['Id']
                    self.save('owned.json', self.owned)
            except BaseException:
                pass
            raise
        ident = created['Id']
        self.owned[name] = ident
        self.save('owned.json', self.owned)  # Before start or any readiness wait.
        self.engine.request('POST', '/containers/' + ident + '/start')
        return ident

    def sample(self):
        sample = {'epoch': time.time(), 'free_bytes': {
            path: shutil.disk_usage(path).free for path in self.reserve_paths}, 'containers': {}}
        sample['host_available_bytes'] = int(next(line.split()[1] for line in
            Path('/proc/meminfo').read_text().splitlines() if line.startswith('MemAvailable:'))) * 1024
        supervisor = Path('/sys/fs/cgroup/memory.current')
        supervisor_swap = Path('/sys/fs/cgroup/memory.swap.current')
        # The detached worker's own allocation counts toward the study bound.
        if not supervisor.is_file() or not supervisor_swap.is_file():
            raise ValueError('Supervisor cgroup memory accounting unavailable')
        total = int(supervisor.read_text())
        swap = int(supervisor_swap.read_text())
        sample['supervisor_memory_bytes'] = total
        sample['supervisor_swap_bytes'] = swap
        for name, ident in self.owned.items():
            value = self.inspect(ident)
            if value['Id'] != ident:
                raise ValueError('Owned container identity changed')
            if not value['State']['Running']:
                raise RuntimeError('Owned container stopped: ' + name)
            raw = self.cli('exec', ident, '/bin/sh', '-c',
                           'cat /sys/fs/cgroup/memory.current /sys/fs/cgroup/memory.swap.current').split()
            if len(raw) != 2 or not all(part.isdigit() for part in raw):
                raise ValueError('Cannot prove study memory/swap bounds')
            current, swapped = map(int, raw)
            total += current
            swap += swapped
            sample['containers'][name] = {'id': ident, 'memory_bytes': current, 'swap_bytes': swapped}
        sample['study_memory_bytes'] = total
        sample['study_swap_bytes'] = swap
        with (self.directory / 'resource-samples.jsonl').open('a') as stream:
            stream.write(json.dumps(sample) + '\n')
        if min(sample['free_bytes'].values()) <= self.reserve_bytes:
            return 'storage-reserve'
        if sample['host_available_bytes'] < self.host_available_bytes:
            return 'host-available-memory'
        if total > self.study_memory_bytes or swap:
            return 'study-memory-or-swap'
        return None

    def run_actor(self, ident, argv, stdin_path, stdout_path, deadline_epoch,
                  *, cwd='/workspace', admission=None, interval=5):
        if ident not in self.owned.values():
            raise ValueError('Actor is not owned by this episode')
        reason = self.sample()
        if reason:
            raise RuntimeError('Pre-exposure resource admission failed: ' + reason)
        journal = self.directory / 'actor-exec.json'
        started = start_once(self.engine, journal, ident, argv, stdin_path, stdout_path,
                             deadline_epoch, cwd=cwd)
        self.save('actor-live.json', {'container_id': ident, 'exec_id': started['exec_id'],
                                    'started_epoch': time.time(), 'deadline_epoch': deadline_epoch})

        def guard():
            reason = self.sample()
            if admission is not None:
                reason = reason or admission()
            return reason

        return observe(self.engine, journal, self.directory / 'actor-terminal.json',
                       interval=interval, guard=guard)

    def close(self, restore_ready=None):
        self.cleaning = True
        errors = []
        for name, ident in reversed(list(self.owned.items())):
            try:
                value = self.inspect(ident)
                if value['Id'] != ident:
                    raise ValueError('Cleanup identity mismatch')
                self.save(name + '-terminal.json', {'id': ident, 'state': value['State']})
                try:
                    result = subprocess.run(['/usr/bin/docker', 'logs', ident],
                        capture_output=True, timeout=30)
                    (self.directory / (name + '.stdout.log')).write_bytes(result.stdout)
                    (self.directory / (name + '.stderr.log')).write_bytes(result.stderr)
                finally:
                    self.engine.request('DELETE', '/containers/' + ident + '?force=true&v=true')
            except BaseException as error:
                errors.append({'container': ident, 'error': type(error).__name__})
        for name, ident in self.networks.items():
            try:
                value = self.engine.request('GET', '/networks/' + ident)
                if value['Id'] != ident or value.get('Labels', {}).get('hermes.supervised.episode') != self.token:
                    raise ValueError('Network ownership mismatch')
                self.engine.request('DELETE', '/networks/' + ident)
            except BaseException as error:
                errors.append({'network': ident, 'error': type(error).__name__})
        # Pause order is client, backend; restoration reverses it.
        for entry in reversed(self.services):
            try:
                value = self.inspect(entry['id'])
                if (value['Id'], value['Image'], signature(value)) != (
                        entry['id'], entry['image'], entry['signature']):
                    raise ValueError('Original service identity/configuration changed')
                if not value['State']['Running']:
                    self.cli('start', entry['id'])
                if restore_ready is not None:
                    restore_ready(entry)
                value = self.inspect(entry['id'])
                if not value['State']['Running']:
                    raise RuntimeError('Restored service is not running')
            except BaseException as error:
                errors.append({'service': entry['name'], 'error': type(error).__name__})
        self.save('cleanup.json', {'passed': not errors, 'errors': errors,
                                  'signals': self.signals, 'owned': self.owned, 'networks': self.networks,
                                  'restored_services': self.services, 'finished_epoch': time.time()})
        for sig, handler in self.handlers.items():
            signal.signal(sig, handler)
        if errors:
            raise RuntimeError('Episode cleanup/restoration failed; inspect cleanup.json')

    def __exit__(self, kind, value, traceback):
        self.close(getattr(self, 'restore_ready', None))
        return False
