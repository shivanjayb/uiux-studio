# Task, cognitive, timing and dialogue models

These are applied supplements for the syllabus's human psychology, theories, design process, interaction styles and response-time topics. They are not additional topics asserted to appear by name in the official course-content list. Use the simplest model that answers the actual design question. The [authors' HCI chapter index](https://hcibook.com/e3/chapters/) identifies cognitive models, task analysis, dialogue and system models; its public chapter outlines were inspected, not the complete textbook.

## Execution and evaluation

Analyze the distance between a goal, the action people think will achieve it, the system's actual state and the meaning people take from feedback. For a booking change, the intention is not “open a dialog”; it is “move my appointment and know that it changed.” Inspect where an available action is hard to discover, where its effect is uncertain and where success is difficult to interpret. This execution/evaluation lens is useful in a cognitive walkthrough; it does not require generating a mathematical score.

## Hierarchical task analysis

Decompose a goal into subgoals and actions, then specify a plan for their order and conditions. Example:

- Goal: change appointment.
- Subgoals: identify current appointment; inspect alternatives; choose suitable time; review consequences; confirm; verify updated record.
- Plan: if alternatives are unavailable, broaden criteria or stop with the original appointment preserved. If confirmation fails, explain whether anything changed before offering retry.

Compare the model with actual work and observed shortcuts. Don't make a task model merely mirror the current screen sequence; it should reveal avoidable steps and missing recovery. Record dependencies and alternate plans rather than assuming all actions must be sequential.

## GOMS and keystroke-level reasoning

Goals, operators, methods and selection rules can describe practiced task execution. A keystroke-level model estimates execution time from a chosen operator sequence and its assumptions. Common operator categories include key/button actions, pointing, homing between devices, mental preparation and system response. Their values depend on the model, user and context; do not invent precise constants or treat a novice as an error-free expert.

For a repeated export task, compare a toolbar route with a known keyboard shortcut only if users know both. Count meaningful operators, identify system waiting and state assumptions. Use the estimate to identify a promising alternative, then measure actual execution and errors. The shortcut may be faster for experts and less discoverable for novices; both can coexist. Such models do not predict satisfaction, learnability, accessibility or every error.

## Fitts and Hick–Hyman quantitative use

A commonly used pointing model is `MT = a + b * log2(1 + D/W)`, with distance D and effective target width W along the movement direction. Coefficients must come from a relevant empirical fit; this form is not a universal browser timing calculator. Compare task-relevant acquisition difficulty and verify real hit boxes, device and error rates.

A common choice model is `T = a + b * log2(n + 1)` under simplified assumptions. Choice familiarity, unequal probabilities, visual search and task organization can alter results. Do not calculate a menu's usability solely from item count. A well-organized large catalog may be more useful than hiding important choices. Name assumptions and prefer observed task evidence for product conclusions.

## Dialogue state models

Use a state-transition table when bugs arise from missing or inconsistent behavior. Each row needs current state, event, guard, action, next state and user feedback. Example for an edit form:

| Current state | Event/guard | System action | Next state and visible meaning |
|---|---|---|---|
| Viewing | Edit | Load current values | Editing, clearly identified record |
| Editing | Save with invalid input | Preserve values and explain errors | Editing/invalid, correction possible |
| Editing | Save with valid input | Start one authorized request | Pending, acknowledgement and suitable controls |
| Pending | Success | Reconcile canonical saved record | Complete, changed details verifiable |
| Pending | Failure/timeout | Determine known outcome and preserve work | Recoverable error, truthful retry guidance |
| Editing | Cancel | Discard only according to stated behavior | Viewing, prior record intact |

Inspect unreachable states, dead ends, conflicting transitions, unavailable cancellation and destructive actions lacking recovery. A state diagram describes intended behavior; execute the relevant transitions before claiming the app follows it. Dialogue notations can be diagrammatic or textual and should connect behavior to both presentation and system meaning, as emphasized in the [HCI authors' dialogue outline](https://hcibook.com/e3/chapters/ch16/).

For concurrent/background work, a single linear state machine can be insufficient. Model parallel pending operations or shared-resource conflicts explicitly only when the task needs it. Don't introduce formal complexity for an uncomplicated static page.

## Time and feedback models

Model user-visible response separately from request duration. Estimate what the user may do during the wait: continue, repeat input, switch tasks, cancel or abandon. Test uncertainty and variability, not just one target duration. A responsive acknowledgement must not conceal an uncommitted result. If modeling productivity, count correct useful outcomes and recovery time as well as fast actions.

This package deliberately avoids universal “all responses under X” gates. Use the product's requirements, available performance evidence and actual task constraints. Timing-law references help formulate questions; they cannot guarantee a human response or justify fabricated measurement.

## Model-to-test record

Question → chosen model → assumptions → task/sequence/state representation → prediction or suspected defect → test conditions → observed result → remaining uncertainty. Keep predicted estimates clearly separate from measured values and hypothetical users separate from participants.
