# B2 — Psychological principles as testable design hypotheses

## Evidence boundary

The first edition's publisher record is retained in the reading register. For this expansion, all ten corresponding pages on [Jon Yablonski's author-maintained site](https://lawsofux.com/) were read. The current site can differ from the 2020 text. Each linked concept below is an author explanation; the numbered review steps, examples and output contracts are UIUX Studio's original procedures. Never turn a tendency into a universal score or claim a causal improvement without testing it.

## UX-01 — Familiarity and model transfer

[Jakob's law](https://lawsofux.com/jakobs-law/) concerns expectations carried between products. First identify the audience's likely reference experience and the task, then compare labeling, placement, control semantics and result. Preserve useful conventions; test a novel interaction against a familiar alternative if it imposes learning. For a redesign, assess the cost of relearning and provide appropriate transition support within the product's scope. Don't add a permanent second interface solely because an example used a temporary switch.

**Evidence:** expected versus actual action/result, first-encounter errors and explanation of a justified exception. **Output:** convention/mismatch record, not “copied a competitor.”

## UX-02 — Target acquisition

[Fitts's law](https://lawsofux.com/fittss-law/) relates acquisition to size/distance. Measure the real clickable area and adjacent targets; inspect where task attention and action occur. Check precision demands, overlap, reach and accidental activation using supported pointer/touch inputs. Consider moving or enlarging the appropriate target without covering content or other controls. Distinguish the visible icon from its interactive box.

**Evidence:** measured target/context, input method, errors and task outcome. Use the applicable accessibility criterion separately. Don't infer compliance from Fitts's formula or use uncalibrated coefficients to invent completion time.

## UX-03 — Complex choice

[Hick's law](https://lawsofux.com/hicks-law/) suggests reviewing decision complexity. Inventory what a person must compare and which distinctions matter. Improve meaningful grouping, labels, filtering or progressive disclosure; keep valid options discoverable. Compare a representative known-item and exploratory task before/after. A tiny menu with ambiguous categories can be worse than a larger understandable set.

**Evidence:** decision step, confusion/assistance, selection correctness and measured timing if actually observed. **Output:** choice-structure rationale. Don't simplify until the options become meaningless abstractions.

## UX-04 — Memory and chunking

[Miller's law](https://lawsofux.com/millers-law/) is not a seven-item menu limit; the author's page explicitly cautions against that interpretation. Trace information carried across views, meaningfully group related entries and preserve visible context. Check whether labels and summaries help recognition, and whether errors force re-entry. Use the relevant audience's knowledge instead of assuming arbitrary chunks are meaningful.

**Evidence:** cross-step information burden, grouping rationale and actual comprehension/retention when studied. Do not claim memorability from an immediate expert review.

## UX-05 — Tolerant, unambiguous input

[Postel's law](https://lawsofux.com/postels-law/) motivates reasonable tolerance. List accepted inputs and boundaries; try harmless spacing/case/format variations, empty/boundary values and genuinely invalid data. Normalize only when meaning is preserved, display the interpreted result where important and explain remaining requirements. Preserve original safe input after failure.

**Evidence:** input → normalized interpretation → validation/result matrix. Never broaden acceptance by weakening authorization, ignoring unsafe input or guessing an ambiguous date. Coordinate with existing business/data contracts.

## UX-06 — High-impact moments and endings

[Peak–end rule](https://lawsofux.com/peak-end-rule/) draws attention to intense and final moments. Trace the entire journey, identifying uncertainty, rejection, costly mistakes and completion. Verify that a consequential result is accurate, understandable and retrievable; examine recovery after an unsuccessful ending. Ask neutral post-task questions if real participants are available.

**Evidence:** journey moments and observed/said distinctions. Don't retain harm earlier in a journey because the final celebration looks delightful, or invent a satisfaction effect from a visual change.

## UX-07 — Appearance versus observed performance

[Aesthetic–usability effect](https://lawsofux.com/aesthetic-usability-effect/) can make a polished interface feel easier. Keep preference ratings separate from completion, correctness, errors and assistance. Inspect whether praise masks a failed task. When comparing alternatives, control material functional differences before attributing an effect to aesthetics.

**Evidence:** task outcomes alongside self-report and visual observations. Correct behavior and legibility can need improvement even when people like a screen.

## UX-08 — Meaningful distinctiveness

[Von Restorff effect](https://lawsofux.com/von-restorff-effect/) supports examining competing emphasis. Identify what legitimately deserves notice, then inspect whether multiple primary-looking buttons, motion or decoration compete with it. Use more than color to distinguish consequential meaning and preserve readable focus/state cues.

**Evidence:** priority-to-appearance comparison, access/state checks and task discoverability if observed. Avoid making every element louder or using salience to conceal a user's preferred choice.

## UX-09 — Placement of unavoidable complexity

[Tesler's law](https://lawsofux.com/teslers-law/) prompts a responsibility review. List the necessary decisions/calculations and identify who handles them. Automate routine work only where the system has the right data and can expose consequential interpretations. Leave meaningful user choices understandable and reversible where possible. Evaluate manual override and failure conditions for the proposed automation.

**Evidence:** responsibility matrix, eliminated redundant work and retained control. Hiding complexity until an unexplained error is not simplification.

## UX-10 — Responsiveness with truthful feedback

[Doherty threshold](https://lawsofux.com/doherty-threshold/) emphasizes responsiveness. Define input-to-acknowledgement, usable-result and full-completion intervals; measure representative conditions and variability. Use honest pending/status feedback and appropriate cancellation/recovery. Distinguish perceived waiting from actual correctness.

The author's page discusses a 400 ms heuristic and perceived-performance techniques; this skill does **not** adopt it as an unconditional site-wide SLA, endorse fabricated percentages or introduce delays merely to create trust. Choose a task-grounded budget, respect motion preferences and report actual measurements. **Output:** response interval/method/results plus pending/failure behavior, with unsupported measurement left not tested.

## UX-11 — Ethics and evidence before optimization

The public first-edition contents also names ethical responsibility and applying principles. This agent procedure checks whether defaults, friction, social feedback, reward loops or progression serve informed user goals. Examine consent, cancellation, reversibility and vulnerable contexts. Compare business benefit with user burden, and reject misleading urgency or asymmetric control. Do not conclude ethics from a conversion metric.

## UX-12 — Principle experiment record

Write: observation → candidate mechanism → alternative change → predicted task effect → required evidence → guardrails → result/uncertainty. Several laws can motivate the same change; that is not independent proof. Use the [research playbook](../research-playbook.md) for actual studies and [timing/model notes](../interaction-models.md) for calibrated prediction. All procedures can run as expert preparation with explicit participant gaps; actual participant outcomes cannot be generated by agents.
