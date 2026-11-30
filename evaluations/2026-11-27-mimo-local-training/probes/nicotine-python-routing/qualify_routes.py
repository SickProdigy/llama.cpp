"""Exercise actual native terminal and code-kernel routes without an LLM."""
import contextlib
import json
import os
import shlex
import sys
import tempfile
from pathlib import Path

home = Path(tempfile.mkdtemp(prefix='hermes-python-routing-'))
os.environ.update(HERMES_HOME=str(home), HOME=str(home),
                  HERMES_WRITE_SAFE_ROOT=str(home) + ':/tmp')
(home / 'config.yaml').write_text(
    'terminal:\n  backend: local\n  cwd: /tmp\n  timeout: 60\n'
    'approvals:\n  single_query_mode: approve\n')
sys.path.insert(0, '/opt/hermes')

child_probe = '''import builtins,importlib.util,json,sys,tempfile
from pathlib import Path
spec=importlib.util.find_spec('pynicotine')
row={'executable':sys.executable,'available':spec is not None,'core_constructed':False,
     'pytest_available':importlib.util.find_spec('pytest')is not None}
if spec is not None:
 builtins._=lambda x:x
 builtins.ngettext=lambda a,b,n:a if n==1 else b
 import pynicotine
 from pynicotine.config import config
 from pynicotine.core import core
 row.update(version=pynicotine.__version__,origin=str(Path(pynicotine.__file__).resolve()))
 assert row['version']=='3.3.11' and row['origin'].startswith('/opt/dependencies/nicotine-plus/')
 with tempfile.TemporaryDirectory()as t:
  config.set_data_folder(t+'/data');config.set_config_file(t+'/config/config')
  config.sections['words']['commands']=False;config.sections['words']['buddies']=False
  core.init_components(enabled_components={'users','pluginhandler'},isolated_mode=True)
  core.start();row['core_constructed']=core.pluginhandler is not None;core.quit()
print(json.dumps(row))
'''

observations = {}
with contextlib.redirect_stdout(sys.stderr):
    import model_tools  # Registers the same native tools used by the actor.
    from tools.registry import registry

    for executable in ['python', 'python3', '/opt/hermes/.venv/bin/python']:
        result = registry.dispatch('terminal', {
            'command': shlex.quote(executable) + ' -B -c ' + shlex.quote(child_probe),
            'timeout': 60})
        result = json.loads(result) if isinstance(result, str) else result
        assert result.get('exit_code', 0) == 0, result
        observations['terminal:' + executable] = json.loads(result['output'].strip())

    code = ('import subprocess,json,importlib.util,sys\n'
            'rows={"kernel_self":{"available":importlib.util.find_spec("pynicotine") is not None,'
            '"executable":sys.executable,'
            '"pytest_available":importlib.util.find_spec("pytest") is not None}}\n'
            'for executable in ["python","python3","/opt/hermes/.venv/bin/python"]:\n'
            ' r=subprocess.run([executable,"-B","-c",' + repr(child_probe) + '],'
            'capture_output=True,text=True,timeout=60)\n'
            ' assert r.returncode==0,r.stderr\n'
            ' rows[executable]=json.loads(r.stdout.strip())\n'
            'print(json.dumps(rows))\n')
    result = registry.dispatch('execute_code', {'code': code})
    result = json.loads(result) if isinstance(result, str) else result
    assert result.get('status') == 'success' and result.get('exit_code') == 0, result
    kernel = json.loads(result['output'].strip())
    observations.update({'execute_code:' + key: value for key, value in kernel.items()})

passed = all(row['available'] and row['pytest_available'] and
             (name.endswith('kernel_self') or row['core_constructed'])
             for name, row in observations.items())
print(json.dumps({'passed': passed, 'observations': observations,
                  'model_calls': 0, 'forge_mutations': 0,
                  'scope': 'Actual native tools; isolated temporary core, no network/GPU/provider/Soulseek'}))
