# B4 — Usability engineering, evaluation and interaction choices

## Evidence and edition boundary

[The author's bibliography](https://www.cs.umd.edu/~ben/books.html) identifies the fifth edition. A [Pearson India catalog](https://in.pearson.com/content/dam/region-growth/india/pearson-india/About-Us/pdf/CSE_2017.pdf), PDF page 118 / printed 110, supplies its chapter structure and summary. The regional ISBN in that catalog differs from the syllabus's ISBN; no equivalence of pagination is assumed. [The author's rule summary](https://www.cs.umd.edu/~ben/goldenrules.html) explicitly identifies its wording with the **sixth** edition. It is a labeled supplement, not exact fifth-edition text.

The catalog confirms coverage of usability, design theory/process, evaluation, manipulation/virtual systems, menus/forms/dialogs, commands, devices, collaboration, service quality, appearance/function, help, search and visualization. A contents list confirms scope, not detailed chapter arguments. The methods below are UIUX Studio's original agent procedures, informed by that scope and the public principles.

## DU-01 — Define measurable usability requirements

Choose actual users, tasks and environments. Establish a baseline or state when none exists. Define effectiveness (what qualifies as a correct outcome), efficiency (the interval and allowed help), learning/retention questions and satisfaction evidence appropriate to the product. Separate business throughput from users' needs and safety.

Write the requirement with measure, collection method, test context, target or decision rule and responsible owner. A vague requirement such as “intuitive and fast” cannot guide acceptance. Don't invent a target from a textbook example or equate unmeasured measures with a failure.

**Output:** usability specification linked to tasks. **Verification:** actual observations plus sample/context and uncertainty; use expert preparation when users are absent. A source audit is one input, not a usability measurement.

## DU-02 — Organize design work and decisions

Assign requirements, design guidance/processes, tools and evaluation responsibilities. Choose useful review points within the actual delivery method. Include users/domain knowledge without asking participants to supply a complete design solution. Keep a rationale for important tradeoffs, particularly when a shared component or release constraint affects several tasks.

Inspect whether the team's acceptance gate covers behavior and access as well as a screenshot. For a small correction, a short issue-to-fix record may be enough; a framework migration requires separate scope. **Output:** decisions, owners, constraints and evaluation plan. **Failure to avoid:** adding a heavyweight process solely to demonstrate knowledge of design management.

## DU-03 — Translate the eight-rule lens into observable checks

| Review lens | Original task-level check |
|---|---|
| Consistency | Compare equivalent operations, language and states across routes; document an intentional exception. |
| Varied users | Verify novice guidance, efficient practiced paths and the access/device scope actually supported. |
| Feedback | Confirm an action has useful acknowledgement and an accurate outcome, without noisy unrelated interruption. |
| Closure | Check that a sequence ends with a comprehensible, verifiable task result. |
| Prevention/recovery | Exercise predictable mistakes and verify correction without unnecessary lost work. |
| Reversal | Identify the meaningful unit of undo/cancel and test its actual limits. |
| Control | Check whether unexpected movement, imposed sequencing or blocked cancellation interferes with a goal. |
| Memory burden | Trace information users must remember or re-enter between views. |

These paraphrased lens names are not edition-exact quotations. Do not mechanically gray every unavailable action, force all long forms onto one view or impose a seven-item limit based on a historical example. **Output:** task/state evidence tied to the specific issue, not an eight-checkbox certificate.

## DU-04 — Select an interaction style

Compare direct manipulation, visible menus/forms, typed commands and natural language according to task, audience expertise, device and repeat frequency. Assess discoverability, precision, feedback, error recovery and appropriate expert shortcuts. A compact command can help practiced repetitive work while being inappropriate as the only novice path.

For manipulation, test visible object/state, the mapping from action to result and appropriate recovery; provide an equivalent supported alternative to precision/drag when necessary. For forms and menus, apply the detailed interaction protocol rather than assuming a toolkit enforces correct semantics.

**Output:** style decision and test scenarios. **Retest:** primary and alternate paths with relevant access methods. Virtual-environment knowledge informs relevant spatial interfaces; it does not require adding immersion to a conventional website.

## DU-05 — Combine expert, participant and acceptance evidence

Use expert inspection to identify candidates early, participant observation to learn how target people actually work, and acceptance checks to verify a defined requirement. Record what each method supports and cannot show. A reviewer role is not a participant cohort.

Choose realistic tasks and include failure/recovery, then reconcile duplicate symptoms and differing recommendations. Preserve the distinction between a hypothesis, reproduced browser issue and participant observation. **Output:** issue record with expected/actual, evidence type, impact, confidence and retest. **Verification:** the affected outcome after a change, plus shared-component regressions.

## DU-06 — Service quality, help and information work

Service review must measure the relevant interval and variability, inspect reliability and preserve work. Help should answer a real task question in context, remain accurate and return users to their work. Search should expose current criteria, meaningful results, no-match guidance and result-to-task continuation. Visualization should support an information question with accurate scope, units and alternatives.

For each capability present, select the relevant [test protocol](../testing-protocols.md) and [HCI support procedure](hci.md). Do not add help centers, search or charts where the product has no need. **Output:** targeted scenarios with measured or explicitly unmeasured performance and actual task evidence. The fifth-edition catalog supports these topic areas; it is not proof of every implementation recommendation here.
