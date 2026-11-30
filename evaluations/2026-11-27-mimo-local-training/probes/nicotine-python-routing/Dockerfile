FROM hermes-eval-68d-pinned:20261130

# The build driver must verify this local base tag before --pull=false builds.
LABEL hermes.evaluation.base_sha256="sha256:68d60b68cbf2838a44027c4b025a285040cbae09868e3ab0c143a9e0feb073af"
COPY install_route.py /usr/local/libexec/install_nicotine_python_route.py
RUN ["/opt/hermes/.venv/bin/python", "/usr/local/libexec/install_nicotine_python_route.py"]
