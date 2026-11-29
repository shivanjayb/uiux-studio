# B5 — A systematic screen and control review

## Evidence and edition boundary

The [official Wiley companion](https://bcs.wiley.com/college/bcs/redesign/instructor/0,,_0471084646_BKS_2019____,00.html) confirms second edition. Its public contents route did not expose chapter detail and its teaching slides are labeled password protected; those assets were not accessed. The prescribed second-edition full text therefore remains unavailable.

For additional lawful material, this expansion inspected the [third-edition publisher contents](https://www.wiley.com/en-us/The+Essential+Guide+to+User+Interface+Design%3A+An+Introduction+to+GUI+Design+Principles+and+Techniques%2C+3rd+Edition-p-9780470053423) and the [publisher's ten-page excerpt](https://catalogimages.wiley.com/images/db/pdf/9780470053423.excerpt.pdf). These are explicitly **third-edition supplements**. Its contents has a fourteen-step design process; don't silently call it a second-edition chapter sequence or a twelve-step process. No historical numerical study result in the excerpt becomes a promised benefit for this app.

The following GS procedures are UIUX Studio's original operational review sequence, organized around those public topic themes. Use relevant steps iteratively; they are not an inflexible build order. Units I, II, IV and V.

## GS-01 — Users and work context

Record sensory/motor/cognitive needs, prior knowledge, experience, goals, work environment and constraints relevant to the task. Look for memory and interpretation demands, not demographic stereotypes. Choose evidence from existing research or label assumptions. A user profile should change a design decision, not be decorative documentation.

**Output:** audience/task/context matrix. **Verify:** representative observations or explicit research gaps. Don't claim current users prefer an interface without studying them.

## GS-02 — Domain and business function

Identify the meaningful objects, relationships, information, operations and business constraints. Map the existing work and dependencies, distinguishing what people need from current implementation steps. Reuse a coherent style guide or component system where available, and record training/documentation needs.

**Output:** domain/task model plus requirements and constraints. **Verify:** the proposed flow serves actual outcomes and preserves important semantics. Don't replace a required approval or record field merely to shorten the page.

## GS-03 — Screen purpose and hierarchy

State the screen's purpose and main decision, then inspect starting point, information order, grouping, emphasis, density and reading flow. Validate actual text, empty/long/extreme data, resizing and relevant device constraints. Keep visual and semantic relationships aligned.

**Output:** annotated hierarchy/grouping decisions. **Verify:** necessary information and actions remain understandable under the selected conditions. Avoid replacing a comparison table with cards solely for fashion.

## GS-04 — Menu and route organization

Distinguish destination, command, information display and parameter selection. Review structure, grouping, wording, current state, unavailable actions and keyboard behavior for the chosen pattern. Determine how users stay oriented and recover from a wrong branch.

**Output:** menu/route/action map with actual task problems. **Verify:** choosing, dismissing, returning and direct entry. No fixed count or universal broad-versus-deep answer is asserted.

## GS-05 — Working surfaces and overlays

Choose page, panel, modal, modeless or another relevant surface according to the workflow and attention demand. Inspect title/context, scrolling, resizing, placement and relationship to the work beneath. Respect browser capabilities rather than imitating desktop controls unnecessarily.

**Output:** surface/state rationale. **Verify:** focus, reading order, background interaction, dismissal and return with long content and narrow layouts. A modal is not an automatic improvement over an ordinary page.

## GS-06 — Interaction devices

List actual input/output combinations and their constraints: precision, reach, speed, hearing/vision, key navigation and environment. Support meaningful alternatives where relevant. A design that looks fine under a mouse pointer can fail under touch, keyboard or magnification.

**Output:** device/access-method scope and test matrix. **Verify:** critical tasks using the methods claimed; missing methods remain not tested.

## GS-07 — Select controls by semantics

Define selection cardinality, available option count, known versus open input, data range, precision and action timing. Compare radio/checkbox/select/text input, constrained numeric entry, slider, tabs, tree or date selection only when appropriate. Use native supported controls where they fit; a custom widget needs full state and keyboard behavior.

**Output:** control-choice rationale and state inventory. **Verify:** labeling, values, invalid/boundary input and supported activation. Don't use a toggle for a delayed form submission without clear semantics, or a slider for a value requiring exact entry without an appropriate alternative.

## GS-08 — Text and messages

Use task-meaningful headings, labels, instructions and actions. Explain what went wrong, what happened to the work and how to proceed. Distinguish confirmation, warning, validation and system failure; avoid blaming the person or leaking implementation details.

**Output:** message-state/content matrix. **Verify:** relevant users understand the consequence and next action; don't judge clarity solely by word count.

## GS-09 — Feedback, guidance and assistance

Match the signal to importance and ongoing work. Inspect acknowledgement, status, result, recovery and help. Keep assistance accessible at the point of need without obscuring necessary controls. Unknown-duration work needs truthful status, not a fabricated percentage.

**Output:** feedback/help placement and behavior. **Verify:** actual pending/error/success transitions and a path back from help; don't infer runtime announcements from attributes alone.

## GS-10 — Language and inclusive access

Review supported locale formatting, long strings, names/addresses, directionality where applicable and equivalent access. Separate product scope from universal claims. Apply the accessibility protocol and current relevant criteria rather than treating a historical book as a complete modern standard.

**Output:** locale/access requirements, observed checks and gaps. **Verify:** real supported combinations, not hypothetical simulations reported as users.

## GS-11 — Meaningful imagery and symbols

Classify images/icons/graphics as task information, action or decoration. Check recognizability, consistency, necessary visible labels and contextual alternatives. Inspect crops, failure states and charts for actual information meaning.

**Output:** asset-purpose/name decisions. **Verify:** intended meaning is available through the relevant representation. Don't generate generic alt text as an automatic repair.

## GS-12 — Color roles and state

Review color's role in grouping, emphasis, meaning and legibility. Measure actual rendered combinations and relevant states; check non-color cues and user/theme variation. Preserve the product's identity while correcting specific barriers.

**Output:** role/state color evidence and narrowly scoped token changes. **Verify:** affected consumers and rendered states; “accessible” in a token name is not a measurement.

## GS-13 — Integrated layout

Bring content, controls, navigation and feedback together at the page/window level. Inspect spacing, alignment, order, content expansion, overlays and multiple scrolling regions. Correct shared causes without eliminating intentional task-specific differences.

**Output:** integrated layout rationale and affected routes. **Verify:** complete tasks at supported sizes and zoom, including software-keyboard and long-error conditions where relevant.

## GS-14 — Evaluate and refine

Choose expert inspection, prototype checks, participant work and acceptance tests for the decision. Capture actual baseline and post-change evidence. Preserve contradictory observations, error/recovery paths and regressions. Do not repeatedly modify style to silence a source heuristic.

**Output:** issue → decision → change → retest chain and remaining uncertainty. See [development](../development-and-improvement.md), [accessibility](../accessibility-testing.md) and [test protocols](../testing-protocols.md). The fourteen original GS procedures use public third-edition themes as a supplement; they do not claim detailed second-edition text access.
