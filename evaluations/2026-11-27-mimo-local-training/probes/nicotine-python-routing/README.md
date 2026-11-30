# Evaluator Python dependency routing

The pinned evaluator installs Nicotine source through a `.pth` file in the
Hermes virtual environment. The real CLI's managed tool runtime puts bundled
Python ahead of that virtual environment for subprocess aliases. Adding the
venv site-packages directory to `PYTHONPATH` does not process its `.pth` files,
so code-execution subprocesses can lose the dependency source.

`install_route.py` adds one trusted route to the bundled interpreter's site
directory. It processes the existing venv site with `site.addsitedir`, including
its dependency `.pth` files. It checks that both interpreters use the same
Python build/base prefix. No package installation, upgrade, model conversion,
CUDA change or production deployment is involved.

Build only from the verified cached base
`sha256:68d60b68cbf2838a44027c4b025a285040cbae09868e3ab0c143a9e0feb073af`.
Bind that exact ID to the isolated local tag `hermes-eval-68d-pinned:20261130`,
then build this directory with `--pull=false --network=none`; preserve the
resulting image ID, source hashes and storage admission. Never substitute a
mutable production/latest image. The measured candidate adds 1,645 bytes to
its parent image. Keep both filesystem reserves above 100 GiB.

`qualify_cli_routes.py` is the required control: run it as the actor's UID1000,
mount this directory at `/probes` readonly, a clean isolated profile template
at `/input-profile` readonly, and an owned writable output directory at `/out`.
Use a temporary writable `/tmp`, no GPU and `--network=none` (loopback serves
the scripted local API). It launches the actual Hermes CLI and executes real
native terminal/code tools. It checks both Python aliases, the explicit venv,
dependency identity, pytest availability and isolated real core construction.
Its two HTTP responses are scripted software controls, not model inferences.
The base must reproduce the two missing code-execution dependency routes;
the candidate must pass all eight routes.

`qualify_routes.py` alone is insufficient: direct registry calls passed on
both images because they did not activate the same CLI-managed subprocess
environment. Those original controls remain retained as narrower evidence.
An initial CLI attempt stopped on operator UID access before CLI execution;
the completed controls use the same UID as the actor and preserve output.

The current Wolfram actor keeps its original frozen image. Its queued
comparators are held after this environment finding. Qualify any future actor
configuration separately and use a new independent task; never replay the
exposed conversation or treat these software checks as an agent-quality win.
