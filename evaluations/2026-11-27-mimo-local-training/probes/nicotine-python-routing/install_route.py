"""Expose the existing readonly dependency source to Hermes' bundled Python."""
import json
import site as current_site
import subprocess
import sys
from pathlib import Path

dependency = Path('/opt/dependencies/nicotine-plus')
assert (dependency / 'pynicotine/__init__.py').is_file()
interpreters = list(Path('/opt/hermes/tools').glob('python-*/bin/python3'))
assert len(interpreters) == 1, 'Pinned evaluator must have one bundled Python'
executable = interpreters[0]
bundled = json.loads(subprocess.check_output(
    [str(executable), '-I', '-c',
     'import site,json,sys;print(json.dumps({"sites":site.getsitepackages(),'
     '"version":sys.version,"base_prefix":sys.base_prefix}))'], text=True))
assert bundled['version'] == sys.version
assert bundled['base_prefix'] == sys.base_prefix, 'Do not mix unrelated Python builds'
sites = bundled['sites']
assert len(sites) == 1
site = Path(sites[0])
assert site.resolve().is_relative_to(executable.parent.parent.resolve())
site.mkdir(parents=True, exist_ok=True)
venv_sites = current_site.getsitepackages()
assert len(venv_sites) == 1
assert Path(venv_sites[0]).is_relative_to('/opt/hermes/.venv')
route = site / 'hermes-evaluator-venv.pth'
assert not route.exists(), 'Refuse replacing an existing dependency route'
route.write_text('import site; site.addsitedir(' + repr(venv_sites[0]) + ')\n')
print(json.dumps({'bundled_python': str(executable), 'route': str(route),
                  'venv_site': venv_sites[0], 'dependency_source': str(dependency),
                  'packages_installed_or_upgraded': False}))
