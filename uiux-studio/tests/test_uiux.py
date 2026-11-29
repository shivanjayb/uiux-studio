"""Behavioral tests; all source changes occur in isolated temporary projects."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1]/'scripts'/'uiux.py'
spec = importlib.util.spec_from_file_location('uiux', SCRIPT)
u = importlib.util.module_from_spec(spec)
spec.loader.exec_module(u)


class Workspace(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name).resolve()
        self.root = self.base/'project'
        self.root.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def source(self, name, text):
        p = self.root/name
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(text.encode())
        return p

    def rules(self):
        return {f['rule'] for f in u.audit(self.root)['findings']}

    def out(self, name='out'):
        return u.output_dir(self.base/name,self.root)

    def cli(self,*args):
        return subprocess.run([sys.executable,str(SCRIPT),*map(str,args)],capture_output=True,text=True)

    def test_literal_defects_and_locations(self):
        self.source('page.html','<html>\n<img src="hero.png">\n<input id="mail">\n<button></button></html>')
        report = u.audit(self.root)
        self.assertTrue({'IMG_ALT','FIELD_LABEL','EMPTY_ACTION','DOC_LANG','DOC_TITLE','VIEWPORT'} <= self.rules())
        self.assertEqual(next(f['line'] for f in report['findings'] if f['rule']=='IMG_ALT'),2)
        self.assertTrue(all(f['confidence']=='medium' for f in report['findings']))

    def test_labels_and_decorative_alt(self):
        self.source('fragment.html','<label for="a">Name</label><input id="a"><label>Age<input></label><img alt=""><button aria-label="Close"></button>')
        self.assertFalse({'FIELD_LABEL','IMG_ALT','EMPTY_ACTION'} & self.rules())

    def test_fragment_no_metadata_requirements(self):
        self.source('part.html','<h1>Account</h1>')
        self.assertFalse({'DOC_TITLE','VIEWPORT','DOC_LANG'} & self.rules())

    def test_framework_candidates_low_confidence(self):
        self.source('App.vue','<template><div @click="save">Save</div><input v-model="name"></template>')
        self.source('App.tsx','export default () => <img src={image} />;')
        report = u.audit(self.root)
        self.assertTrue({'CLICK_ONLY','FIELD_LABEL','IMG_ALT'} <= {f['rule'] for f in report['findings']})
        self.assertTrue(all(f['confidence']=='low' for f in report['findings']))

    def test_interaction_and_css_cues(self):
        self.source('part.html','<h1>A</h1><h3>B</h3><div id="x"></div><p id="x"></p><button tabindex="4">Go</button><video autoplay></video><dialog>Hi</dialog>')
        self.source('app.css',':focus {outline: none;}')
        self.assertTrue({'HEADING_ORDER','DUPLICATE_ID','POSITIVE_TABINDEX','AUTOPLAY','DIALOG_REVIEW','FOCUS_OUTLINE'} <= self.rules())

    def test_zoom(self):
        self.source('page.html','<meta name="viewport" content="initial-scale=1, maximum-scale=1">')
        self.assertIn('ZOOM_DISABLED',self.rules())

    def test_source_is_never_executed(self):
        self.source('malicious.js','throw new Error("Do not execute");')
        self.assertEqual(u.audit(self.root)['files_scanned'],1)

    def test_excludes_and_symlinks(self):
        self.source('node_modules/x.html','<img>')
        self.source('generated/x.html','<img>')
        outside=self.base/'outside.html'
        outside.write_text('<img>')
        (self.root/'link.html').symlink_to(outside)
        report=u.audit(self.root,['generated'])
        self.assertEqual(report['files_scanned'],0)
        self.assertEqual(report['skipped'][0]['reason'],'symlink')

    def test_size_and_encoding_skips(self):
        self.source('large.css','a'*(u.MAX_BYTES+1))
        (self.root/'bad.html').write_bytes(b'\xff')
        report=u.audit(self.root)
        self.assertEqual(len(report['skipped']),2)
        self.assertEqual(report['coverage_status'],'no-supported-files')

    def test_audit_does_not_modify_source(self):
        p=self.source('a.html','<img>')
        before=p.read_bytes()
        result=self.cli('audit',self.root,'--out',self.base/'audit')
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(p.read_bytes(),before)
        self.assertTrue((self.base/'audit'/'audit.json').exists())

    def test_cli_threshold_and_empty_coverage(self):
        result=self.cli('audit',self.root,'--out',self.base/'empty')
        self.assertEqual(result.returncode,3)
        self.source('a.html','<img>')
        result=self.cli('audit',self.root,'--out',self.base/'high','--fail-on','high')
        self.assertEqual(result.returncode,1)

    def test_apply_and_restore_exact_bytes(self):
        original='<a href="/help" target="_blank" rel="external">Help</a>\r\n'
        p=self.source('index.html',original)
        p.chmod(0o640)
        plan,diff=u.make_plan(self.root)
        self.assertIn('+',diff)
        self.assertEqual(p.read_bytes(),original.encode())
        out=self.out()
        self.assertEqual(u.apply_plan(self.root,plan,out),1)
        self.assertIn(b'external noopener',p.read_bytes())
        self.assertEqual(p.stat().st_mode & 0o777,0o640)
        self.assertEqual((out/'rollback.json').stat().st_mode & 0o777,0o600)
        manifest=json.loads((out/'rollback.json').read_text())
        u.restore(self.root,manifest,self.out('restore'))
        self.assertEqual(p.read_bytes(),original.encode())

    def test_fixer_preserves_tokens_and_is_idempotent(self):
        text='<A HREF="x" TARGET="_blank" REL="external nofollow">X</A>'
        fixed=u.safe_fix(text)
        self.assertIn('external nofollow noopener',fixed)
        self.assertEqual(u.safe_fix(fixed),fixed)

    def test_rel_word_inside_other_attribute(self):
        text='''<a href="foo rel='elsewhere'" target="_blank" rel="external">X</a>'''
        fixed=u.safe_fix(text)
        self.assertIn('href="foo rel=\'elsewhere\'"',fixed)
        self.assertIn('rel="external noopener"',fixed)

    def test_unsafe_syntax_and_nonmarkup_untouched(self):
        cases=['<a href="x" target=_blank>X</a>', '<a href="{url}" target="_blank">X</a>',
               '<a href="x&amp;y" target="_blank">X</a>', '<a target="_blank" target="x">X</a>',
               '<!-- <a target="_blank">X</a> -->', '<script>const x=\'<a target="_blank">\';</script>']
        for text in cases:
            with self.subTest(text=text): self.assertEqual(u.safe_fix(text),text)

    def test_only_html_is_fixed(self):
        self.source('x.tsx','<a target="_blank">X</a>')
        self.assertEqual(u.make_plan(self.root)[0]['changes'],[])

    def test_stale_plan_refused(self):
        p=self.source('a.html','<a target="_blank">X</a>')
        plan,_=u.make_plan(self.root)
        p.write_text('New work')
        with self.assertRaises(ValueError): u.apply_plan(self.root,plan,self.out())
        self.assertEqual(p.read_text(),'New work')

    def test_tampered_replacement_refused_even_with_updated_hash(self):
        p=self.source('a.html','<a target="_blank">X</a>')
        plan,_=u.make_plan(self.root)
        c=plan['changes'][0]
        c['replacement']='<script>unrelated()</script>'
        c['after_sha256']=u.digest(c['replacement'].encode())
        with self.assertRaises(ValueError): u.apply_plan(self.root,plan,self.out())
        self.assertNotIn('script',p.read_text())

    def test_traversal_and_absolute_paths_refused(self):
        for path in ['../outside.html','/tmp/outside.html']:
            with self.subTest(path=path), self.assertRaises(ValueError): u.clean_path(self.root,path)

    def test_symlink_mutation_refused(self):
        p=self.source('a.html','<a target="_blank">X</a>')
        plan,_=u.make_plan(self.root)
        outside=self.base/'outside.html'
        p.rename(outside)
        p.symlink_to(outside)
        with self.assertRaises(ValueError): u.apply_plan(self.root,plan,self.out())
        self.assertNotIn('noopener',outside.read_text())

    def test_batch_validated_before_any_write(self):
        a=self.source('a.html','<a target="_blank">A</a>')
        b=self.source('b.html','<a target="_blank">B</a>')
        plan,_=u.make_plan(self.root)
        b.write_text('Edited')
        with self.assertRaises(ValueError): u.apply_plan(self.root,plan,self.out())
        self.assertNotIn('noopener',a.read_text())

    def test_write_failure_restores_prior_file(self):
        a=self.source('a.html','<a target="_blank">A</a>')
        b=self.source('b.html','<a target="_blank">B</a>')
        plan,_=u.make_plan(self.root)
        real=u.atomic_replace
        state={'n':0}
        def fail_second(path,data):
            state['n']+=1
            if state['n']==2: raise OSError('simulated write failure')
            real(path,data)
        with patch.object(u,'atomic_replace',side_effect=fail_second):
            with self.assertRaises(OSError): u.apply_plan(self.root,plan,self.out())
        self.assertNotIn('noopener',a.read_text())
        self.assertNotIn('noopener',b.read_text())

    def test_restore_refuses_later_edits(self):
        p=self.source('a.html','<a target="_blank">A</a>')
        plan,_=u.make_plan(self.root)
        out=self.out()
        u.apply_plan(self.root,plan,out)
        p.write_text('New edits')
        with self.assertRaises(ValueError): u.restore(self.root,json.loads((out/'rollback.json').read_text()),self.out('restore'))
        self.assertEqual(p.read_text(),'New edits')

    def test_outputs_cannot_overwrite_source_or_prior_results(self):
        with self.assertRaises(ValueError): u.output_dir(self.root/'reports',self.root)
        with self.assertRaises(ValueError): u.output_dir(self.base,self.root)
        out=self.out()
        with self.assertRaises(ValueError): u.output_dir(out,self.root)

    def test_surveys_escape_html_and_all_questions_optional(self):
        config=u.load_config(None)
        config['product']='<script>alert(1)</script>'
        out=self.out()
        u.surveys(config,out,['discovery','post-task','accessibility','satisfaction'])
        forms=list(out.glob('survey-*.json'))
        self.assertEqual(len(forms),4)
        page=(out/'survey-discovery.html').read_text()
        self.assertNotIn('<script>',page)
        self.assertIn('&lt;script&gt;',page)
        self.assertNotIn('type="submit"',page)
        self.assertNotIn('fetch(',page)
        for form in forms:
            data=json.loads(form.read_text())
            self.assertFalse(data['validated_instrument'])
            self.assertTrue(all(not q['required'] for q in data['questions']))

    def test_invalid_config_refused(self):
        for value in [{'tasks':[]},{'tasks':'wrong'},{'product':42},{'unknown':True},[]]:
            config=self.base/'config.json'
            config.write_text(json.dumps(value))
            with self.subTest(value=value),self.assertRaises(ValueError): u.load_config(config)

    def test_run_bundle(self):
        self.source('page.html','<h1>Hello</h1>')
        result=self.cli('run',self.root,'--out',self.base/'bundle')
        self.assertEqual(result.returncode,0,result.stderr)
        expected=['audit.json','audit.md','checklists.md','research-plan.json','session-guide.md',
                  *['survey-'+k+ext for k in ['discovery','post-task','accessibility','satisfaction'] for ext in ['.json','.md','.html']]]
        self.assertEqual(sorted(p.name for p in (self.base/'bundle').iterdir()),sorted(expected))

    def test_fix_cli_preview_apply_restore(self):
        p=self.source('page.html','<a target="_blank">Documentation</a>')
        original=p.read_bytes()
        result=self.cli('fix',self.root,'--out',self.base/'plan')
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(p.read_bytes(),original)
        result=self.cli('fix',self.root,'--apply',self.base/'plan/fix-plan.json','--out',self.base/'applied')
        self.assertEqual(result.returncode,0,result.stderr)
        result=self.cli('restore',self.root,self.base/'applied/rollback.json','--out',self.base/'restored')
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(p.read_bytes(),original)


if __name__=='__main__':
    unittest.main()
