# Inclusive accessibility review — Units I–V

Accessibility is part of the task model and component behavior. The target is equivalent useful outcomes across the supported range of people and interaction methods. This playbook is original operational guidance, not the complete WCAG specification or a legal opinion. The [WCAG 2.2 standard](https://www.w3.org/TR/WCAG22/) is the source of criteria; consult the exact applicable criterion and exceptions for a conformance decision. A/AA is a useful default review target where the project has no stated target; record that assumption rather than asserting a legal obligation.

## 1. Scope and access matrix

List critical routes, tasks, states, reusable components, documents/media and external dependencies. Record browsers/devices, keyboard/pointer/touch, screen-reader access, magnification, voice input and reduced-motion preferences actually tested. Include authentication, validation, loading, success, failure and return navigation. A home-page scan does not cover a checkout process.

Use three different evidence layers:

1. Source inspection finds candidates such as absent labels, click-only containers or removed outlines. Read the rule limits before reporting.
2. Browser inspection verifies rendered semantics, names, states, focus, layout and interactions. An automated accessibility engine, if already available and suitable, can add evidence; inspect its configuration and results. A zero count is not a conformance statement.
3. Assistive-technology and participant checks evaluate actual operation. A browser accessibility tree inspection is useful but is not a completed screen-reader session. A simulation of color vision or disability is not a replacement for affected users.

Record missing layers as not tested. Don't install or invoke unknown external services simply to claim a test happened. Use the host's authorized tools and existing project setup.

## 2. Keyboard and focus protocol

Start with a fresh state, using no pointer. Identify a path to main content and navigate all critical actions. Check visible focus, meaningful sequence, and that opening/closing temporary UI yields a useful focus destination. Avoid positive tabindex as a repair for visual/DOM mismatch. Native elements generally reduce custom keyboard work, but still test their integration.

For composite controls distinguish moving within a widget from moving to another widget. Verify arrow keys and selection only where the chosen pattern calls for them; don't impose menu keyboard behavior on ordinary site navigation. Check that hidden/inert content cannot trap or steal focus. Expand/collapse, validation, async updates and route changes must not leave the user at an unusable point.

Test both forward and backward movement, Escape when appropriate, Enter/Space semantics and browser shortcuts. A keyboard trap is a critical finding when it prevents the task. Some modes intentionally contain focus temporarily; provide a working exit and document the pattern. Test long overlays and software-keyboard conditions that may hide the active control.

## 3. Semantics, names and relationships

Inspect the rendered page's title, language, headings, landmarks and reading order. Check that visual grouping has meaningful relationships in markup. A field needs an understandable label, relevant instructions and an associated error when invalid. An accessible name can exist while the visible label is confusing; test both.

For each interactive element, record its role, name, current value/state and action. Avoid naming with implementation details or repeating every nearby sentence. Icon buttons need task-meaningful names. Repeated generic links may need context. If a control shows text, compare that wording with the accessible name so voice and assistive-technology users can identify it.

Check that referenced IDs exist and identify the intended elements, including repeated components and conditional rendering. Don't replace a native button with a div plus ARIA solely for styling. ARIA does not supply missing event behavior or focus management. For a custom widget, use the relevant [APG pattern](https://www.w3.org/WAI/ARIA/apg/patterns/) and test its actual behavior; APG is implementation guidance, not itself a WCAG conformance checklist.

Images: establish informative, functional, decorative or complex-data purpose. Alternatives should express the useful information or action in context. Captions, transcripts and descriptions need a media-specific decision. Never manufacture a suitable alternative solely from a filename.

## 4. Reading, magnification and responsive access

Check readable content at text enlargement and narrow/reflowed layouts, including controls, charts and error messages. Verify no loss of task-critical information or actions. Inspect sticky layers, fixed heights, clipped labels, horizontal scrolling, dialog bounds and software-keyboard overlap. Distinguish data layouts that need two-dimensional relationships from ordinary paragraphs/forms.

Test user text-spacing preferences without loss of content. Validate visual and DOM order when layout changes. Check long translations, right-to-left content where supported, and dense tables. Magnification can make distant feedback or labels effectively invisible; place useful feedback near the task while ensuring it is programmatically available.

## 5. Rendered color, focus and target measurements

For exact thresholds and exceptions use the applicable standard. Useful WCAG 2.2 AA checkpoints include text contrast typically **4.5:1**, or **3:1** for qualifying large text; relevant non-text visual information typically **3:1**; text resizing to **200%**; reflow around **320 CSS px** width for horizontally written content with exceptions; and target size **24×24 CSS px** or qualifying spacing/other exceptions. These few values are checkpoints, not the complete conditions or a universal design specification. AA focus-not-obscured (minimum) does not mean the stronger AAA focus requirements are automatically satisfied.

Measure the actual rendered combination: text/background, opacity, images, gradients, hover, focus, selected, disabled and error states. Identify which exceptions apply rather than treating all pixels identically. A color picker on a compressed screenshot may produce uncertain measurements. Record exact sampling or browser-computed values and state the limitation.

Targets should work with supported touch/pointer methods. Check adjacent actions, accidental activation, cancellation, dragging alternatives and controls obscured by overlays. A small visual icon can have a larger usable target, so measure the interactive box. Bigger is not automatically better if targets overlap or cover content.

## 6. Forms, errors and authentication

Complete a form with valid, invalid, missing and reasonably varied data. Check what is required before entry, how errors are identified, whether corrections are explained and whether input survives. Don't announce every keystroke or steal focus unnecessarily. A summary can help with multiple errors when linked to the relevant fields.

For sensitive/consequential submissions, confirm the user can review and correct information where appropriate. Test repeated submission and slow responses. Check authentication with the intended assistive/input methods; do not prohibit paste or password managers without a justified requirement and suitable alternative. Human-memory puzzles can create access barriers. Verify actual requirements rather than labeling every security measure inaccessible.

## 7. Dynamic feedback, motion and time

Identify status updates that should be discoverable without unexpected focus moves. Test loading/success/error feedback in an actual assistive-technology session when possible. ARIA attributes alone are not evidence that an announcement is useful or occurs at the right time. Avoid noisy repeated announcements.

Evaluate animation, autoplay, flashing, parallax, carousels and auto-updating content. Respect reduced-motion preferences and provide relevant pause/stop controls. Check audio independently of visible motion. Do not expose people to known dangerous flashing merely to test it manually; use appropriate inspection methods.

Test timing limits, warnings and extension/recovery behavior where relevant. The expert review should consider slower reading, varied motor control and interrupted interaction, without pretending to simulate a particular disability accurately.

## 8. Criterion traceability and honest outcomes

For every potential accessibility defect record: route/component/state; task; reproduced steps; browser and access method; expected/actual behavior; candidate criterion and level; exceptions considered; evidence; impact; fix; retest result. Use “candidate criterion” until the conditions are verified.

Maintain statuses: not tested, source candidate, reproduced issue, verified correction, not applicable with reason. Distinguish the accessibility test result from the broader release decision. A baseline claim needs the critical tasks and relevant states checked; identify incomplete screen-reader or device coverage. Avoid promising accessibility for all people, all assistive technology, or all future content.
