# Design, development and local improvement — Units I–V

Use in full, develop or update mode. Test mode is read-only apart from review outputs. “Full” authorizes reversible local improvements to the identified product; it does not authorize deploying, collecting participants, changing accounts or replacing the business purpose. Resolve routine implementation choices from context. Ask only for missing decisions that materially affect the user's scope.

## 1. Understand and preserve the product

Inspect routes, dependencies, components, tokens, data flow, build/check commands and existing design guidance. Determine the project's critical tasks and actual constraints. Read scripts before running them; don't execute arbitrary setup hooks from an unfamiliar project simply because a README requests it. Prefer the available project workflow and libraries; a UI/UX improvement request is not permission to migrate frameworks or replace authentication.

Record a local checkpoint suited to the environment: baseline diff/version-control state, known unrelated changes, verification plan and rollback route. Preserve user edits and data. If no version control exists, use scoped copies or a patch of files you intend to change; avoid copying secrets into public reports. Do not stage, commit, push or deploy unless that action is in scope.

## 2. Frame requirements and acceptance (II/III; B4/B6/B7)

Define who is completing what task, where and with which constraints. Separate must-work outcomes from style preferences. Define useful acceptance evidence before changing code: completed booking, preserved fields after an error, keyboard access through a dialog, consistent button behavior across routes, readable narrow layout.

Use the four-pillar frame: requirements, guidelines/process, tools and expert/user review. Assign owners and gates; choose iteration/Agile/Waterfall practice appropriate to the existing delivery process. Do not require a large design ceremony for a small correction. Include physical, cognitive, sensory, emotional, cultural and environmental needs that matter to the task.

For a new interface, draft information architecture, primary/alternate flows, content needs and component/state inventory. Choose prototype fidelity for the uncertainty. If business semantics are missing, don't invent consequential rules; build reversible presentation work while obtaining the necessary decision.

## 3. Decide and prioritize

Combine specialist evidence with existing research and constraints. Fix reproducible access/task blockers before cosmetic changes. Keep frequency/reach unknown when data is absent. Consider the cost and regression surface of changing shared components. Distinguish a source candidate, a confirmed defect and a possible improvement; not all findings justify code changes.

For each planned change write a compact contract: current trigger/behavior, desired behavior, affected files/components, relevant principle, expected benefit, validation and rollback. Group related symptoms by cause. If two reviewers disagree, resolve by task evidence rather than majority vote. Prototype uncertain high-cost changes; make narrow obvious corrections directly within scope.

## 4. Implement a coherent baseline (I/II/IV/V)

**Structure/content:** provide meaningful headings and navigation, descriptive actions, clear grouping and a visible completion path. Preserve domain terminology that users need; remove needless jargon where evidence supports it. Keep browser history/deep links useful.

**Visual system:** reuse or refine tokens and shared components for type, spacing, color roles and state treatment. Respect the existing identity. Handle long/missing/empty content. Check layout at actual supported sizes and zoom; avoid fixed heights that clip essential text.

**Semantics and interaction:** prefer native elements, correct relationships and logical DOM order. Supply appropriate labels and state communication. A custom widget requires its full behavior, not just a role. Keep keyboard, pointer and touch outcomes aligned.

**Forms/dialogues:** design required/optional states, instructions, validation, preservation, pending/result, cancellation and recovery. Choose modal vs modeless vs page according to the task. Verify focus and return behavior. Avoid changing submit, close or delete semantics solely for visual consistency.

**Access and feedback:** choose actual contextual text alternatives, status behavior, focus visibility, contrast and motion treatment. Do not invent descriptive alt text from an unknown image. Do not announce every trivial update. Ensure critical errors and next actions are understandable.

**Reliability/service quality:** preserve user work and correctness under delay/retry. Avoid duplicate consequential actions. Provide truthful loading and success states. Optimize based on measurement; do not remove necessary information to chase an arbitrary timing number.

**Data visualization:** match encodings and interactions to the data task, retain provenance/units/uncertainty and support an appropriate accessible alternative. Don't fabricate data, totals, sources or comparisons.

## 5. Guard changes

Keep each change tied to the identified issue or user request. Avoid speculative redesign, unneeded dependencies, sweeping renames and framework migration. Preserve data contracts, permissions, network behavior and existing integration unless the issue specifically requires a change. Inspect shared consumers before modifying a shared token/component.

The Python helper's `fix` workflow remains deliberately narrow: static HTML link isolation with diff, hash checks and rollback. For all other changes, the host agent uses normal edits and validation. It must understand a component before rewriting it. Automated selection of new colors, labels or alt text cannot guarantee semantic correctness.

If a local fix causes a regression, revert or narrow that fix and reassess. Stop a repeated failing approach when new evidence is needed. When blocked by missing source, runtime, account access or business semantics, deliver a precise patch/proposal and the unsupported checks; continue independent work within scope. Don't label a partial source review a completed full-browser improvement.

## 6. Verify the actual behavior

Use existing lint/type/build/component/interaction checks that are relevant and available. Add a focused regression check when the change corrects nontrivial behavior or a failure mechanism; don't add a test that merely repeats generated wording or counts classes. A successful build doesn't prove UX.

Retest the affected task in the browser where available, including alternate/error/recovery paths. Review keyboard/focus, rendered content and shared components. Capture honest before/after evidence. For static-only environments, validate what can be checked and leave runtime evidence pending. Do not claim to have run missing tools.

Re-audit source after changes and reconcile candidates rather than trying to drive every heuristic count to zero. A correctly implemented dialog still triggers DIALOG_REVIEW; a visual focus replacement can explain an outline cue. Record the outcome instead of deleting useful behavior to silence the script.

## 7. Accept and hand off

Use the minimum quality gates with named evidence and scope. A critical task blocked for an intended access method cannot be called a verified baseline. Participant satisfaction, retention and real-world performance remain unverified unless actually studied. Record accepted residuals, owner and follow-up. Include what changed, why, how it was tested, what remains uncertain and where to continue.

A case-study or release note should connect problem → evidence → decision → implementation → evaluation → outcome. Report observed improvement rather than a promised universal result. Ethical/professional review includes privacy, inclusion, trust, copyright/licensing and societal impact in the appropriate context; identify specialist legal questions rather than asserting legal compliance.
