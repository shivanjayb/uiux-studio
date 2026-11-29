#!/usr/bin/env python3
"""Build a deterministic skill ZIP and SHA256SUMS, then validate the actual archive."""
import argparse
import hashlib
import importlib.util
from pathlib import Path
import sys
import zipfile

REPOSITORY = Path(__file__).resolve().parents[1]
SKILL = REPOSITORY/'uiux-studio'


def build(source, out):
    source, out = Path(source).resolve(), Path(out).expanduser().absolute()
    if any(p.is_symlink() for p in [out,*out.parents]):
        raise ValueError('Output must not traverse symlinks.')
    if out.exists() or out.resolve().is_relative_to(source):
        raise ValueError('Choose a new output directory outside the skill.')
    spec=importlib.util.spec_from_file_location('uiux_release_validator',source/'scripts/validate_package.py')
    validator=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(validator)
    validator.validate(source)
    out.mkdir(parents=True)
    archive=out/'skill.zip'
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(source.rglob('*')):
            if not p.is_file() or '__pycache__' in p.parts or p.suffix=='.pyc' or p.name=='.DS_Store':
                continue
            info=zipfile.ZipInfo(source.name+'/'+p.relative_to(source).as_posix(),date_time=(2026,1,1,0,0,0))
            info.create_system=3
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=(0o100755 if p.suffix=='.py' else 0o100644)<<16
            z.writestr(info,p.read_bytes())
    validator.validate(source,archive)
    sha=hashlib.sha256(archive.read_bytes()).hexdigest()
    (out/'SHA256SUMS.txt').write_text(sha+'  skill.zip\n',encoding='utf-8')
    return archive,sha


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',required=True)
    a=p.parse_args(argv)
    try:
        path,sha=build(SKILL,Path(a.out))
        print('Built and validated: '+str(path))
        print('SHA-256: '+sha)
        return 0
    except (OSError,ValueError,zipfile.BadZipFile,ImportError) as e:
        print('Error: '+str(e),file=sys.stderr)
        return 2


if __name__=='__main__':
    sys.exit(main())
