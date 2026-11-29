#!/usr/bin/env python3
"""Validate this package structure and an optional archive against its source folder."""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import re
import sys
import zipfile

REQUIRED = ['SKILL.md','README.md','agents/openai.yaml','scripts/uiux.py',
            'scripts/validate_package.py','tests/test_uiux.py','assets/research-config.json',
            'assets/lifecycle-checklists.md','references/units-i-v.md','references/books.md',
            'references/rules-and-coverage.md','references/fix-safety.md','references/research.md',
            'scripts/studio.py','tests/test_studio.py','assets/curriculum.json','assets/minimum-quality-gates.md',
            'references/syllabus-source.md','references/syllabus-coverage.md','references/topic-notes.md',
            'references/design-foundations.md','references/laws-and-principles.md',
            'references/accessibility-testing.md','references/research-playbook.md',
            'references/testing-protocols.md','references/development-and-improvement.md',
            'references/orchestration.md','references/interaction-models.md',
            'references/book-to-practice.md','references/visualization-and-professional.md',
            'assets/book-sources.json','assets/book-methods.json','references/book-research-sources.md',
            'references/reading-procedures/index.md','references/reading-procedures/creative-tim.md',
            'references/reading-procedures/laws-of-ux.md','references/reading-procedures/designing-interfaces.md',
            'references/reading-procedures/designing-user-interface.md','references/reading-procedures/galitz.md',
            'references/reading-procedures/hci.md','references/reading-procedures/about-face.md']


def validate(root, archive=None):
    root=Path(root).resolve()
    for name in REQUIRED:
        if not (root/name).is_file(): raise ValueError('Missing required file: '+name)
    skill=(root/'SKILL.md').read_text(encoding='utf-8')
    if not skill.startswith('---\n'): raise ValueError('Missing frontmatter')
    front=skill.split('---',2)[1]
    if not re.search(r'^name: uiux-studio$',front,re.M) or not re.search(r'^description: \S',front,re.M):
        raise ValueError('Invalid required frontmatter')
    if re.search(r'\bTODO\b|\[INSERT\b|\[REPLACE\b',skill): raise ValueError('Unfinished scaffold')
    expected={}
    for file in sorted(root.rglob('*')):
        if file.is_symlink(): raise ValueError('Symlink in package')
        if not file.is_file() or '__pycache__' in file.parts or file.suffix=='.pyc': continue
        relative=file.relative_to(root).as_posix()
        if file.suffix=='.py': compile(file.read_text(encoding='utf-8'),str(file),'exec')
        if file.suffix=='.md':
            for link in re.findall(r'\]\(([^)]+)\)',file.read_text(encoding='utf-8')):
                if '://' in link or link.startswith('#'): continue
                target=(file.parent/link.split('#')[0]).resolve()
                if not target.is_relative_to(root) or not target.exists(): raise ValueError(f'Broken/unsafe link in {relative}: {link}')
        expected[root.name+'/'+relative]=hashlib.sha256(file.read_bytes()).hexdigest()
    if archive:
        with zipfile.ZipFile(archive) as z:
            if z.testzip(): raise ValueError('Archive CRC failure')
            names=z.namelist()
            if len(names)!=len(set(names)): raise ValueError('Duplicate archive members')
            for info in z.infolist():
                p=PurePosixPath(info.filename)
                if p.is_absolute() or '..' in p.parts or '\\' in info.filename or ((info.external_attr>>16)&0o170000)==0o120000:
                    raise ValueError('Unsafe archive member')
            if set(names)!=set(expected): raise ValueError('Archive membership differs from package')
            for name,sha in expected.items():
                if hashlib.sha256(z.read(name)).hexdigest()!=sha: raise ValueError('Archive content mismatch: '+name)
    return len(expected)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder')
    p.add_argument('--zip',dest='archive')
    a=p.parse_args()
    try:
        n=validate(a.folder,a.archive)
        print(f'PASS: {n} files, frontmatter, Python syntax, local links'+(', ZIP paths/CRC/content hashes' if a.archive else ''))
        return 0
    except (OSError,ValueError,zipfile.BadZipFile,SyntaxError) as e:
        print('FAIL: '+str(e),file=sys.stderr)
        return 1


if __name__=='__main__':
    sys.exit(main())
