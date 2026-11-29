# Human and visual design decisions — Units I, II, IV, V

Use alongside the curriculum map, not as a demand to redesign every page. The procedures and examples below are this package's original applied guidance. Book IDs refer to the reading register; they identify related reading, not a claim that each sentence appears in that book.

## 1. Human channels and individual differences (I; B4/B6)

Start from the goal and environment. A person may be unable to see a status color, hear an alert, use a precise pointer, remember a code, understand jargon or sustain attention. Temporary and situational limitations matter too: glare, occupied hands, a noisy room, a slow device, low connectivity or stress. Record supported interaction methods and validate equivalent outcomes; don't equate identical presentation with equal access.

For every critical cue, identify what carries it (text, shape, sound, position, motion, haptic signal). Add a suitable alternative when the cue excludes a supported access method. For every critical action, identify required precision, speed, simultaneous keys or gesture; choose less demanding alternatives. A drag-to-reorder interaction may also need move-up/down controls. A warning sound needs visible information. A dense chart needs a meaningful text/table route. Evaluate actual users' needs without assigning fixed abilities by age or diagnosis.

Input channels: vision, hearing and touch. Output actions: speech, typing, movement and gestures. Distinguish physical affordances from software signifiers; drawing a raised button only helps if users recognize it, it is actually actionable and its state is perceivable.

## 2. Memory, learning and thinking (I/II/III; B2/B6)

Sensory memory is fleeting. Working memory is limited and affected by competing tasks; long-term memory enables learned concepts and habits. Episodic/semantic distinctions, semantic networks, frames, scripts and production rules are explanatory models, not browser assertions. Translate them into meaningful categories, predictable sequences, visible instructions and recognizable state.

Inspect journeys for information users must carry across screens. Keep a selected appointment visible during confirmation; show the payment amount before authorization; provide a summary rather than requiring memorized field values. Preserve entered data after validation failure. Chunk by meaning (contact details, scheduling, payment), not arbitrary equal-sized blocks. Show a visible path for recognition rather than requiring undocumented command recall.

Check learnability by asking whether a novice can identify the next useful action. Check transfer by comparing similar tasks and existing platform patterns. Check memorability after a relevant delay if recurring use depends on it. A single immediate test cannot demonstrate retention. When measuring time, separate first-use learning from repeated execution.

Thinking involves goal formation, interpretation, decision and recovery. A label such as “Continue” may be appropriate if the next step is obvious, but “Review booking” may better express a consequence. Do not replace all labels mechanically. Ask what the person expects and what the system actually does. The Stroop effect is a reminder to avoid conflicting signals, not a requirement to run a cognition experiment for every website.

Emotion changes willingness to explore and tolerance for error. In a high-stress recovery flow, use concrete instructions, stable navigation and preserved work. Trust comes from accurate claims and recoverable behavior; decorative badges do not establish it.

## 3. Goals, roles, UX and UI (I/II; B1/B3/B7)

Write a goal in the user's terms: “find and change my appointment,” not “interact with the dashboard.” UI supplies the controls and visual structure; UX includes finding the service, task completion, support, trust and later consequences. A beautiful page that obscures cancellation fails its task.

Assign ownership of research, information architecture, interaction, visual design, UX writing, accessibility and implementation as needed. One person may fill several roles, but evidence should remain distinguishable. Personas represent patterns supported by research; provisional personas are assumptions. Journey maps connect steps, needs, pain points and touchpoints; user flows describe branching actions and system states; information architecture defines relationships between content/destinations.

Ask whether a feature supports a goal, a business constraint or neither. Do not silently remove necessary legal, operational or specialist content in pursuit of minimalism. Simplification can mean clearer grouping and progressive disclosure rather than deleting capability.

## 4. Visual hierarchy, Gestalt and composition (I/II/V; B1/B5)

Inventory the page's main decision, primary content, secondary actions and supporting information. Use size, weight, spacing, position and contrast to express priority. Give related elements a tighter relationship than unrelated elements. Use alignment to communicate structure; do not align everything to a decorative grid at the expense of meaning.

- Proximity: a field's label, help and error should appear and remain associated. Test long errors and zoom.
- Similarity: controls with similar appearance should behave comparably. Reserve different treatment for meaningful differences.
- Common region and connectedness: cards, borders or connectors can express grouping, but semantic headings/groups are still needed.
- Continuity and closure: visual sequences can help scanning; don't make users infer critical missing content or states.
- Figure–ground: content should remain distinguishable against its surface, including overlays and complex imagery.

Whitespace separates groups and supports reading. Density depends on task: an expert data table and a novice onboarding screen may need different density. Avoid a universal “more whitespace” repair. A Z-pattern can describe some simple screens; actual reading order depends on language, task, content and device. Check DOM reading order as well as visual order.

**Review procedure:** capture representative screens at actual supported sizes; identify the strongest visual element and compare it with the task priority; inspect hierarchy at long-content, empty, error and disabled states; check whether headings and meaningful groups survive zoom/reflow. Propose changes to shared tokens/components first when that is their true cause.

## 5. Typography and readable content (I/II/V; B1/B5)

Choose typography for the language, content and intended reading conditions. Anatomy terms—baseline, x-height, ascender, descender, stem, bowl, counter, terminal and spine—help explain differences in perceived size and legibility. Nominal font size alone does not determine readability.

Build a restrained type hierarchy with consistent semantic roles. Confirm font fallback, missing glyphs, emphasis, actual line height, long links and mixed scripts. Inspect lengthy paragraphs, tables, form instructions, dense metadata and errors. Avoid clipping text to fit an aesthetic card when it removes necessary information. Allow layout expansion; use wrapping deliberately. Do not set a universal maximum line length or body font size as an accessibility pass/fail without a relevant criterion and context.

Use descriptive headings and action labels. Prefer language the audience understands, define necessary specialist terms and remove blame from errors. Preserve meaning when localizing: expanded text, right-to-left layout, names, addresses, dates and numbers can invalidate a short English-only prototype. Treat translation availability as an explicit scope decision; do not invent unsupported localized strings.

## 6. Color, imagery and iconography (I/II/V; B1/B5)

Define colors by function: surface, text, border, interactive, focus, selected, disabled, error, warning and success. Consider hue, saturation, brightness and contrast. Measure rendered combinations in actual states. Do not infer contrast from token names such as “accessible-blue,” or from a screenshot if the exact colors/background are unknown.

Use text or shape as well as color for meaning. Icons need context, names for assistive technology and enough clarity for sighted users. Tooltip-only explanations may not work for touch and can be hard to discover. A familiar icon can still need a visible label in an unfamiliar or high-impact flow.

Choose images for their role: information, task evidence, decoration or identity. Describe the relevant information in alternatives rather than the filename. A decorative image may have an empty alternative. Never auto-fill every missing alt with the same generic phrase. Check whether crops hide information or text embedded in graphics becomes unreadable.

Shadows/gradients can separate layers or draw attention, but they must not obscure boundaries, focus indicators or text. Motion should have a purpose and respect preferences; animated decoration is not evidence of modern quality.

## 7. Consistency and design systems (I–IV; B1/B3/B4/B5)

Consistency has multiple dimensions: visual tokens; component states; terminology; interaction and keyboard behavior; information placement; content structure; feedback and recovery. Compare like with like. An intentional exception (dangerous delete, password hiding) needs a comprehensible rationale.

Create a component inventory from the existing app. For buttons, fields, dialogs, tables, alerts and navigation, list variants and all real states. Identify whether inconsistencies originate in duplicated styles, competing libraries, local overrides, legacy views or an unclear product convention. Fix the source of repetition without a broad rewrite unless necessary.

A token inventory can include color roles, type roles, spacing scale, borders, radius, elevation, content width, breakpoints and motion preferences. Use the project's established scale or derive a limited coherent set from existing evidence; don't impose a fashionable palette or arbitrary framework. Test changes in both light/dark themes where supported and across shared consumers.

**Evidence:** component comparison, file references, reproduced screenshots, affected routes and retest results. A source regex that sees different values does not establish an inconsistency: values may serve different roles.

## 8. Responsive screens and window/browser behavior (I/II/IV/V)

Adapt to content and task rather than stretching a desktop screenshot. Test navigation collapse, readable text, form grouping, action placement, tables/charts and overlays at narrow/wide widths. Keep access to important actions; do not hide core capabilities on mobile without a suitable alternative. Respect browser back/forward, deep links, reload and history. Distinguish app navigation from in-place actions.

Window concepts include title, content, scroll, resize and controls. A web app should not imitate desktop controls it cannot reliably provide. Multiple scrolling regions require deliberate navigation and focus behavior. Sticky headers/footers can obscure focus and content, especially under zoom or a software keyboard.

Wireframe for structure, mockup for visual decisions, prototype for behavior. Use enough fidelity to test the question; a nonfunctional mockup cannot prove error recovery. The historical tool examples in Unit I are background, not required dependencies. Framework/tool choice should follow project constraints; Flutter is an implementation framework.

## 9. Applied decision record

For a proposed design change, record: affected task and people; observed barrier; relevant principle/unit/book lens; alternatives; chosen behavior; component/token impact; expected benefit; how to verify; remaining uncertainty. If evidence is weak and the change expensive, prototype and test first. If a well-established local defect is evident (for example an unlabeled native field in the rendered form), implement a narrow correction and verify it.
