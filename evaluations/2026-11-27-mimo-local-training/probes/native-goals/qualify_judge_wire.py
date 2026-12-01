"""Installed GoalManager and actual auxiliary-client routing to a scripted localhost API.

No real model, forge, GPU or production profile. Not a CLI/PTY qualification.
"""
import argparse
import json
import os
from pathlib import Path
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

parser = argparse.ArgumentParser()
parser.add_argument('--thinking', action='store_true')
THINKING = parser.parse_args().thinking
requests = []
verdicts = ['continue', 'done', 'blocked']
class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def do_POST(self):
        payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        requests.append({'path': self.path, 'body': payload})
        verdict = verdicts[len(requests) - 1]
        content = json.dumps({'verdict': verdict, 'reason': 'scripted localhost control'})
        body = json.dumps({'id': 'offline-goal', 'object': 'chat.completion', 'created': 0,
                           'model': payload['model'], 'choices': [{'index': 0,
                           'message': {'role': 'assistant', 'content': content},
                           'finish_reason': 'stop'}], 'usage': {'prompt_tokens': 1,
                           'completion_tokens': 1, 'total_tokens': 2}}).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers(); self.wfile.write(body)

server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
try:
    with tempfile.TemporaryDirectory(prefix='native-judge-wire-') as tmp:
        home = Path(tmp) / 'home'; home.mkdir()
        os.environ.update(HOME=str(home), HERMES_HOME=str(home),
                          NVIDIA_VISIBLE_DEVICES='void')
        endpoint = f'http://127.0.0.1:{server.server_port}/v1'
        from ruamel.yaml import YAML
        config = {'model': {'provider': 'custom:offline-control', 'default': 'offline-main',
                            'base_url': endpoint, 'api_key': 'isolated-control-only',
                            'context_length': 98304, 'max_tokens': 4096},
                  'custom_providers': [{'name': 'offline-control', 'base_url': endpoint,
                                        'api_key': 'isolated-control-only', 'model': 'offline-main'}],
                  'fallback_providers': [],
                  'auxiliary': {'goal_judge': {'provider': 'custom', 'model': 'offline-goal-judge',
                        'base_url': endpoint, 'api_key': 'isolated-control-only',
                        'max_tokens': 4096, 'timeout': 5,
                        'extra_body': {'max_tokens': 4096, 'chat_template_kwargs': {'enable_thinking': THINKING}}}}}
        YAML().dump(config, (home / 'config.yaml').open('w'))
        from hermes_cli.goals import GoalManager
        manager = GoalManager('localhost-judge-session'); manager.set('Synthetic marker task.', max_turns=4)
        first = manager.evaluate_after_turn('Still working.')
        assert first['should_continue'] and first['verdict'] == 'continue', first
        resumed = GoalManager('localhost-judge-session')
        assert resumed.state.turns_used == 1
        second = resumed.evaluate_after_turn('Marker completed.')
        assert second['status'] == 'done' and not second['should_continue'], second
        other = GoalManager('localhost-blocked-session'); other.set('Synthetic blocked task.')
        third = other.evaluate_after_turn('Unavailable input.')
        assert third['status'] == 'paused' and third['verdict'] == 'blocked', third
        assert len(requests) == 3
        for request in requests:
            body = request['body']
            assert request['path'] == '/v1/chat/completions', request['path']
            assert body['model'] == 'offline-goal-judge', body['model']
            assert body['max_tokens'] == 4096, body.get('max_tokens')
            assert body['chat_template_kwargs'] == {'enable_thinking': THINKING}
            assert not body.get('tools')
        result = {'passed': True, 'actual_installed_auxiliary_client': True,
                  'scripted_localhost_requests': len(requests), 'judge_model': 'offline-goal-judge',
                  'wire_cap': 4096, 'thinking': THINKING, 'tools': 0,
                  'continue_then_persisted_reload_then_done': True, 'blocked_not_done': True,
                  'actual_native_CLI_qualified': False, 'model_quality_claim': False,
                  'real_model_calls': 0, 'real_forge_calls': 0,
                  'production_profile_mounted': False, 'GPU_used': False}
        Path('/out/result.json').write_text(json.dumps(result, indent=2) + '\n')
        print(json.dumps(result))
finally:
    Path('/out/requests.json').write_text(json.dumps(requests, indent=2) + '\n')
    server.shutdown(); server.server_close(); thread.join(5)
