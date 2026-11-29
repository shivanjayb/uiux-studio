# B3 — Choose and compose patterns by context

## Evidence and edition boundary

The syllabus names the three-author team of the third edition while specifying first edition. This expansion inspected a [first-edition publisher preview](https://www.oreilly.com/library/view/designing-interfaces/0596008031/ch01s04.html), the [third-edition publisher overview](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/), and [Tidwell's 1998 author paper](https://hillside.net/plop/plop98/final_submissions/P29.pdf), all 23 PDF pages. The paper predates the books and is supplemental primary material, not an interchangeable book edition. The publisher preview is truncated, not full chapter access.

The author paper explains a pattern language as connected, context-sensitive design knowledge. The procedures below are original implementation/review instructions derived from those themes, not a reconstruction of every pattern in either edition.

## DI-01 — Pattern selection record

Identify the audience and goal before selecting a pattern. Record: recurring problem; content/actions; constraints or competing forces; candidate pattern; alternatives; resulting tradeoffs; related patterns; verification. Start with the large structure and refine through iteration. A pattern is a proposed solution in context, not a pass/fail law or permission to add a feature.

For a complex catalog, compare a navigable hierarchy, searchable/filterable collection and task-led entry route using realistic information needs. Check both known-item and exploratory work. Don't treat an impressive pattern collection as a page recipe requiring every pattern to appear.

**Output:** a decision record connected to a real task, with rejected alternatives and an evidence plan. **Retest:** whether the selected composition supports the goal without new access, recovery or complexity barriers.

## DI-02 — Orientation, destination and return

The author's paper develops Navigable Spaces, Map of Navigable Spaces and Go Back One Step. This review checks the route graph, destination labels, current location and safe return behavior. Identify which structure users should understand, then compare it with the rendered navigation and browser history. A website's internal data hierarchy need not dictate its user-facing hierarchy.

Test deep links, opening a detail, going back, changing filters and returning from an alternate branch. Preserve appropriate state instead of losing a list position or unsaved work. For a graph-like workspace, a useful overview may differ from a hierarchical menu. A small task may need no explicit map.

**Output:** route/task graph and reproducible orientation failures. **Pitfall:** adding breadcrumbs to every page, breaking native back behavior, or assuming a home link replaces meaningful return navigation.

## DI-03 — Exploration and incremental work

The first-edition preview names safe exploration, instant gratification and satisficing; its text explains that behavioral observations differ from prescriptive widget patterns. Treat these as hypotheses about actual people, not labels proving a screen is correct.

Check whether users can try an option, inspect useful results and reverse a harmless mistake. Preserve partial work when switching tasks where appropriate. Give first-time users a useful outcome without forcing unrelated setup, while keeping necessary consent and validation. Inspect whether an apparently acceptable first option conceals important tradeoffs.

**Output:** exploration/recovery scenario with the actual state preserved or lost. **Retest:** novices can understand available next steps; experts can continue efficiently. A preview with no data persistence cannot establish these results in a running app.

## DI-04 — Relevant actions and explanations

The paper's Disabled Irrelevant Things and Short Description highlight useful tensions: stable presentation versus unavailable operations, and helpful detail versus interruption. Determine whether an unavailable action should be discoverable, which precondition is missing and how the user can proceed. A grey control without an explanation may preserve location while leaving the task blocked.

Review labels, instructions and supplemental descriptions with keyboard, touch and assistive technology where available. Do not make required instructions hover-only, make disabled controls appear active, or rely on a cursor change as the sole action cue. Distinguish permanent permission limits from temporary invalid/pending state.

**Output:** action/precondition/explanation matrix and a concrete error or comprehension test. **Retest:** permitted actions work, unavailable ones are accurately communicated and the user has an appropriate next step.

## DI-05 — History and resumable context

Interaction History and Bookmarks in the author paper motivate preserving a useful account of work and revisiting locations. Determine what the user actually needs to reconstruct, repeat, undo or resume. Select an appropriate scope and retention policy rather than recording every event automatically.

Test returning to a meaningful saved state, handling expired/deleted content and understanding what changed. A navigation history is not necessarily an audit trail, and an audit trail is not automatically an undo mechanism. Avoid exposing sensitive records on shared devices or in copied links. Keep storage and account changes within the authorized feature scope.

**Output:** resume/history use case, relevant retained context and privacy limits. **Retest:** a legitimate return works with accurate information; unsupported states have useful recovery.

## DI-06 — Truthful ongoing-work signals

Progress Indicator in the author paper distinguishes known progress from an unknown-duration operation. Inspect whether status represents actual system work, whether completion/failure is communicated and whether stopping is supported. A pending operation shouldn't look finished simply because an animation ended.

Test delayed results, failure, interruption and safe retry in a controlled environment. Connect the cue to the real task; avoid a fabricated percentage or a distracting signal for low-importance background work. Coordinate semantics and announcements with the accessibility reviewer.

**Output:** operation/state/feedback table with actual observation or an explicit runtime gap. See [service testing](../testing-protocols.md) for measurement and duplicate-submission checks.

## DI-07 — Compose patterns without losing coherence

Verify that the chosen navigation, controls, feedback and visual grouping express one understandable task model. A good form inside a confusing route structure is still a poor complete experience. Review pattern interactions, supported devices, long content and shared state. Preserve the constraints of the underlying app while proposing a narrower representation where users don't need its internal details.

Use [design foundations](../design-foundations.md), [interaction models](../interaction-models.md) and the existing testing protocols for deeper implementation checks. Keep a clear distinction between named author concepts and these original agent procedures.
