"""Distribution checks using isolated directories; never install into real host paths."""
import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest
import zipfile

ROOT=Path(__file__).resolve().parents[1]

def module(name,file):
    spec=importlib.util.spec_from_file_location(name,file)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

installer=module('installer',ROOT/'tools/install_skill.py')
builder=module('builder',ROOT/'tools/build_release.py')


class DistributionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.base=Path(self.tmp.name).resolve()

    def tearDown(self):
        self.tmp.cleanup()

    def test_host_paths_are_distinct_and_documented(self):
        self.assertEqual(installer.destination('claude',home=self.base),self.base/'.claude/skills/uiux-studio')
        self.assertEqual(installer.destination('codex',home=self.base),self.base/'.agents/skills/uiux-studio')
        self.assertEqual(installer.destination('codex','project',self.base),self.base/'.agents/skills/uiux-studio')

    def test_dry_run_does_not_create_host_directories(self):
        target=self.base/'new/skill'
        installer.install(installer.SOURCE,target,True)
        self.assertFalse(target.parent.exists())

    def test_install_complete_and_refuse_overwrite(self):
        target=self.base/'host/skill'
        installer.install(installer.SOURCE,target)
        self.assertEqual((target/'SKILL.md').read_bytes(),(installer.SOURCE/'SKILL.md').read_bytes())
        self.assertTrue((target/'references/reading-procedures/hci.md').is_file())
        (target/'local-note.txt').write_text('keep')
        with self.assertRaises(ValueError): installer.install(installer.SOURCE,target)
        self.assertEqual((target/'local-note.txt').read_text(encoding='utf-8'),'keep')

    def test_invalid_project_scope_and_recursive_destination_refused(self):
        with self.assertRaises(ValueError): installer.destination('codex','project')
        with self.assertRaises(ValueError): installer.destination('codex','user',self.base)
        with self.assertRaises(ValueError): installer.install(installer.SOURCE,installer.SOURCE/'nested')

    def test_symlink_destination_refused_when_supported(self):
        target=self.base/'real'
        target.mkdir()
        link=self.base/'link'
        try: link.symlink_to(target,target_is_directory=True)
        except OSError: self.skipTest('Creating symlinks is unavailable for this user/OS.')
        with self.assertRaises(ValueError): installer.install(installer.SOURCE,link/'skill')
        self.assertFalse((target/'skill').exists())

    def test_reproducible_zip_and_checksum_match(self):
        first,sha=builder.build(installer.SOURCE,self.base/'first')
        second,second_sha=builder.build(installer.SOURCE,self.base/'second')
        self.assertEqual(sha,second_sha)
        self.assertEqual(first.read_bytes(),second.read_bytes())
        self.assertEqual(hashlib.sha256(first.read_bytes()).hexdigest(),sha)
        with zipfile.ZipFile(first) as z:
            self.assertIn('uiux-studio/SKILL.md',z.namelist())
            self.assertIn('uiux-studio/LICENSE',z.namelist())
            self.assertTrue(all(n.startswith('uiux-studio/') for n in z.namelist()))
            self.assertFalse(any('__pycache__' in n for n in z.namelist()))
        self.assertEqual((first.parent/'SHA256SUMS.txt').read_text(encoding='utf-8'),sha+'  skill.zip\n')


if __name__=='__main__':
    unittest.main()
