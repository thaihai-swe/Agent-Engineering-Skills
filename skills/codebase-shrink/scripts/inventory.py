#!/usr/bin/env python3
"""Read-only inventory of current regular Git-tracked files (not a dead-code detector)."""
import argparse
import collections
import json
import os
from pathlib import Path
import stat
import subprocess
import sys


def git(root, *args):
    # Disable optional Git lock writes, e.g. status refreshing the index.
    env = dict(os.environ, GIT_OPTIONAL_LOCKS='0')
    return subprocess.check_output(['git', '-C', str(root), *args], env=env)


def inventory(root):
    root = Path(os.fsdecode(git(root, 'rev-parse', '--show-toplevel').rstrip(b'\n'))).resolve()
    head = git(root, 'rev-parse', '--verify', 'HEAD').decode().strip()
    status = git(root, 'status', '--porcelain=v1', '-z', '--untracked-files=normal')
    paths = set(git(root, 'ls-files', '-z', '--cached').split(b'\0')) - {b''}
    groups = collections.defaultdict(lambda: {'files': 0, 'bytes': 0})
    excluded = []
    for raw in sorted(paths):
        relative = os.fsdecode(raw)
        path = root / relative
        try:
            if any(p.is_symlink() for p in path.parents if p != root and root in p.parents):
                excluded.append({'path': relative, 'reason': 'symlink parent'})
                continue
            info = path.lstat()
        except FileNotFoundError:
            excluded.append({'path': relative, 'reason': 'missing'})
            continue
        if not stat.S_ISREG(info.st_mode):
            excluded.append({'path': relative, 'reason': 'not a regular file'})
            continue
        ext = path.suffix.lower() or '(no extension)'
        groups[ext]['files'] += 1
        groups[ext]['bytes'] += info.st_size
    return {'method': 'current Git-tracked regular file bytes; excludes untracked and nonregular paths',
            'root': str(root), 'head': head, 'worktree_status': os.fsdecode(status),
            'tracked_paths': len(paths), 'files': sum(g['files'] for g in groups.values()),
            'bytes': sum(g['bytes'] for g in groups.values()), 'by_extension': dict(sorted(groups.items())),
            'excluded': excluded}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default='.', help='Path within a Git repository with a commit')
    args = parser.parse_args()
    try:
        print(json.dumps(inventory(args.root), indent=2, ensure_ascii=True))
    except (OSError, subprocess.CalledProcessError, ValueError) as e:
        print(f'inventory failed: {e}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
