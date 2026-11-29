#!/usr/bin/env python3
"""Copy UIUX Studio into a supported local host directory without overwriting files."""
import argparse
from pathlib import Path
import os
import shutil
import sys
import tempfile

REPOSITORY = Path(__file__).resolve().parents[1]
SOURCE = REPOSITORY/'uiux-studio'


def destination(host=None, scope='user', project=None, explicit=None, home=None):
    if explicit:
        return Path(explicit).expanduser().absolute()
    if host not in {'claude','codex'}:
        raise ValueError('Choose --host claude/codex or an exact --destination.')
    if scope == 'project':
        if not project:
            raise ValueError('--scope project requires --project.')
        base = Path(project).expanduser()
        if base.is_symlink() or not base.is_dir():
            raise ValueError('Project must be an existing directory, not a symlink.')
        base = base.resolve()
    else:
        if project:
            raise ValueError('--project requires --scope project.')
        base = Path(home) if home is not None else Path.home()
    host_dir = '.claude' if host == 'claude' else '.agents'
    return (base/host_dir/'skills'/'uiux-studio').absolute()


def check_source(source):
    if source.is_symlink() or not source.is_dir() or not (source/'SKILL.md').is_file():
        raise ValueError('Complete uiux-studio source directory is required.')
    for p in source.rglob('*'):
        if p.is_symlink():
            raise ValueError('Source symlinks are not supported.')
    for name in ['scripts/studio.py','scripts/uiux.py','assets/curriculum.json','references/reading-procedures/index.md']:
        if not (source/name).is_file():
            raise ValueError('Incomplete skill source: '+name)


def install(source, target, dry_run=False):
    source, target = Path(source), Path(target).expanduser().absolute()
    check_source(source)
    if any(p.is_symlink() for p in [target,*target.parents]):
        raise ValueError('Destination paths must not traverse symlinks.')
    resolved_source, resolved_target = source.resolve(), target.resolve()
    if resolved_target.is_relative_to(resolved_source) or resolved_source.is_relative_to(resolved_target):
        raise ValueError('Source and destination must not contain each other.')
    if target.exists():
        raise ValueError('Destination already exists. Review and move the existing installation before retrying.')
    if dry_run:
        return target
    target.parent.mkdir(parents=True,exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix='.uiux-install-',dir=target.parent))
    try:
        prepared = stage/'uiux-studio'
        shutil.copytree(source,prepared,ignore=shutil.ignore_patterns('__pycache__','*.pyc','.DS_Store'))
        # Avoid replacing an installation created while the copy was prepared.
        if target.exists() or target.is_symlink():
            raise ValueError('Destination appeared during installation; no installation was replaced.')
        os.rename(prepared,target)
    finally:
        shutil.rmtree(stage)
    return target


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    choice=p.add_mutually_exclusive_group(required=True)
    choice.add_argument('--host',choices=['claude','codex'])
    choice.add_argument('--destination',help='Exact new skill folder, not its parent')
    p.add_argument('--scope',choices=['user','project'],default=None)
    p.add_argument('--project')
    p.add_argument('--dry-run',action='store_true')
    a=p.parse_args(argv)
    try:
        if a.destination and (a.scope or a.project):
            raise ValueError('--destination cannot be combined with --scope or --project.')
        target=destination(a.host,a.scope or 'user',a.project,a.destination)
        install(SOURCE,target,a.dry_run)
        print(('Would install to: ' if a.dry_run else 'Installed to: ')+str(target))
        print('No host settings or existing installations were changed.')
        return 0
    except (OSError,ValueError) as e:
        print('Error: '+str(e),file=sys.stderr)
        return 2


if __name__=='__main__':
    sys.exit(main())
