# UI/UX lifecycle gates

For every item record status (not tested / pass / issue / not applicable), evidence, owner and next action. A tick means evidence is recorded, not merely that a script ran. Add product-specific thresholds before testing. Unit and book IDs map to the references.

## Before building — research and definition

- [ ] **I · B2/B6:** Identify sensory, motor, cognitive, language, experience and environmental differences; avoid a single idealized user.
- [ ] **I · B1/B5:** Identify platform conventions, existing tokens/components, content needs and UI roles. Choose wireframe/mockup/prototype fidelity for the decision being tested.
- [ ] **II · B3/B7:** State the user problem, desired outcome, constraints, assumptions and success criteria. Separate user goals from requested features.
- [ ] **II · B3/B6:** Plan interviews, contextual observation or surveys; explain recruitment, consent, minimization, retention and access. Validate hypothetical personas with evidence.
- [ ] **II · B3/B7:** Map journeys and primary/alternate user flows; prototype information architecture and category labels; include empty, error and recovery paths.
- [ ] **III · B4/B6:** Assign requirements, design guidelines, tool ownership and expert/user review responsibilities (four pillars). Select iteration/release cadence and acceptance gates.
- [ ] **III · B4/B6:** Define task success, errors, time, assistance, retention/learnability and satisfaction measures; set targets based on context and baseline.
- [ ] **III · B4:** Identify relevant accessibility/privacy/licensing requirements with the responsible specialist; record jurisdiction and scope rather than claiming legal compliance.

## During building — composition and behavior

- [ ] **I · B1/B5:** Verify typographic hierarchy, spacing, grids, grouping, proximity, similarity, figure-ground and meaningful visuals against real content and localization.
- [ ] **I/II · B2/B7:** Favor recognition, clear signifiers, consistent mapping and sensible constraints; avoid relying on recall, color or icons alone.
- [ ] **II/IV · B3/B5:** Test navigation labels, breadth/depth, current location, breadcrumbs/search when appropriate, and primary task discoverability. No fixed maximum menu size.
- [ ] **IV · B3/B5:** Test form labels, descriptions, grouping, required/optional states, input purpose, validation, preserved entries and actionable errors.
- [ ] **IV · B4/B6:** Test native controls, keyboard operation and logical focus order. Dialogs need a name, suitable initial focus, containment where modal, dismissal and focus return.
- [ ] **IV · B4/B7:** For drag, gesture, pointer and virtual interactions, provide appropriate alternatives and recovery. Test input devices relevant to the audience.
- [ ] **II/IV · B4/B7:** Provide feedback, completion/closure, undo or proportionate confirmation, cancellation and user control. Check destructive and irreversible actions.
- [ ] **I/II · B1/B5:** Test contrast in rendered states, text resize, reflow, text spacing, focus visibility/obscuring, touch targets, captions and reduced motion. Check actual WCAG criteria and exceptions.
- [ ] **IV · B3/B6:** If collaborative/social features exist, test sharing visibility, permissions, conflicts, notifications, abuse/reporting controls and social participation barriers.
- [ ] **V · B4/B5:** Check loading, empty, offline, denied-permission, timeout, retry and duplicate-submission states. Avoid misleading progress.
- [ ] **V · B4:** Measure representative response times and variability under realistic device/network/data conditions; communicate delays and preserve work.
- [ ] **V · B4/B6:** For charts, identify data type/task, accurate axes/units, filters, details, accessible equivalents, uncertainty and data quality. Test large datasets and empty/no-match states.

## After building — validation and release

- [ ] Run source audit; triage each candidate and record exclusions, missing coverage and browser reproductions. An empty report is not a pass.
- [ ] **III/V · B4/B6:** Conduct expert review and cognitive walkthrough on realistic tasks; record causes, impact, evidence and disagreement.
- [ ] **II/III/V · B3/B6:** Test representative users, devices and access needs; observe success, errors, assistance and time. Record recruitment and limitations.
- [ ] **V · B4/B6:** Choose evaluation methods for the question: think-aloud, remote observation, survey, comparative evaluation, eye tracking or appropriately designed A/B study.
- [ ] **III · B4:** Verify acceptance criteria, regressions, accessible flows and data integrity after fixes; record unresolved risks and release decisions.
- [ ] **V · B4/B7:** Monitor useful outcomes, abandonment, latency, errors, support requests and accessibility feedback with privacy safeguards. Set an owner and review date.
- [ ] **V · B6/B7:** Review individual and societal effects, exclusion, persuasion, trust and privacy; document a case study with problem, evidence, design, evaluation and outcome.

## Per-task observation record

Task / user segment / device and access method / start state / success definition / observed outcome / time / errors / assistance / quote (de-identified) / interpretation / issue priority / proposed change / owner / retest result.

## Release decision record

Critical tasks tested / checks not run / blockers / accepted limitations and owner / rollback or recovery approach / monitoring plan / next research question. Never substitute a heuristic count for this decision.
