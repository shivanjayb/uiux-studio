#!/usr/bin/env python3
"""Dependency-free, conservative UI/UX source auditor and research kit generator."""
import argparse
import collections
import difflib
import hashlib
import html
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from datetime import datetime, timezone

VERSION = '2.1.0'
EXTENSIONS = {'.html', '.htm', '.css', '.js', '.jsx', '.ts', '.tsx', '.vue'}
EXCLUDED = {'.git', 'node_modules', 'dist', 'build', 'coverage', '.next', '.nuxt', 'vendor', '__pycache__'}
MAX_BYTES = 2_000_000
RULES = {
 'IMG_ALT': ('high', 'I', 'WCAG 1.1.1', 'Add a meaningful alternative, or empty alt only for decorative images.'),
 'FIELD_LABEL': ('high', 'IV', 'WCAG 1.3.1 / 3.3.2', 'Associate a visible label; inspect the computed accessible name in a browser.'),
 'EMPTY_ACTION': ('high', 'IV', 'WCAG 4.1.2', 'Provide a descriptive accessible name; check icons and referenced labels.'),
 'DOC_LANG': ('medium', 'I', 'WCAG 3.1.1', 'Set the correct document language, respecting localization.'),
 'DOC_TITLE': ('medium', 'II', 'WCAG 2.4.2', 'Provide a descriptive page title; check runtime route titles.'),
 'VIEWPORT': ('medium', 'II', 'Responsive design', 'Review mobile viewport behavior without restricting zoom.'),
 'DUPLICATE_ID': ('medium', 'IV', 'Label/reference integrity', 'Assign unique IDs and update their references; verify repeated components.'),
 'HEADING_ORDER': ('low', 'I', 'Information hierarchy', 'Review heading structure; a skipped level is a review cue, not automatic nonconformance.'),
 'POSITIVE_TABINDEX': ('medium', 'IV', 'WCAG 2.4.3', 'Use logical DOM and focus order rather than positive tabindex values.'),
 'ZOOM_DISABLED': ('high', 'II', 'WCAG 1.4.4', 'Allow browser zoom and verify text resizing.'),
 'BLANK_REL': ('low', 'IV', 'Navigation resilience', 'Add noopener to literal target=_blank links; modern browsers often provide implicit isolation.'),
 'FOCUS_OUTLINE': ('medium', 'IV', 'WCAG 2.4.7', 'Verify a visible replacement focus indicator before removing outlines.'),
 'CLICK_ONLY': ('medium', 'IV', 'WCAG 2.1.1', 'Prefer native buttons/links and test keyboard activation.'),
 'AUTOPLAY': ('medium', 'V', 'WCAG 1.4.2 / 2.2.2', 'Review audio, motion, pause controls, and user preferences.'),
 'DIALOG_REVIEW': ('medium', 'IV', 'WCAG 2.1.2 / 2.4.3', 'Test initial focus, focus containment, Escape, name, and focus return.'),
}
LIMITATIONS = [
 'Source heuristics only: no JavaScript execution, DOM rendering, AST, CSS cascade, accessible-name algorithm, or component expansion.',
 'React/Vue and JS/TS matches are low-confidence candidates; strings, templates, comments, runtime props and custom components can mislead.',
 'No contrast, target-size, responsive-layout, performance, task-success, privacy-law or WCAG-conformance certification.',
 'No findings does not mean a usable or accessible product. Complete the manual checklist and test real tasks with users.',
]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def root_path(value):
    p = Path(value).expanduser()
    if p.is_symlink() or not p.is_dir():
        raise ValueError('Project must be an existing directory, not a symlink.')
    return p.resolve()


def clean_path(root, relative):
    p = Path(relative)
    if p.is_absolute() or not p.parts or any(x in {'.', '..'} for x in p.parts):
        raise ValueError('Unsafe relative path.')
    target = root / p
    if any(x.is_symlink() for x in [target, *target.parents] if x != root.parent):
        raise ValueError('Symlink paths are not supported.')
    if not target.resolve().is_relative_to(root):
        raise ValueError('Path escapes project.')
    return target


def output_dir(value, root=None):
    p = Path(value).expanduser().absolute()
    if any(x.is_symlink() for x in [p, *p.parents]):
        raise ValueError('Output must not traverse symlinks.')
    p = p.resolve()
    if root and (p.is_relative_to(root) or root.is_relative_to(p)):
        raise ValueError('Choose an output directory outside the project, not an ancestor of it.')
    if p.exists():
        raise ValueError('Output directory already exists; choose a new path to prevent overwrites.')
    p.mkdir(parents=True)
    return p


def write(path, value):
    with path.open('x', encoding='utf-8', newline='\n') as f:
        f.write(value)


def write_json(path, value):
    write(path, json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def files(root, excludes=()):
    found, skipped = [], []
    for base, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDED and d not in excludes and not (Path(base)/d).is_symlink())
        for name in sorted(names):
            p = Path(base)/name
            if p.suffix.lower() not in EXTENSIONS:
                continue
            rel = p.relative_to(root).as_posix()
            if p.is_symlink():
                skipped.append({'path': rel, 'reason': 'symlink'})
                continue
            try:
                if p.stat().st_size > MAX_BYTES:
                    skipped.append({'path': rel, 'reason': 'over 2 MB'})
                    continue
                text = p.read_bytes().decode('utf-8')
                if '\x00' in text:
                    raise UnicodeError('binary content')
                found.append((rel, text))
            except (OSError, UnicodeError) as e:
                skipped.append({'path': rel, 'reason': type(e).__name__})
    return found, skipped


class Markup(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.nodes, self.stack = [], []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        node = {'tag': tag, 'attrs': dict(attrs), 'line': self.getpos()[0], 'text': '', 'children': []}
        for parent in self.stack:
            parent['children'].append(node)
        self.nodes.append(node)
        if tag not in {'img','input','meta','link','br','hr','source','area','base','embed','wbr','track','col','param'}:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if self.stack and self.stack[-1]['tag'] == tag:
            self.stack.pop()

    def handle_endtag(self, tag):
        for n in range(len(self.stack)-1, -1, -1):
            if self.stack[n]['tag'] == tag:
                del self.stack[n:]
                break

    def handle_data(self, data):
        for node in self.stack:
            node['text'] += data


def audit(root, excludes=()):
    sources, skipped = files(root, excludes)
    findings = []
    def add(rule, rel, line, evidence, confidence):
        severity, unit, principle, remedy = RULES[rule]
        findings.append(dict(rule=rule, severity=severity, unit=unit, principle=principle,
                             path=rel, line=line, evidence=evidence[:240], confidence=confidence,
                             status='needs-review', recommendation=remedy,
                             auto_fix_available=rule == 'BLANK_REL' and Path(rel).suffix.lower() in {'.html','.htm'}))
    for rel, text in sources:
        ext = Path(rel).suffix.lower()
        if ext in {'.html','.htm','.jsx','.tsx','.vue','.js','.ts'}:
            parser = Markup(text)
            nodes = parser.nodes
            confidence = 'medium' if ext in {'.html','.htm'} else 'low'
            ids = collections.Counter(n['attrs'].get('id') for n in nodes if n['attrs'].get('id'))
            labels = {n['attrs'].get('for') or n['attrs'].get('htmlfor') for n in nodes if n['tag']=='label'}
            def named(n):
                a = n['attrs']
                return bool(n['text'].strip() or a.get('aria-label') or a.get('aria-labelledby') or
                            any(c['tag']=='img' and c['attrs'].get('alt') for c in n['children']))
            prior_heading = 0
            for n in nodes:
                tag, a, line = n['tag'], n['attrs'], n['line']
                evidence = text.splitlines()[line-1] if text.splitlines() else ''
                checks = []
                if tag == 'img' and 'alt' not in a: checks.append('IMG_ALT')
                if tag in {'input','select','textarea'} and a.get('type','').lower() not in {'hidden','submit','reset','button','image'}:
                    wrapping = any(x['tag']=='label' and n in x['children'] for x in nodes)
                    if not (a.get('aria-label') or a.get('aria-labelledby') or (a.get('id') and a['id'] in labels) or wrapping):
                        checks.append('FIELD_LABEL')
                if tag in {'button','a'} and not named(n): checks.append('EMPTY_ACTION')
                if a.get('id') and ids[a['id']] > 1: checks.append('DUPLICATE_ID')
                if re.fullmatch(r'h[1-6]',tag):
                    level = int(tag[1])
                    if level > prior_heading+1: checks.append('HEADING_ORDER')
                    prior_heading = level
                if str(a.get('tabindex','')).isdigit() and int(a['tabindex']) > 0: checks.append('POSITIVE_TABINDEX')
                if tag == 'a' and str(a.get('target','')).lower()=='_blank' and 'noopener' not in str(a.get('rel','')).lower().split():
                    checks.append('BLANK_REL')
                if tag in {'video','audio'} and 'autoplay' in a: checks.append('AUTOPLAY')
                if tag=='dialog' or a.get('role')=='dialog': checks.append('DIALOG_REVIEW')
                if tag in {'div','span'} and any(k.lower() in {'onclick','@click','v-on:click'} for k in a): checks.append('CLICK_ONLY')
                if tag == 'meta' and str(a.get('name','')).lower() == 'viewport' and re.search(r'user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*(?:0(?:\.\d+)?|1(?:\.0+)?)\s*(?:,|$)',str(a.get('content','')),re.I):
                    checks.append('ZOOM_DISABLED')
                for rule in checks: add(rule,rel,line,evidence,confidence)
            if ext in {'.html','.htm'} and any(n['tag']=='html' for n in nodes):
                if not any(n['tag']=='html' and n['attrs'].get('lang') for n in nodes): add('DOC_LANG',rel,1,'Document language not found.',confidence)
                if not any(n['tag']=='title' and n['text'].strip() for n in nodes): add('DOC_TITLE',rel,1,'Nonempty title not found.',confidence)
                if not any(n['tag']=='meta' and str(n['attrs'].get('name','')).lower()=='viewport' for n in nodes): add('VIEWPORT',rel,1,'Viewport metadata not found.',confidence)
        if ext in {'.css','.html','.htm','.vue','.jsx','.tsx'}:
            for m in re.finditer(r'outline\s*:\s*(?:none|0)(?:\s*!important)?\s*(?:;|})',text,re.I):
                add('FOCUS_OUTLINE',rel,text.count('\n',0,m.start())+1,m.group(),'low')
    findings.sort(key=lambda x:(x['path'],x['line'],x['rule']))
    for n, f in enumerate(findings,1): f['id'] = f'UX-{n:04}'
    return dict(schema_version=1, tool_version=VERSION, generated_at=datetime.now(timezone.utc).isoformat(),
                project=str(root), scope='static-source-heuristics', files_scanned=len(sources),
                scanned_paths=[r for r,_ in sources], excluded_directories=sorted(EXCLUDED | set(excludes)),
                skipped=skipped, coverage_status='partial' if sources else 'no-supported-files',
                summary=dict(collections.Counter(f['severity'] for f in findings)),
                limitations=LIMITATIONS, findings=findings)


def report_markdown(report):
    lines = ['# UI/UX source audit', '', f"Files scanned: {report['files_scanned']}. Coverage: {report['coverage_status']}.",
             '', '## Limits', '', *['- '+x for x in report['limitations']], '', '## Findings', '']
    if not report['findings']: lines += ['No heuristic matches. Manual validation remains required.', '']
    for f in report['findings']:
        location = html.escape(f"{f['path']}:{f['line']}").replace('`','&#96;')
        lines += [f"### {f['id']} — {f['rule']} ({f['severity']}, {f['confidence']} confidence)", '',
                  f"Location: `{location}` · Unit {f['unit']} · {f['principle']}", '',
                  html.escape(f['evidence']).replace('`','&#96;'), '', f['recommendation'], '']
    if report['skipped']: lines += ['## Skipped files', '', *[f"- {html.escape(x['path'])}: {x['reason']}" for x in report['skipped']]]
    return '\n'.join(lines)+'\n'


def save_audit(report, out):
    write_json(out/'audit.json',report)
    write(out/'audit.md',report_markdown(report))


# Only literal HTML links are fixable. The source parser supplies real tag offsets,
# so links inside scripts/comments and string literals are not edited.
class LinkEdits(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=False)
        self.source, self.edits = text, []
        self.offsets = [0]
        self.offsets += [m.end() for m in re.finditer('\n',text)]
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        if tag != 'a': return
        raw = self.get_starttag_text()
        # Restrict grammar to unambiguous static, quoted attribute values.
        if not re.fullmatch(r'<a(?:\s+[A-Za-z_:][\w:.-]*\s*=\s*(?:"[^"<>]*"|\x27[^\x27<>]*\x27))*\s*>',raw,re.I): return
        pairs = [(k.lower(),v) for k,v in attrs]
        if len({k for k,v in pairs}) != len(pairs): return
        a = dict(pairs)
        if str(a.get('target','')).lower() != '_blank': return
        if any(x in raw for x in ('{','}','{{','<%','&')): return
        rel = a.get('rel','')
        if 'noopener' in rel.lower().split(): return
        if 'rel' in a:
            attr_tokens = list(re.finditer(r'''\s+([A-Za-z_:][\w:.-]*)\s*=\s*(["'])(.*?)\2''', raw, re.S))
            token = next(m for m in attr_tokens if m[1].lower() == 'rel')
            end = token.end(3)
            new = raw[:end]+' noopener'+raw[end:]
        else:
            new = raw[:-1]+' rel="noopener">'
        line,col = self.getpos()
        start = self.offsets[line-1]+col
        self.edits.append((start,start+len(raw),new))


def safe_fix(text):
    edits = LinkEdits(text).edits
    for start,end,replacement in reversed(edits): text = text[:start]+replacement+text[end:]
    return text


def make_plan(root, excludes=()):
    sources, skipped = files(root,excludes)
    changes, diff = [], []
    for rel,text in sources:
        if Path(rel).suffix.lower() not in {'.html','.htm'}: continue
        new = safe_fix(text)
        if new != text:
            changes.append(dict(path=rel,before_sha256=digest(text.encode()),after_sha256=digest(new.encode()),replacement=new))
            diff.extend(difflib.unified_diff(text.splitlines(True),new.splitlines(True),fromfile='a/'+rel,tofile='b/'+rel))
    return dict(schema_version=1,project=str(root),rule='BLANK_REL',changes=changes,skipped=skipped), ''.join(diff)


def atomic_replace(path, data):
    mode = path.stat().st_mode & 0o777
    fd,tmp = tempfile.mkstemp(prefix='.uiux-',dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp,mode)
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)


def transaction(prepared):
    completed = []
    try:
        for p,old,new in prepared:
            if p.is_symlink() or p.read_bytes() != old: raise ValueError('File changed during transaction.')
            atomic_replace(p,new)
            completed.append((p,old,new))
    except Exception:
        for p,old,new in reversed(completed):
            if not p.is_symlink() and p.read_bytes() == new: atomic_replace(p,old)
        raise


def apply_plan(root, plan, out):
    if plan.get('schema_version') != 1 or plan.get('project') != str(root) or plan.get('rule') != 'BLANK_REL':
        raise ValueError('Plan project, version or rule mismatch.')
    prepared, records, seen = [], [], set()
    for c in plan['changes']:
        p = clean_path(root,c['path'])
        if p in seen or p.suffix.lower() not in {'.html','.htm'}: raise ValueError('Duplicate or unsupported fix path.')
        seen.add(p)
        old = p.read_bytes()
        new = c['replacement'].encode('utf-8')
        expected = safe_fix(old.decode('utf-8')).encode('utf-8')
        if digest(old)!=c['before_sha256'] or digest(new)!=c['after_sha256'] or new!=expected or new==old:
            raise ValueError('Stale or modified plan; regenerate and review it.')
        prepared.append((p,old,new))
        records.append(dict(path=c['path'],before_sha256=digest(old),after_sha256=digest(new),before_text=old.decode('utf-8')))
    # Persist rollback data before the first project write. Treat it as confidential source.
    manifest = dict(schema_version=1,project=str(root),changes=records)
    write_json(out/'rollback.json',manifest)
    os.chmod(out/'rollback.json',0o600)
    transaction(prepared)
    write_json(out/'applied.json',dict(status='applied',files_changed=len(prepared),rollback='rollback.json'))
    return len(prepared)


def restore(root, manifest, out):
    if manifest.get('schema_version') != 1 or manifest.get('project') != str(root): raise ValueError('Rollback project or version mismatch.')
    prepared, seen = [], set()
    for c in manifest['changes']:
        p = clean_path(root,c['path'])
        if p in seen or p.suffix.lower() not in {'.html','.htm'}: raise ValueError('Duplicate or unsupported rollback path.')
        seen.add(p)
        current, old = p.read_bytes(), c['before_text'].encode('utf-8')
        if digest(current)!=c['after_sha256'] or digest(old)!=c['before_sha256'] or safe_fix(old.decode()).encode()!=current:
            raise ValueError('File changed after fix or rollback was modified; restore manually from version control.')
        prepared.append((p,current,old))
    transaction(prepared)
    write_json(out/'restored.json',dict(status='restored',files_changed=len(prepared)))


def checklists(out):
    asset = Path(__file__).resolve().parent.parent/'assets'/'lifecycle-checklists.md'
    write(out/'checklists.md',asset.read_text(encoding='utf-8'))


def load_config(path):
    c = json.loads(Path(path).read_text(encoding='utf-8')) if path else {}
    if not isinstance(c,dict) or set(c)-{'product','audience','tasks','research_question'}:
        raise ValueError('Config accepts only product, audience, tasks and research_question.')
    c = {'product':'the product','audience':'intended users','tasks':['Complete a primary task'],
         'research_question':'Where do users encounter friction?',**c}
    if any(not isinstance(c[k],str) or not c[k].strip() or len(c[k])>500 for k in ('product','audience','research_question')):
        raise ValueError('Product, audience and research_question must be nonempty strings of at most 500 characters.')
    if not isinstance(c['tasks'],list) or not 1<=len(c['tasks'])<=20 or any(not isinstance(t,str) or not t.strip() or len(t)>500 for t in c['tasks']):
        raise ValueError('Tasks must contain 1–20 nonempty strings of at most 500 characters.')
    return c


def surveys(config, out, kinds):
    forms = {}
    for kind in kinds:
        q = []
        def question(prompt, typ='text', options=None):
            q.append(dict(id=f'q{len(q)+1}',prompt=prompt,type=typ,required=False,options=options or []))
        if kind == 'discovery':
            question('Tell us about the most recent time you tried to achieve a goal like this.')
            question('What did you use, and what happened?')
            question('What, if anything, was difficult?')
            question('Which outcome matters most to you?')
            question('How often do you encounter this need?', 'choice',['Daily','Weekly','Monthly','Less often','Never','Prefer not to answer'])
        elif kind == 'post-task':
            for task in config['tasks']:
                question(f'Task: {task}. What was the outcome?', 'choice',['Completed independently','Completed with help','Partially completed','Not completed','Not attempted'])
                question(f'Task: {task}. How easy or difficult was it?', 'choice',['1 Very difficult','2','3','4','5','6','7 Very easy','Not applicable'])
                question(f'Task: {task}. What, if anything, made it difficult?')
        elif kind == 'accessibility':
            question('Which ways of interacting do you use for this activity? Select all that apply.', 'multi',['Keyboard','Pointer','Touch','Screen reader','Magnification','Voice input','Other','Prefer not to answer'])
            question('What barriers, if any, did you encounter? Please avoid sharing medical information.')
            question('Could you understand the content and recover from errors?', 'choice',['Yes','Partly','No','Not applicable'])
            question('What adjustment would improve the experience?')
        elif kind == 'satisfaction':
            question('Overall, how satisfied or dissatisfied are you with this experience?', 'choice',['Very dissatisfied','Dissatisfied','Neither','Satisfied','Very satisfied','Not applicable'])
            question('How confident are you that the outcome matches your goal?', 'choice',['Not at all','Slightly','Moderately','Very','Extremely','Not applicable'])
            question('What should be improved first, if anything?')
        forms[kind] = dict(schema_version=1,kind=kind,product=config['product'],audience=config['audience'],
                           research_question=config['research_question'],validated_instrument=False,
                           consent='Participation is voluntary. Skip any question or stop at any time. Do not enter names, passwords, payment details or sensitive personal information. No answers are transmitted or saved by this preview. Researcher: explain purpose, retention, access, withdrawal and contact details before collecting responses.',questions=q)
        form = forms[kind]
        write_json(out/f'survey-{kind}.json',form)
        md = [f"# {config['product']} — {kind}", '',form['consent'],'','Audience: '+config['audience'],'']
        controls = []
        for i,item in enumerate(q,1):
            md += [f"{i}. {item['prompt']}",*['   - '+o for o in item['options']],'']
            label = html.escape(item['prompt'])
            if item['type'] in {'choice','multi'}:
                itype = 'checkbox' if item['type']=='multi' else 'radio'
                opts = ''.join(f'<label><input type="{itype}" name="{item["id"]}" value="{j}"> {html.escape(o)}</label><br>' for j,o in enumerate(item['options']))
                controls.append(f'<fieldset><legend>{label}</legend>{opts}</fieldset>')
            else:
                controls.append(f'<p><label for="{item["id"]}">{label}</label><br><textarea id="{item["id"]}" name="{item["id"]}" rows="3"></textarea></p>')
        write(out/f'survey-{kind}.md','\n'.join(md)+'\n')
        title = html.escape(config['product']+' — '+kind)
        write(out/f'survey-{kind}.html', '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+title+'</title></head><body><main><h1>'+title+'</h1><p>'+html.escape(form['consent'])+'</p><p>Preview only. Optional answers stay in this page until it is closed or reloaded.</p><form onsubmit="return false">'+''.join(controls)+'</form></main></body></html>\n')
    write_json(out/'research-plan.json',dict(config=config,forms=list(forms),
        method='Pilot wording with representative users; recruit across relevant skill levels, devices and access needs. Define task success before observation. Do not equate convenience samples with population estimates.',
        analysis='Report n, recruitment and missing/not-applicable answers. Summarize outcome counts, ordinal distributions and qualitative themes. Compare task observations with self-report. No standardized SUS score is implied.',
        privacy='Before collection, name the researcher/contact, retention period, storage/access rules and withdrawal process. No collection backend included.'))
    guide = ['# Interview and usability session guide','','Research question: '+config['research_question'],'',
             'Explain voluntary participation, recording choice and privacy terms; get consent before observing. Ask about a recent concrete experience before proposing solutions. Test the product, never the participant.','',
             '## Interview prompts','','- What were you trying to accomplish last time?','- Walk through the steps and workarounds.','- How did you know you had finished?','- What happened when something went wrong?','',
             '## Task observation','','Set a believable goal and starting state for each task below. Avoid naming the target control. Define successful end state and stopping rules before the session. Record success, elapsed time, errors, assistance, device and access method. Ask neutral probes; note when think-aloud changes timing.','',
             *['- '+t for t in config['tasks']],'','Debrief: What would you improve first? What should stay? Separate observed behavior, participant statements and researcher interpretation. Remove identifying details from notes.','']
    write(out/'session-guide.md','\n'.join(guide))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--version',action='version',version=VERSION)
    subs = p.add_subparsers(dest='command',required=True)
    for name in ('audit','run','fix','restore'):
        sub = subs.add_parser(name)
        sub.add_argument('project')
        sub.add_argument('--out',required=True,help='New output directory outside project')
        if name in {'audit','run','fix'}: sub.add_argument('--exclude',action='append',default=[],help='Additional directory basename to skip (repeatable)')
        if name in {'audit','run'}: sub.add_argument('--fail-on',choices=['none','low','medium','high'],default='none')
        if name=='run': sub.add_argument('--config')
        if name=='fix': sub.add_argument('--apply',metavar='PLAN_JSON',help='Apply a previously reviewed plan; otherwise dry-run')
        if name=='restore': sub.add_argument('manifest')
    sub = subs.add_parser('surveys')
    sub.add_argument('--config')
    sub.add_argument('--kinds',nargs='+',choices=['discovery','post-task','accessibility','satisfaction'],default=['discovery','post-task','accessibility','satisfaction'])
    sub.add_argument('--out',required=True)
    sub = subs.add_parser('checklist')
    sub.add_argument('--out',required=True)
    args = p.parse_args(argv)
    try:
        root = root_path(args.project) if hasattr(args,'project') else None
        config = load_config(getattr(args,'config',None)) if args.command in {'run','surveys'} else None
        # Validate/read mutation input before creating output or touching project.
        payload = None
        if args.command=='fix' and args.apply: payload=json.loads(Path(args.apply).read_text(encoding='utf-8'))
        if args.command=='restore': payload=json.loads(Path(args.manifest).read_text(encoding='utf-8'))
        out = output_dir(args.out,root)
        if args.command in {'audit','run'}:
            report = audit(root,args.exclude)
            save_audit(report,out)
            checklists(out)
            if args.command=='run': surveys(config,out,['discovery','post-task','accessibility','satisfaction'])
            print(f"Audited {report['files_scanned']} source files; {len(report['findings'])} review candidates. Output: {out}")
            ranks = {'low':1,'medium':2,'high':3}
            if args.fail_on!='none' and any(ranks[f['severity']]>=ranks[args.fail_on] for f in report['findings']): return 1
            if not report['files_scanned'] or report['skipped']: return 3
        elif args.command=='surveys':
            surveys(config,out,list(dict.fromkeys(args.kinds)))
            print(f'Survey previews generated: {out}')
        elif args.command=='checklist': checklists(out)
        elif args.command=='fix':
            if args.apply:
                n = apply_plan(root,payload,out)
                print(f'Applied {n} file changes; rollback data: {out / "rollback.json"}')
            else:
                plan,diff = make_plan(root,args.exclude)
                write_json(out/'fix-plan.json',plan)
                write(out/'fix.diff',diff)
                print(f'Dry run: {len(plan["changes"])} eligible files. Review fix.diff before --apply.')
        elif args.command=='restore':
            restore(root,payload,out)
            print('Restored original source bytes; see restored.json.')
        return 0
    except (OSError,ValueError,KeyError,TypeError,UnicodeError) as e:
        print(f'Error: {e}',file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
