# B6 — Operational HCI principles and evaluation methods

## Evidence boundary

The authors' third-edition site provides chapter outlines and openly linked teaching resources. This expansion read the public outlines for software process, design rules, implementation, evaluation, universal design, help, cognitive models, task analysis, dialogue and groupware. It also read the complete official [chapter 7 handout](https://hcibook.com/e3-docs/slides/notes-pdf/e3-chap-07-3up.pdf), 7 PDF pages, and [chapter 9 handout](https://hcibook.com/e3-docs/slides/notes-pdf/e3-chap-09-3up.pdf), 14 pages. These are author teaching summaries, not full textbook chapters. Procedures and app examples below are original operational guidance.

## HC-01 — Select the right authority and abstraction

Distinguish a broad principle, a context-sensitive guideline, a specific applicable standard and a reusable pattern. Record which one supports the recommendation and the actual requirement if a standard is claimed. A heuristic violation is not automatically a standards failure; a stylistic preference is not a heuristic merely because it sounds principled.

Use broad principles to explore early alternatives and detailed project guidance to keep later implementation coherent. Resolve conflicts through context and task evidence. **Output:** principle/requirement/rationale record, with applicability and verification rather than a list of prestigious citations.

### A second principle lens from the same teaching handout

The chapter 7 handout also presents Norman's seven-principle collection. This is distinct from the later affordance/signifier vocabulary and from Shneiderman's rule list. Translate it into these original checks rather than conflating the lists:

| Principle theme | Original inspection question |
|---|---|
| Visible knowledge and learned knowledge | Is essential information available where needed, while useful learned patterns still transfer? |
| Simpler task structure | Can unnecessary steps be removed without losing necessary decisions, control or correctness? |
| Visible action and result | Can the person identify how to act and interpret the effect, bridging execution/evaluation gaps? |
| Useful mapping | Does the relation between control, object and result make sense in this task? |
| Appropriate constraints | Do constraints prevent meaningful errors without creating unexplained dead ends? |
| Design for mistakes | Can a person recognize, correct and recover from an error without disproportionate loss? |
| Standardization where needed | If a relationship cannot otherwise be made sufficiently understandable, can a suitable consistent convention reduce learning and misinterpretation? |

These checks don't substitute for actual task evidence or justify inflexible standardization. Record the applicable lens and the issue mechanism rather than attaching every principle collection to every finding.

## HC-02 — Evaluate learnability in five dimensions

The chapter 7 handout names predictability, synthesizability, familiarity, generalizability and consistency. Apply them as distinct questions:

| Dimension | Original operational test |
|---|---|
| Predictability | Before acting, can someone reasonably anticipate the effect from the available state and learned behavior? Test an ambiguous operation rather than asking whether the whole app is intuitive. |
| Synthesizability | After acting, can the person work out what changed? Verify delayed/optimistic updates and reconciliation, not merely that a click occurred. |
| Familiarity | Does relevant prior knowledge help the intended person identify an action? Don't assume a developer's conventions are the audience's conventions. |
| Generalizability | Can useful knowledge from one task transfer to a related task, including an unfamiliar case? Test the transfer rather than restudying the same task. |
| Consistency | Do equivalent situations yield comparable input/output behavior? Document a necessary exception instead of forcing identical appearance everywhere. |

**Output:** task/state/example for each relevant dimension, evidence and proposed correction. Retention and learning improvements need actual study conditions; an expert walkthrough cannot establish them.

## HC-03 — Evaluate flexibility in five dimensions

The same handout distinguishes dialogue initiative, multithreading, task migratability, substitutivity and customizability. Check each when relevant:

- **Initiative:** Can a person control the appropriate next action, or does an unjustified sequence monopolize the conversation? Keep necessary constraints understandable.
- **Multiple tasks:** Can relevant work be interleaved without losing state? Don't introduce parallel interfaces into a simple task solely to satisfy the term.
- **Responsibility transfer:** Which work moves between system and person? Automation needs transparent interpretation, boundaries and useful recovery/override.
- **Equivalent representations:** Are reasonable equivalent input/output forms supported without changing meaning? Preserve unambiguous units, data contracts and validation.
- **Customization:** Which changes are made by the person and which adapt automatically? Keep useful preferences persistent and adaptive behavior understandable; don't hide core capability behind required setup.

**Output:** relevant scenario and responsibility/representation/preference record. Test actual state continuity and correctness across alternatives. More options do not automatically mean more useful flexibility.

## HC-04 — Evaluate robustness in four dimensions

The chapter 7 frame includes observability, recoverability, responsiveness and task conformance. Inspect whether state can be understood, mistaken action corrected, communication pace interpreted and the actual goal completed. A functioning widget can still fail the task, and a status spinner can still hide an unknown outcome.

Test relevant errors, interrupted work, returns and alternate paths. Match recovery effort to consequence. Compare what the system offers with what the task needs; don't claim completeness simply because all existing buttons respond. **Output:** goal/state/result matrix and runtime evidence or explicit missing capability.

## HC-05 — Task and dialogue modeling

Use observations, interviews and existing documentation to model work without equating current screens with the user's goal. Decompose a meaningful task, list objects/actions and specify conditions and alternate plans. For interaction defects, build a small state/event/guard/action table, then inspect missing, inconsistent, irreversible or unreachable transitions.

The public [task outline](https://hcibook.com/e3/chapters/ch15/) and [dialogue outline](https://hcibook.com/e3/chapters/ch16/) support these topic connections. Detailed modeling instructions and limitations already live in [interaction-models.md](../interaction-models.md). **Output:** model, assumptions, predicted issue and executed transition evidence; keep estimates separate from measured results.

## HC-06 — Choose an evaluation setting and method

The chapter 9 teaching material distinguishes expert, user-involving, laboratory and field approaches. Frame the decision, lifecycle stage, context sensitivity, measures, interference and resources. A controlled environment supports comparison but can remove essential real-world context; field observation retains context while introducing noise and logistical complexity.

Choose a method that can answer the question. Expert cognitive walkthrough, heuristic inspection, literature review and model-based prediction generate different evidence from observed participant behavior. Transfer findings from prior research only when the relevant context and mechanism fit. **Output:** method choice, alternatives, assumptions and evidence boundary.

## HC-07 — Design an interpretable comparative study

Define the hypothesis, changed condition, measured outcome, representative population and assignment plan before collecting data. Distinguish within-person comparison (learning/order and carryover risk) from between-person comparison (group differences and recruitment demands). Use counterbalancing/randomization where appropriate and record actual exposure.

Inspect original data, missingness, failures and distributions before selecting an analysis. Report effect magnitude and uncertainty as well as any significance result. Don't adopt simplistic historical slide summaries as universal rules that a test is powerful/robust for every dataset. Select analysis for the actual outcome/design, and obtain appropriate statistical review when needed.

**Output:** study/analysis plan or results with provenance, not fabricated participants or p-values. No fixed participant count is supplied.

## HC-08 — Observe without rewriting the evidence

Use think-aloud when interpretation is important, noting its effect on behavior/time. Cooperative evaluation allows clarification but also changes the interaction; record researcher help. For post-task review, distinguish recalled explanation from contemporaneous intent. Audio/video/logs/notes have different completeness, intrusion and analysis costs; consent and minimization govern collection.

Questionnaires need an information need and analysis plan before wording. Physiological or eye-tracking signals require a suitable research design and expertise; gaze or arousal alone is not a usability diagnosis. **Output:** observation/protocol record separating seen behavior, statement and interpretation, plus unavailable evidence.

## HC-09 — Implement coherent behavior, support and collaboration

The [implementation outline](https://hcibook.com/e3/chapters/ch8/) distinguishes toolkit support from functional semantics; verify that the integration actually connects controls, state and outcome. The [support outline](https://hcibook.com/e3/chapters/ch11/) motivates assistance that fits the user's current need and remains accurate/unobtrusive. Check help content, context, accessible presentation and return to work.

For groupware, classify the real collaboration by place/time, shared information and coordination needs. Test latency, conflicting updates, permissions, shared state and recovery using authorized fixtures. A single-user component library does not establish correct multiuser behavior. **Output:** integration/help/shared-work scenarios, actual evidence and residuals. See [the authors' groupware outline](https://hcibook.com/e3/chapters/ch19/).

## HC-10 — Diversity and multimodal outcomes

The [universal-design outline](https://hcibook.com/e3/chapters/ch10/) broadens the review beyond one input channel and idealized user. Establish relevant sensory, physical, cognitive, age, culture and environmental variation. Test equivalent outcomes with supported methods; label actual assistive-technology checks accurately. Universal design is a direction of effort, not evidence that every person in every circumstance has been accommodated. Use the dedicated accessibility protocol for current criterion-level assessment.
