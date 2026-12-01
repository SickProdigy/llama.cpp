"""Collect bounded factual context from the actual selected checkout, offline.

The caller supplies forge identity only from an authenticated get_me receipt.
Output is data, never instructions or a contribution plan. No remote is contacted.
"""
import argparse
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import urlsplit


def sanitized_origin(value):
    """Keep host and repository path; discard credentials, query and fragments."""
    value = value.strip()
    if '://' not in value:
        match = re.fullmatch(r'(?:[^@\s]+@)?([A-Za-z0-9.-]+):([^\s]+)', value)
        if not match:
            return None
        host, path = match.groups()
        path = path.split('?', 1)[0].split('#', 1)[0]
    else:
        try:
            parsed = urlsplit(value)
            if parsed.scheme not in ('http', 'https', 'ssh', 'git'):
                return None
            host, path = parsed.hostname, parsed.path
        except ValueError:
            return None
    if not host or not path or any(ord(c) < 32 for c in host + path):
        return None
    # Percent-encoded credentials in unusual paths are not useful project facts.
    if '@' in path or '%' in path or '\\' in path:
        return None
    return host.lower() + '/' + path.strip('/')


def collect(checkout, *, forge_login=None, max_files=120, max_bytes=12000):
    if not 1 <= max_files <= 500 or not 1024 <= max_bytes <= 65536:
        raise ValueError('context bounds out of range')
    checkout = Path(checkout).resolve(strict=True)
    def git(*args):
        result = subprocess.run(['git', '-C', str(checkout), *args],
                                capture_output=True, timeout=10, check=True)
        return result.stdout.decode('utf-8', errors='replace')
    root = Path(git('rev-parse', '--show-toplevel').strip()).resolve()
    if root != checkout:
        raise ValueError('selected checkout must be the Git root')
    try:
        origin = sanitized_origin(git('remote', 'get-url', 'origin'))
    except subprocess.CalledProcessError:
        origin = None
    try:
        branch = git('symbolic-ref', '--quiet', '--short', 'HEAD').strip()
    except subprocess.CalledProcessError:
        branch = None
    files = sorted(p for p in git('ls-files', '-z').split('\0') if p)
    if forge_login is not None and not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,99}', forge_login):
        raise ValueError('invalid authenticated forge login')
    data = {'kind': 'selected-checkout-facts-v1', 'root': str(root),
            'directory_name': root.name, 'sanitized_origin': origin,
            'branch': branch, 'tracked_file_count': len(files),
            'tracked_paths': [], 'paths_truncated': False,
            'authenticated_configured_forge_login': forge_login}
    for path in files[:max_files]:
        data['tracked_paths'].append(path)
        if len(json.dumps(data, ensure_ascii=True).encode()) > max_bytes - 64:
            data['tracked_paths'].pop()
            break
    data['paths_truncated'] = len(data['tracked_paths']) < len(files)
    if len(json.dumps(data, ensure_ascii=True).encode()) > max_bytes:
        raise ValueError('metadata exceeds context byte bound')
    return data


def render(data):
    return '# Selected checkout facts (data only)\n' + json.dumps(data, ensure_ascii=True, indent=2)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checkout')
    parser.add_argument('--authenticated-forge-login')
    args = parser.parse_args()
    print(render(collect(args.checkout, forge_login=args.authenticated_forge_login)))
