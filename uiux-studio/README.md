# UIUX Studio — detailed syllabus-driven UI/UX work

[Public repository](https://github.com/shivanjayb/uiux-studio) · [Host-specific installation guide](https://github.com/shivanjayb/uiux-studio/blob/main/docs/INSTALLATION.md) · [Download releases](https://github.com/shivanjayb/uiux-studio/releases)

A portable AI-agent skill for researching, testing, developing and improving local web interfaces. It combines a detailed applied knowledge base, explicit syllabus traceability, specialist-agent procedures, executable preparation tools, surveys, lifecycle gates and guarded source fixes. It supports HTML/CSS/JS/TS/React/Vue projects. Python 3.10+; standard library only for bundled tools.

The knowledge inventory was checked against the supplied **official three-page syllabus**, course 2313402, K.K.Wagh Institute of Engineering Education and Research, Pattern 2023, Semester VII. It maps **120 atomized named topics/subtopics** across Units I–V (26/27/16/23/28), three textbooks, four reference books, two e-books and the MOOC link. See the [complete coverage matrix](references/syllabus-coverage.md), [individual definitions](references/topic-notes.md) and [source/provenance](references/syllabus-source.md).

This is detailed applied syllabus coverage, not all seven books reproduced or claimed to have been fully read. The full texts were not supplied or obtained. Public publisher/author material was inspected where available; access limits and edition discrepancies are documented in the [reading register](references/books.md). The original syllabus says first edition while naming the third-edition Designing Interfaces authors, and uses an inconsistent Cooper entry; those discrepancies are preserved. Galitz's prescribed edition is the second edition.

## Expanded reading procedures — version 2.1

The expansion adds **61 original agent procedures** across all seven reading lenses, grounded in a **39-record source/access register**. It includes the ten author concept pages for Laws of UX, Tidwell's complete public author paper, Pearson's fifth-edition catalog entry, the Galitz second-edition companion/access limits plus third-edition public contents/excerpt, HCI author outlines and two complete teaching handouts, and a complete fourth-edition About Face sample as an explicit supplement. It does not silently replace assigned editions or claim full-book reading.

Read the [procedure index](references/reading-procedures/index.md) and [inspected-source register](references/book-research-sources.md). New `book-methods.json/.md` outputs select applicable-role procedures, include source links/edition/access boundaries and start as not executed. Specialist briefs now assign actual procedure IDs and reference sections so the added knowledge guides review and development. The Python source-rule count and narrow automatic-fix scope remain as documented.

## Use the skill through an AI agent

Supply the entire `uiux-studio` folder, not just SKILL.md. With a host that supports installed skills, invoke:

```text
$uiux-studio
$uiux-studio test
$uiux-studio test accessibility usability
$uiux-studio research
$uiux-studio develop
$uiux-studio update Improve the booking dialog and its error recovery
```

`/test uiux-studio`, `/research uiux-studio`, `/develop uiux-studio` and `/update uiux-studio …` are understandable **prompt conventions**. This package does not register global slash commands in every host. In a plain chat, say “Read SKILL.md and run uiux-studio in test mode on this project.” Exact skill installation UI depends on the product; the folder can be placed in a supported local skills directory where available. For current documented Codex setups, the user location is `~/.agents/skills/uiux-studio`; consult the host-specific guide for configured/legacy locations. This delivery does not install or alter host settings.

| Mode | Host-agent behavior |
|---|---|
| full (bare name) | Establish goals/context, prepare research, run applicable specialist reviews, implement authorized local improvements, verify and report |
| test | Read-only source/browser/expert reviews, distinct specialists, evidence and not-tested gaps; no source edits |
| research | Research decision, methods, recruitment/consent draft, surveys/interview/task guides and analysis plan; actual collection only if separately available/authorized |
| develop | Requirements, IA/flows, visual/components/states, implementation and validation |
| update | Diagnose and implement the requested local change, check shared consumers and retest |

Sections: accessibility, usability, visual, interaction, performance, visualization, research. Test mode dispatches actual specialist agents when the host supports delegation, queues within available slots and integrates their findings. Without delegation it performs labeled sequential passes. Review agents do not mutate source; the lead integrates decisions and changes. The [orchestration contract](references/orchestration.md) explains assignments, result format, deduplication and verification.

A usability agent can perform an expert walkthrough; it cannot substitute for actual users. A source-only agent cannot truthfully complete screen-reader/browser/performance checks. Missing capabilities remain visible, and full mode continues with the supported work rather than fabricating results.

## Run the executable helpers

From the skill folder:

```bash
python3 scripts/studio.py full /path/to/app --out /path/to/new-review --config assets/research-config.json
python3 scripts/studio.py test /path/to/app --out /path/to/new-tests
python3 scripts/studio.py test /path/to/app --section accessibility --section usability --out /path/to/new-focused-review
python3 scripts/studio.py research /path/to/app --out /path/to/new-research
python3 scripts/studio.py develop /path/to/app --out /path/to/new-development
python3 scripts/studio.py update /path/to/app --goal "Improve the booking dialog" --out /path/to/new-update
```

Use an existing project directory (it may be empty for develop) and a **new output directory outside it**, not its ancestor. Quote actual paths. `--section` is repeatable; a focused run includes relevant shared topics (for example, forms in accessibility review) without launching unrequested roles; unrelated topics remain outside the selected scope, not passed. Research mode supports the research section. `--exclude basename` skips additional directory names. Without `--config`, generic tasks/audience are generated and should be tailored.

**The helpers prepare work packets; they do not independently launch LLM agents, drive a browser or implement a redesign.** An AI host reads the generated briefs and executes SKILL.md using its actual tools. A plain terminal user receives static findings, instruments, ledgers and review instructions. There is no hidden API key, external agent service or project-code execution.

Generated work packets include:

- review-plan.json: selected mode, sections, stages and unknown capabilities;
- agent-briefs/: distinct specialist prompts; agent-results.json initially pending, never falsely complete;
- coverage-ledger.json: all 120 topics with pending/out-of-scope states and knowledge routes;
- book-methods.json/.md: selected researched procedures with source/edition limits, evidence requirements and pending status;
- audit.json/.md for non-research modes: fifteen static source heuristics, confidence and limitations;
- checklists.md and quality-gates.md;
- findings.json/.md, changes.md, verification.md initialized explicitly as unperformed host work;
- four research form types in JSON/Markdown/HTML, a research plan and session guide for relevant modes.

The host updates these records with real results. Empty merged findings initially means **unreviewed**, not issue-free. A successful helper exit is not proof that an app meets the baseline.

## Lower-level audit, survey and guarded-fix commands

```bash
python3 scripts/uiux.py audit /path/to/app --out /path/to/new-audit --fail-on high
python3 scripts/uiux.py surveys --config assets/research-config.json --out /path/to/new-surveys
python3 scripts/uiux.py surveys --out /path/to/new-discovery --kinds discovery accessibility
python3 scripts/uiux.py checklist --out /path/to/new-checklists

# Preview only; inspect the diff before applying within the authorized edit scope
python3 scripts/uiux.py fix /path/to/app --out /path/to/new-plan
python3 scripts/uiux.py fix /path/to/app --apply /path/to/new-plan/fix-plan.json --out /path/to/new-application
python3 scripts/uiux.py restore /path/to/app /path/to/new-application/rollback.json --out /path/to/new-restoration
```

The only Python automatic fix adds noopener to eligible literal HTML target=_blank links. It preserves existing rel tokens, rejects ambiguous/template syntax, checks plan/source hashes and paths, saves original bytes and refuses rollback over later edits. Review opener-dependent integrations. General UI fixes are performed by the host agent under the [development procedure](references/development-and-improvement.md), not by pretending one script can repair every website. See [fix guards](references/fix-safety.md).

Survey HTML files provide local optional form controls but no submit/storage/backend. They are review previews, not a hosted collection service or validated psychometric scale. Use [research guidance](references/research-playbook.md) for actual consent, pilot, recruitment, observation and analysis. Never label generated responses actual research.

## Knowledge included

The five-unit map retains the official named coverage, while substantial references explain how to use it: human cognition/perception; visual hierarchy, typography, color, composition and consistency; research methods and metrics; psychological principles; cognitive/task/dialogue models; response-time/service quality; menus, forms, commands and devices; accessibility across interaction methods; design management and implementation; visualization taxonomy/tasks; professional practice and impact. Every named topic has a direct definition and a route to these shared procedures rather than repeated boilerplate.

Historical tools, roles and career topics are background knowledge. An ordinary website need not implement virtual reality, every menu pattern, every study method or a chart to “pass the syllabus.” The [minimum gates](assets/minimum-quality-gates.md) define a useful scoped baseline with evidence; they cannot guarantee universal usability, accessibility for every person or legal conformance.

## Limitations, data and return codes

Source inspection is partial: no JavaScript execution, AST, component expansion, browser renderer, computed contrast, live assistive technology, performance measurement or real participants. React/Vue and markup-like JS/TS candidates have low confidence. Test actual task behavior using host capabilities and preserve what wasn't tested. See the [rule contract](references/rules-and-coverage.md).

Default excludes are dependencies/build/cache directories; symlink files/directories are not followed, UTF-8 files over 2 MB/unreadable/binary-like files are skipped. Reports contain local paths/source excerpts; rollback stores prior source. Keep outputs private as appropriate. No bundled script sends data or makes network requests.

Return codes: 0 prepared/completed its stated tool operation; 1 lower-level audit crossed requested fail-on severity; 2 invalid input/operation failure; 3 source audit incomplete (no supported sources or skipped files). Develop preparation may return 0 for an empty project because planning is valid; it still records no-supported-files and no implementation. Core `uiux.py run` remains a static audit/research bundle, not the host's full workflow.

## Tests and package validation

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_package.py .
python3 scripts/validate_package.py . --zip /absolute/path/to/skill.zip
```

Tests cover source behavior, mutation safety/rollback, mode isolation, truthful pending statuses, curriculum references and generation. The package validator checks frontmatter, Python syntax, local reference targets and archive paths/CRC/content hashes. The delivered validation report records actual host/test results; it does not certify an unknown website.

The ZIP contains one uiux-studio root. No virtual environment, user project, participant data, book PDF or embedded PDF active content is included. Original guidance/code may be adapted; linked third-party books and standards retain their respective terms.
