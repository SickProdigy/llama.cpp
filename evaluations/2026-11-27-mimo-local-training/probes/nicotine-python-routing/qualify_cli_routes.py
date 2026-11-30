"""Run the real Hermes CLI/bootstrap against a scripted local API, without a model."""
import ast
import json
import os
import shutil
import shlex
import sqlite3
import subprocess
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from ruamel.yaml import YAML

source = Path(__file__).with_name('qualify_routes.py').read_text()
child_probe = next(ast.literal_eval(node.value) for node in ast.parse(source).body
                   if isinstance(node, ast.Assign) and any(
                       isinstance(target, ast.Name) and target.id == 'child_probe'
                       for target in node.targets))
probe = ('import subprocess,json,importlib.util,sys\n'
         'rows={"kernel_self":{"available":importlib.util.find_spec("pynicotine") is not None,'
         '"executable":sys.executable,"pytest_available":importlib.util.find_spec("pytest") is not None}}\n'
         'for executable in ["python","python3","/opt/hermes/.venv/bin/python"]:\n'
         ' r=subprocess.run([executable,"-B","-c",' + repr(child_probe) + '],'
         'capture_output=True,text=True,timeout=30)\n'
         ' assert r.returncode==0,r.stderr\n'
         ' rows[executable]=json.loads(r.stdout.strip())\n'
         'print(json.dumps(rows))\n')
calls = [
    {'id': 'route-terminal', 'type': 'function', 'function': {
        'name': 'terminal', 'arguments': json.dumps({
            'command': '/opt/hermes/.venv/bin/python -B -c ' + shlex.quote(
                probe.replace('"kernel_self"', '"terminal_self"')),
            'timeout': 60})}},
    {'id': 'route-kernel', 'type': 'function', 'function': {
        'name': 'execute_code', 'arguments': json.dumps({'code': probe})}},
]
requests_seen = []


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        requests_seen.append({'model': body.get('model'),
                              'tool_names': [t['function']['name'] for t in body.get('tools', [])]})
        if len(requests_seen) == 1:
            assert {'terminal', 'execute_code'} <= set(requests_seen[-1]['tool_names'])
            message = {'role': 'assistant', 'content': None, 'tool_calls': calls}
            finish = 'tool_calls'
        else:
            message = {'role': 'assistant', 'content': 'Offline route smoke complete.'}
            finish = 'stop'
        if body.get('stream'):
            delta = dict(message)
            if 'tool_calls' in delta:
                delta['tool_calls'] = [dict(call, index=i) for i, call in enumerate(calls)]
            chunks = [
                {'id': 'route-smoke', 'object': 'chat.completion.chunk', 'created': 0,
                 'model': body['model'], 'choices': [{'index': 0, 'delta': delta, 'finish_reason': None}]},
                {'id': 'route-smoke', 'object': 'chat.completion.chunk', 'created': 0,
                 'model': body['model'], 'choices': [{'index': 0, 'delta': {}, 'finish_reason': finish}]},
            ]
            data = (''.join('data: ' + json.dumps(x) + '\n\n' for x in chunks)
                    + 'data: [DONE]\n\n').encode()
            content_type = 'text/event-stream'
        else:
            data = json.dumps({'id': 'route-smoke', 'object': 'chat.completion', 'created': 0,
                               'model': body['model'], 'choices': [
                                   {'index': 0, 'message': message, 'finish_reason': finish}],
                               'usage': {'prompt_tokens': 1, 'completion_tokens': 1, 'total_tokens': 2}}).encode()
            content_type = 'application/json'
        self.send_response(200)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)


home = Path(tempfile.mkdtemp(prefix='hermes-cli-python-routing-'))
shutil.copytree('/input-profile', home, dirs_exist_ok=True)
workspace = home / 'workspace'
workspace.mkdir()
server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
endpoint = 'http://127.0.0.1:' + str(server.server_port) + '/v1'
yaml = YAML()
config = yaml.load((home / 'config.yaml').read_text())
config['model'].update(default='offline-route-smoke', base_url=endpoint, api_key='local-smoke-only')
config['custom_providers'] = [{'name': 'wide', 'base_url': endpoint,
                               'api_key': 'local-smoke-only', 'model': 'offline-route-smoke'}]
config['fallback_providers'] = []
config['mcp_servers'] = {}
config['plugins']['enabled'] = []
config['platform_toolsets']['cli'] = [x for x in config['platform_toolsets']['cli']
                                     if not x.startswith('gitea-')]
config['terminal'].update(backend='local', cwd=str(workspace))
config['title_generation'] = {'enabled': False, 'model_upgrade_enabled': False}
for settings in config.get('auxiliary', {}).values():
    if isinstance(settings, dict):
        settings.update(model='offline-route-smoke', provider='custom:wide',
                        base_url=endpoint, api_key='local-smoke-only')
yaml.dump(config, (home / 'config.yaml').open('w'))
env = dict(os.environ, HERMES_HOME=str(home), HOME=str(home),
           HERMES_WRITE_SAFE_ROOT=str(home) + ':/tmp')
command = ['/opt/hermes/bin/hermes', 'chat', '--cli', '--oneshot', '-Q',
           '--query-file', '-', '--in', str(workspace), '--accept-hooks',
           '--max-turns', '4', '--run-budget', '120']
try:
    run = subprocess.run(command, input='Run the offline Python route smoke and finish.',
                         capture_output=True, text=True, env=env, timeout=150)
finally:
    server.shutdown()
    thread.join(10)
(Path('/out') / 'native-cli.stdout.log').write_text(run.stdout)
(Path('/out') / 'native-cli.stderr.log').write_text(run.stderr)
assert run.returncode == 0, 'Inspect native CLI logs'
db = sqlite3.connect('file:' + str(home / 'state.db') + '?mode=ro', uri=True)
try:
    results = db.execute("select tool_name,content from messages where role='tool'order by id").fetchall()
finally:
    db.close()
assert [name for name, _ in results] == ['terminal', 'execute_code'], results
observations = {}
for name, text in results:
    result = json.loads(text)
    assert result.get('exit_code', 0) == 0 and result.get('status', 'success') == 'success', result
    value = json.loads(result['output'].strip())
    observations.update({name + ':' + key: row for key, row in value.items()})
assert len(requests_seen) == 2, 'Unexpected extra native LLM request'
passed = all(row['available'] and row['pytest_available'] and
             (name.endswith('_self') or row['core_constructed'])
             for name, row in observations.items())
print(json.dumps({'passed': passed, 'observations': observations,
                  'actual_cli_returncode': run.returncode,
                  'scripted_API_requests': len(requests_seen), 'model_inference_calls': 0,
                  'forge_mutations': 0,
                  'scope': 'Real Hermes CLI/bootstrap and native tools against a local scripted API; no GPU/external network/Soulseek'}))
