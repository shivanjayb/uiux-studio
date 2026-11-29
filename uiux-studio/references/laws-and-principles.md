# Laws, usability principles, timing and dialogues — Units I–V

These are decision lenses, not a rule that every interface must be identical. The brief concept names relate to the official syllabus and related reading; the review methods and examples are original practical applications. [Laws of UX](https://lawsofux.com/) is an author-maintained reference, not an exhaustive checklist or a substitute for evidence. Avoid treating psychological tendencies as guarantees for every person or context.

## Psychological lenses

| Lens | Ask during review | Design/test consequence |
|---|---|---|
| Jakob | What useful expectations will people bring? | Keep familiar navigation/control behavior unless a tested benefit justifies a change. Compare the task with relevant platform conventions, not every competitor's decoration. |
| Fitts | How difficult is the target to acquire with the supported device? | Inspect size, spacing, position, reach and precision. Measure real targets; verify touch and pointer behavior, not just CSS width. |
| Hick–Hyman | Where does the task require an unnecessarily complex choice? | Group and name alternatives; expose the distinctions that matter. Search/filter can help a large set. Don't delete legitimate options just to reduce count. |
| Miller / limited memory | What must be remembered across steps? | Keep choices/status visible and group meaningfully. Do not impose seven menu items or assume one capacity estimate fits all tasks. |
| Postel | Which harmless format variations create needless errors? | Normalize safely where unambiguous, explain accepted formats and preserve input. Do not weaken security or accept ambiguous dates merely to be tolerant. |
| Peak–end | Which difficult moments and endings shape the journey? | Inspect interruptions, failure recovery and completion clarity. Improving the ending does not justify retaining avoidable harm earlier. |
| Aesthetic–usability | Is visual confidence masking task friction? | Check observed completion and errors alongside preference. Preserve visual quality while fixing behavior. |
| Von Restorff | Which difference actually deserves attention? | Limit competing emphasis; verify that primary and dangerous actions remain distinguishable without color alone. |
| Tesler | Who bears the unavoidable complexity? | Move routine computation to the system while explaining consequential choices. Don't hide essential complexity until an error. |
| Doherty / responsiveness | Does delay disrupt an ongoing interaction? | Measure interaction response under representative conditions and provide truthful feedback. A psychological threshold is not an automatic site-wide latency SLA. |

Additional useful reasoning: serial-position effects encourage deliberate ordering, not manipulation of consent choices; Pareto suggests testing a prioritization hypothesis with usage/task data, not asserting a measured 80/20 split; progress and completion cues can help orientation but must reflect real progress. Cognitive load, mental models, selective attention and chunking help explain observations. They are not measured by a source-code count of buttons.

## Usability principles for the curriculum

**Learnability:** predictability, familiarity, consistency and generalizability. Can a newcomer form the right expectation and reuse knowledge? Examine the first encounter and transfer between related tasks. Avoid teaching the answer during a test and then claiming discoverability.

**Flexibility:** permit appropriate alternatives in task sequence, device and interaction without creating inconsistent outcomes. Expert shortcuts can coexist with discoverable novice paths. Avoid requiring a single precise gesture or unnecessarily rigid input format.

**Robustness:** make state observable, completion understandable and recovery possible. Responsiveness and task conformance matter. A spinner that appears immediately is feedback, but it does not prove reliable completion.

**Norman-related review:** identify an action's affordance, perceivable signifier, mapping to its effect, relevant constraints and feedback. Ask whether the user understands both how to act and what happened. A fake button shape on an inert element does not establish usability.

**Mandel's three-rule lens in the recovered faculty notes:** user control, reduced memory load and consistency. Keep it distinguishable from the eight-rule list. Evaluate constraints in context: preventing a dangerous action can be useful control design when explained and recoverable.

**Shneiderman lens:** consistency, universal usability, informative feedback, closure, error prevention, reversibility, user control and reduced recall. The [author's public summary](https://www.cs.umd.edu/~ben/goldenrules.html) identifies its version with the sixth edition; it is not evidence of exact fifth-edition wording. In this package each lens prompts a specific task observation; no checklist alone demonstrates success.

## Timing, delay and quality of service

Define the measured interval. Input-to-feedback, input-to-visible-result, request latency and complete task time are different. Record device, network, data volume, cold/warm state, outcome and variability. A mean can hide severe slow cases; inspect distributions and failures where measurements are available. Do not invent timings from source or screenshots.

For immediate editing/selecting, delayed feedback can cause repeated input. For a background operation, acknowledgement plus accurate continuing status may be more useful than blocking the entire interface. For a long operation, provide cancellation or a clear reason it is unavailable, preserve work, and explain what happens if the user leaves. Choose thresholds from task needs and measured baseline.

Separate **feedback speed** from **service completion**. An optimistic update needs honest reconciliation when the server rejects it. Disable or deduplicate a consequential submit only while necessary; explain the pending state. Handle retry carefully so a double click or network timeout cannot create duplicate bookings/payments. A shorter animation does not resolve slow backend work.

Timeouts require recovery. If a session is expiring, explain consequences and provide an appropriate extension opportunity when applicable. Preserve form contents safely. Don't reset a task silently or require rapid action without an appropriate justification and alternative. A test should cover slower reading and alternate access methods, not merely a fast developer click path.

Loading states should communicate what is happening without misleading numerical certainty. Unknown-duration work should not display a fabricated percentage. Empty, no-results, denied-permission, offline and error states require different explanations. Avoid endless spinners and success messages before actual completion.

## Dialogue principles: interaction sequences, not only modal windows

A dialogue is an exchange between user and system. A complete sequence has a clear start, relevant choices, an understandable effect and closure. Design state transitions explicitly: idle → editing → validating → submitting → success or recoverable error. Include cancellation, navigation away and retries where relevant.

Check whether the system asks for information already known, reveals useful constraints before entry, preserves context and offers suitable defaults. Defaults should be predictable and reviewable, particularly for irreversible choices. Avoid forced confirmation for trivial reversible actions; use undo where appropriate. Use proportionate confirmation or review for consequential actions.

For error messages state what prevented completion, what the person can do next and what happened to their input. Don't expose technical internals or blame the user. If the system is responsible, say so accurately. If the person lacks permission, provide an allowed next action rather than a button that repeatedly fails.

Modality is a workflow choice: use it when attention must remain on a bounded operation, not as the default container for all content. A long multi-step editing workflow may need a full page. A passive notification usually should not steal focus. An urgent alert requires a truthful reason for interrupting.

[W3C's modal pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) informs focus behavior, but the following review goes beyond a role attribute: open by keyboard, verify a useful entry point, inspect reading order, move both ways through controls, confirm background interaction is constrained when modal, test closing and cancellation, and verify a sensible focus destination afterward. Handle the case where the opener was removed. Test validation and pending states inside the overlay.

## Ethics and conflicting principles

Familiarity may conflict with a required change; minimal visual density may conflict with comparison tasks; tolerance may conflict with unambiguous validation; expert speed may conflict with novice safety. Name the competing goals and use the least disruptive option supported by evidence. Don't use scarcity, forced continuity, confusing cancellation or asymmetric consent as “psychology optimization.”

Prioritize functional access and task completion over fashion. Distinguish a standard requirement from a heuristic, and a heuristic from a style preference. A principle-based improvement remains a hypothesis until its relevant effect is checked.

## Finding template

Task/state → observed behavior → people affected → evidence type → applicable principle → plausible cause → narrow proposed change → tradeoff → verification. Example: a delayed booking response permits duplicate clicks; reproduce and inspect requests; propose pending feedback plus safe request deduplication; verify a single booking under repeated clicks, timeout and retry. This is stronger than reporting “Doherty law failed” without measuring anything.
