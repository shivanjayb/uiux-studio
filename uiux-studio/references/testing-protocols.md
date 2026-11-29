# Specialist testing protocols — Units II–V

Read the matching knowledge reference before executing its protocol. Use available tools to reproduce behavior; source inspection and screenshots alone cannot complete browser tests. The accessibility specialist follows [accessibility-testing.md](accessibility-testing.md); research follows [research-playbook.md](research-playbook.md). Each reviewer returns findings and coverage, including correct behavior verified and checks not run. Do not equate an agent's simulated task walk with real participant research.

## Shared preparation

Capture product purpose, important tasks, routes, fixture data, browsers/viewports and test state. Preserve source in test mode. Confirm actions with external side effects are within scope before exercising them; use an isolated local/test account or synthetic data where possible. Do not delete real records merely to test delete. Review supplied code/scripts before executing project checks.

Give each finding: unique local ID; role; task; location/route/component; state; steps; expected/actual; evidence type; impact and people affected; confidence; relevant unit/principle/criterion; proposed change; verification recipe. Use an evidence path or tool observation where available. A screenshot filename without an actual captured image is not evidence.

Priorities: critical blocks a core task or creates serious unintended consequences; high makes a core task unreliable or excludes an access method; medium introduces recoverable friction; low is limited friction or polish. State reach/frequency separately if unknown. Do not automatically map every “law” to a critical defect. Keep source-tool severity separate from validated impact.

## Usability and information architecture specialist

1. Build a task inventory and expected completion criteria. Cover at least the identified critical tasks and their important alternate/recovery paths; choose depth based on actual product scope, not a universal number of pages.
2. Perform an expert cognitive walkthrough. At each step ask: will a newcomer form the relevant goal, notice an available action, connect it to that goal and understand feedback? Record the source of an expectation; do not teach yourself a hidden shortcut and count the task as discoverable.
3. Review information architecture and navigation. Check labels/categories, current location, back paths, deep links, search/filter/reset, no results and preservation of context. Examine broad/deep menu tradeoffs with the content. Do not prescribe a fixed menu count or force breadcrumbs into a flat task.
4. Inspect workload. What must be recalled? Are instructions visible at the point of need? Are repeated requests, needless steps or contradictory decisions making a task harder? Check whether simplification would remove legitimate capability.
5. Evaluate error prevention, feedback, closure, undo, cancellation and user control. Inspect success states for the actual outcome, not just a toast.
6. If real participants are available and collection is authorized, execute the study plan and report observations separately. Otherwise deliver expert hypotheses plus a participant-testing plan, explicitly pending.

Deliver a task walkthrough table, navigation/content issues, prioritized findings and participant-validation gaps. “I could complete it as a developer” is weak evidence of novice usability.

## Visual, consistency and responsive specialist

1. Inventory shared components/tokens and representative routes. Compare like roles across default, hover, focus, active, selected, disabled, loading, error, empty and success states actually implemented.
2. Check hierarchy, grouping, alignment, typography, whitespace, color meaning, icons and image purpose using [design-foundations.md](design-foundations.md). Identify task-relevant visual confusion, not merely aesthetic preference.
3. Review representative narrow/wide widths and content extremes. Test long labels, translations where supported, large values, missing images, empty lists and dense tables. Include zoom/reflow with the accessibility reviewer to avoid duplicate findings.
4. Inspect layout and reading order. A visual rearrangement must not create a confusing DOM/focus sequence. Check overlays, sticky layers and mobile navigation.
5. Identify the cause of inconsistencies: token, shared component, local variant, override or intentional exception. Propose a narrow system-level correction with affected-consumer checks.

Deliver rendered evidence where tools permit, component/state comparison, token recommendations and affected pages. Don't manufacture before/after screenshots, contrast measurements or brand guidelines.

## Interaction, forms, dialogs and commands specialist

1. Map component states and transitions. Check native buttons/links versus custom controls, menus, tabs, selection, toggles, sliders and commands according to the chosen pattern.
2. Exercise valid, invalid, empty, boundary and reasonably varied form inputs. Confirm labels/instructions, required states, input purpose, validation timing, error recovery and preservation of data. Distinguish a formatting inconvenience from unsafe validation.
3. Verify dialogue sequences: starting state, action, pending state, result and closure. Test cancel, escape/dismissal, navigation away, retry and double activation with synthetic data. Inspect irreversible actions with proportional safeguards.
4. For modal UI, test opening, entry point, focus navigation, background interaction, reading order, errors, closing and return location. For modeless UI, verify users can work elsewhere without losing context. Check nested/long content only where the app actually supports it.
5. Test pointer, touch, keyboard and relevant gesture alternatives; coordinate actual assistive-technology checks with accessibility. Verify drag/drop alternatives when required. For conversational UI, inspect misunderstood input and clarification without inventing chat functionality in a product that has none.
6. For collaboration/social participation, check visibility, permissions, conflict handling, sharing, notifications and reporting/control where relevant. Separate a potential permission defect from a demonstrated exploit; do not expand into an unrelated security audit.

Deliver state-transition issues, form/dialog evidence and a retest recipe. A role or key handler in source does not prove the entire interaction works.

## Performance and service quality specialist

1. Define the task and measured intervals: input acknowledgement, usable result, navigation readiness or end-to-end completion. Use available browser/network tools or established project checks. State when measurement is unavailable.
2. Measure representative conditions including relevant data volume, device/network constraints and cold/warm cases where supported. Record methodology, repeated observations and variability. Avoid presenting one machine's isolated timing as a universal result.
3. Exercise loading, slow response, timeout, offline, failure, retry and duplicate-submission behavior in a controlled environment. Inspect cancellation and preservation of work. Do not create production load without authorization.
4. Review images/fonts/layout shifts and unnecessary work when evidence connects them to user friction. Check perceived feedback independently of actual completion. Don't replace useful features solely to improve a synthetic score.
5. Identify a narrow cause and verification method. Optimizations must preserve correctness and accessibility; hiding errors or fake progress is not improvement.

Deliver measured values with conditions, service-state issues and limits. If only source is available, label performance concerns hypotheses and leave measured gates pending.

## Visualization and data-task specialist

1. Establish the information task and data provenance. Classify data as 1D/2D/3D, temporal, multidimensional, tree or network where useful; don't force a chart into an irrelevant taxonomy exercise.
2. Choose whether the task needs overview, zoom, filter, detail, relate, history or extract. Verify the implemented interaction and current filters/selections. A chart library example does not prove users can answer the intended question.
3. Inspect encodings, scales, units, baselines, denominators, ordering, legends, rounding, missingness and uncertainty. Check whether the chart implies unsupported comparisons or hides relevant categories.
4. Test access without color, pointer hover alone or perfect vision; provide an equivalent text/table pathway when appropriate. Inspect focus and selected/filter state.
5. Review large, empty, extreme and stale data conditions; performance; export context; and whether users can recover/reset. Mark visualization not applicable with a reason if none exists. Never add a dashboard just to satisfy the syllabus.

Deliver task-answering evidence, data/encoding issues, accessibility coordination and coverage limits. Don't fabricate data quality or numerical accuracy from a screenshot.

## Research readiness specialist

Review whether audience, goals, personas, requirements and success measures are evidenced. Inspect supplied research ethics, instruments, recruitment and analysis if present. Generate the missing study materials needed for the decision. Record absent evidence without blocking all ordinary engineering fixes. Do not label “no supplied research” a confirmed usability defect or invent findings to fill the report.

## Merge, retest and exit

The lead groups duplicate manifestations by cause, preserving affected locations and specialist evidence. Resolve conflicting recommendations through task impact and existing constraints. Reproduce high-impact issues before implementation when possible. After changes rerun relevant tests and affected browser tasks, verify shared components and record residuals. Stop iterative repair when the authorized baseline/scope is met or a real dependency blocks further progress; report the exact gap rather than repeatedly applying guesses. No universal score or “perfect UX” claim is emitted.
