"""Verify selected-mode behavior, output truthfulness and curriculum traceability."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
CLI=ROOT/'scripts/studio.py'


class StudioTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.base=Path(self.temp.name).resolve()
        self.app=self.base/'app'
        self.app.mkdir()
        (self.app/'index.html').write_text('<h1>Demo</h1><input><button>Save</button>')

    def tearDown(self):
        self.temp.cleanup()

    def run_mode(self,mode,*extra):
        out=self.base/'results'
        result=subprocess.run([sys.executable,str(CLI),mode,str(self.app),'--out',str(out),*extra],capture_output=True,text=True)
        return result,out

    def test_full_prepares_all_roles_without_pretending_to_execute(self):
        before=(self.app/'index.html').read_bytes()
        result,out=self.run_mode('full')
        self.assertEqual(result.returncode,0,result.stderr)
        plan=json.loads((out/'review-plan.json').read_text())
        self.assertEqual(len(plan['selected_sections']),7)
        self.assertFalse(plan['agents_launched'])
        self.assertFalse(plan['browser_tests_performed'])
        self.assertFalse(plan['source_edits_performed'])
        self.assertEqual((self.app/'index.html').read_bytes(),before)
        self.assertTrue((out/'survey-discovery.html').exists())
        self.assertTrue(all(x['status']=='pending-host-execution' for x in plan['stages']))

    def test_focused_test_is_read_only_and_only_selected_roles(self):
        result,out=self.run_mode('test','--section','accessibility','--section','usability')
        self.assertEqual(result.returncode,0,result.stderr)
        plan=json.loads((out/'review-plan.json').read_text())
        self.assertFalse(plan['source_edits_authorized_by_mode'])
        self.assertEqual(set(p.stem for p in (out/'agent-briefs').iterdir()),{'accessibility','usability'})
        ledger=json.loads((out/'coverage-ledger.json').read_text())
        for t in ledger['topics']:
            self.assertEqual(t['status'],'not-tested' if set([t['section'],*t['related_sections']]) & {'accessibility','usability'} else 'outside-selected-mode')
        self.assertFalse(list(out.glob('survey-*')))

    def test_accessibility_scope_includes_shared_form_topics_without_extra_agents(self):
        result,out=self.run_mode('test','--section','accessibility')
        self.assertEqual(result.returncode,0,result.stderr)
        ledger=json.loads((out/'coverage-ledger.json').read_text())
        form=next(t for t in ledger['topics'] if t['topic']=='form fill-in')
        self.assertEqual(form['section'],'interaction')
        self.assertIn('accessibility',form['related_sections'])
        self.assertEqual(form['status'],'not-tested')
        self.assertEqual([p.stem for p in (out/'agent-briefs').iterdir()],['accessibility'])

    def test_full_method_packet_covers_all_books_and_no_execution_is_implied(self):
        result,out=self.run_mode('full')
        self.assertEqual(result.returncode,0,result.stderr)
        report=json.loads((out/'book-methods.json').read_text())
        self.assertEqual({c['book'] for c in report['procedures']},{'B1','B2','B3','B4','B5','B6','B7'})
        self.assertEqual(len(report['procedures']),61)
        self.assertTrue(all(c['status']=='not-executed' and c['evidence']==[] and c['result'] is None for c in report['procedures']))
        self.assertEqual(json.loads((out/'review-plan.json').read_text())['book_method_count'],61)

    def test_focused_method_packet_routes_real_sources_and_only_requested_section(self):
        result,out=self.run_mode('test','--section','accessibility')
        self.assertEqual(result.returncode,0,result.stderr)
        report=json.loads((out/'book-methods.json').read_text())
        self.assertTrue(report['procedures'])
        for c in report['procedures']:
            self.assertIn('accessibility',c['sections'])
            self.assertEqual({s['id'] for s in c['sources']},set(c['source_ids']))
            self.assertTrue(all(s['status']=='read' for s in c['sources']))
        self.assertEqual([p.stem for p in (out/'agent-briefs').iterdir()],['accessibility'])
        brief=(out/'agent-briefs/accessibility.md').read_text()
        self.assertIn('book-methods.json',brief)
        self.assertIn('GS-07',brief)

    def test_method_references_resolve_to_actual_sections_and_known_sources(self):
        cards=json.loads((ROOT/'assets/book-methods.json').read_text())['procedures']
        sources={s['id'] for s in json.loads((ROOT/'assets/book-sources.json').read_text())['sources']}
        self.assertEqual(len({c['id'] for c in cards}),len(cards))
        for c in cards:
            self.assertTrue(set(c['source_ids'])<=sources)
            content=(ROOT/c['reference']).read_text()
            self.assertIn('## '+c['reference_section']+' —',content)
            self.assertEqual(c['origin'],'uiux-studio-original-procedure')

    def test_usability_receives_evaluation_method_choice(self):
        result,out=self.run_mode('test','--section','usability')
        self.assertEqual(result.returncode,0,result.stderr)
        report=json.loads((out/'book-methods.json').read_text())
        self.assertIn('HC-06',{c['id'] for c in report['procedures']})

    def test_visualization_receives_information_hierarchy_method(self):
        result,out=self.run_mode('test','--section','visualization')
        self.assertEqual(result.returncode,0,result.stderr)
        report=json.loads((out/'book-methods.json').read_text())
        self.assertIn('GS-03',{c['id'] for c in report['procedures']})

    def test_research_prepares_instruments_without_unrequested_audit(self):
        result,out=self.run_mode('research')
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertFalse((out/'audit.json').exists())
        self.assertEqual(len(list(out.glob('survey-*.html'))),4)
        self.assertTrue((out/'agent-briefs/research.md').exists())

    def test_research_cannot_silently_expand_to_other_sections(self):
        result,out=self.run_mode('research','--section','visual')
        self.assertEqual(result.returncode,2)
        self.assertFalse(out.exists())

    def test_update_goal_is_data_and_not_an_executed_command(self):
        result,out=self.run_mode('update','--goal','Improve the booking dialog')
        self.assertEqual(result.returncode,0,result.stderr)
        plan=json.loads((out/'review-plan.json').read_text())
        self.assertEqual(plan['goal'],'Improve the booking dialog')
        self.assertTrue(plan['source_edits_authorized_by_mode'])
        self.assertIn('No project source edits',(out/'changes.md').read_text())

    def test_develop_accepts_empty_project_but_does_not_claim_implementation(self):
        (self.app/'index.html').unlink()
        result,out=self.run_mode('develop')
        self.assertEqual(result.returncode,0,result.stderr)
        plan=json.loads((out/'review-plan.json').read_text())
        self.assertEqual(plan['source_coverage'],'no-supported-files')
        self.assertEqual(plan['status'],'prepared-not-executed')
        self.assertEqual(list(self.app.iterdir()),[])

    def test_missing_source_is_incomplete_in_test_mode(self):
        (self.app/'index.html').unlink()
        result,out=self.run_mode('test')
        self.assertEqual(result.returncode,3)
        self.assertTrue((out/'review-plan.json').exists())

    def test_source_outputs_are_refused(self):
        result=subprocess.run([sys.executable,str(CLI),'test',str(self.app),'--out',str(self.app/'review')],capture_output=True,text=True)
        self.assertEqual(result.returncode,2)
        self.assertFalse((self.app/'review').exists())

    def test_topic_refs_and_official_labels_have_real_destinations(self):
        data=json.loads((ROOT/'assets/curriculum.json').read_text())
        self.assertEqual(len(data['topics']),120)
        self.assertEqual(len({t['id'] for t in data['topics']}),120)
        self.assertEqual(data['topic_counts'],{'I':26,'II':27,'III':16,'IV':23,'V':28})
        notes=(ROOT/'references/topic-notes.md').read_text()
        for t in data['topics']:
            self.assertIn('## '+t['id']+'\n',notes)
            self.assertIn(t['topic'],notes)
            for ref in t['knowledge_refs']:
                self.assertTrue((ROOT/ref.split('#')[0]).is_file(),ref)


if __name__=='__main__':
    unittest.main()
