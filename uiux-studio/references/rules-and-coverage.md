# Source rules, reports and coverage

All findings start as `needs-review`. A match is not a verified defect. HTMLParser interprets markup; it does not execute JavaScript, expand components, parse a JS/TS AST or calculate accessible names. CSS matching is textual. `.js/.ts/.jsx/.tsx/.vue` content is inspected for markup-like source, not compiled; false positives/misses are expected. HTML fragments don't receive full-document metadata checks.

| Rule | Source cue | Confidence and validation needed |
|---|---|---|
| IMG_ALT | Literal img lacks alt attribute | Check informative vs decorative purpose, dynamic props, rendered name and equivalent content. |
| FIELD_LABEL | Input/select/textarea lacks recognized label, wrapping label or ARIA name | Check DOM naming, visible instructions and references. Placeholder is not a label. Hidden/button-like input types are excluded. |
| EMPTY_ACTION | Literal a/button has no detected text, ARIA name or child image alt | SVG names, title, generated content and dynamic labels may be missed. Confirm role/name/action. |
| DOC_LANG | Full HTML document lacks nonempty lang | Check locale and actual document language; no automatic language guessing. |
| DOC_TITLE | Full HTML document lacks nonempty title | Check framework route/head generation and runtime title. |
| VIEWPORT | Full HTML document lacks viewport metadata | A responsive-design hint; not a compliance failure. |
| DUPLICATE_ID | Same literal id appears twice within one source file | Conditional branches can be mutually exclusive; runtime repetition can introduce unseen duplicates. |
| HEADING_ORDER | Literal heading skips a level, including initial h2+ | Hierarchy cue only; inspect document structure and context. |
| POSITIVE_TABINDEX | Literal tabindex is a positive integer | Test focus order, including dynamic elements. |
| ZOOM_DISABLED | Literal viewport disables scaling or caps maximum scale at 1 or less | Browser handling varies; test resize and reflow. |
| BLANK_REL | Literal a target=_blank lacks noopener token | Low severity hardening/navigation cue; contemporary browsers often isolate implicitly. Only eligible literal HTML links can be fixed. |
| FOCUS_OUTLINE | Source contains outline:none or outline:0 declaration | Low confidence: replacement indicators, inactive rules or comments can explain matches. Test focus in rendered states. |
| CLICK_ONLY | Literal div/span has click handler | Candidate only; keyboard handlers, semantics and focusability may already exist. Test actual behavior. |
| AUTOPLAY | Literal audio/video includes autoplay | Muting, duration, motion, controls and context matter. Test applicable criteria and preferences. |
| DIALOG_REVIEW | Literal dialog or role=dialog | Review reminder, even if implemented correctly; not a claim of defect. Test name, focus, dismissal and return. |

Default exclusions: `.git`, `node_modules`, `dist`, `build`, `coverage`, `.next`, `.nuxt`, `vendor`, `__pycache__`. `--exclude basename` adds directory names, not glob patterns or individual filenames. Audit discovery skips symlink directories/files. UTF-8 source files over 2 MB, unreadable files and binary-like files are skipped and reported where discovered. No gitignore parser is used: add generated/private directory basenames explicitly. Input code is never executed or uploaded. Reports contain local paths and source excerpts; rollback contains complete prior contents of changed files. Review before sharing.

## Report contract (schema version 1)

`audit.json` has: schema_version, tool_version, generated_at (UTC), project (absolute local root), scope, files_scanned, scanned_paths, excluded_directories, skipped, coverage_status, summary, limitations, findings.

Each finding has id (stable only within that sorted run), rule, severity, unit, principle, path (project-relative), line (1-based), evidence (up to 240 characters), confidence, status, recommendation and auto_fix_available. The availability flag identifies the rule/file family; the fix planner applies stricter syntax guards and can decline the individual candidate. Summary counts are raw heuristic matches, not a UX score or verified issue count. Heading-order and dialog reminders can remain even after correct design.

Exit codes: 0 = command completed (can include findings); 1 = requested fail-on threshold reached; 2 = invalid input or operation failed; 3 = audit incomplete because no supported files were scanned or files were skipped. Threshold failure takes precedence over code 3; inspect coverage in JSON either way. Excluded directories are outside requested source scope and do not trigger 3. An empty supported project is never reported as complete coverage.

## Manual validation still required

Inspect rendered color contrast (including backgrounds, gradients, opacity and states), target sizes/spacing, focus appearance/obscuring/order, keyboard and screen reader operation, names/descriptions/errors, landmarks, responsive reflow and text zoom, motion/captions, routes/head changes, localization and content comprehension. Test form recovery, dialogs, async transitions, authentication, navigation history, permissions and task completion. Measure actual service quality with representative device/network/data conditions. Review consent, sharing and accessibility requirements in the relevant context.

Static matches cannot establish all principles from Units I–V or any book. Keep not-tested evidence visible in the lifecycle gates, and use real task observations to validate priorities.
