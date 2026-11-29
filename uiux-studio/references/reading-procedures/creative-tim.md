# B1 — From visual elements to a coherent product

## Evidence and edition boundary

The [official release article](https://www.creative-tim.com/blog/creative-tim/book-fundamentals-creating-ui-ux/) describes the six-part structure of *Fundamentals of Creating a Great UI/UX*: design history, UI/UX introduction, element anatomy, section composition, page applications and website examples. This is substantive publisher outline material, not the complete first edition. The historical free-preview route is not treated as an accessed book. Do not invent exact chapter rules or universal dimensions from the outline.

The following review procedures are **UIUX Studio's original operationalization** of the outline's element → section → page progression. They are not claimed to be verbatim book procedures. Related syllabus units: I, II, IV and V.

## CT-01 — Audit element purpose and states

**Use:** visual/interaction review or development of a shared component.

1. Inventory the real elements used for a critical task: headings/text, buttons, fields, selectors, icons, images, surfaces and separators. Record which are interactive, informative or decorative.
2. For each control identify its action, visible label, accessible name, state and consequence. Differentiate a link destination from an in-place operation. Do not infer behavior from appearance.
3. Compare the states the product actually needs: default, focus, hover where relevant, selected, invalid, disabled, pending, complete. Add a missing state only if its task semantics are understood.
4. Check whether type, color, shape, depth and imagery express the intended priority or relationship. A shadow should help distinguish a layer, not replace the only meaningful boundary.
5. Verify rendered behavior with realistic content. Source token differences are clues; they do not establish visual inconsistency.

**Output:** element/state inventory with purpose, evidence and defects. **Retest:** activate by supported input methods and compare rendered states. **Failure to avoid:** generating attractive controls with no defined behavior or state.

## CT-02 — Compose sections around information needs

**Use:** navigation bars, headers, features, cards, tables, teams, footers or similar sections already relevant to the product.

Start with what the user needs to understand or decide in that section. Identify the minimum necessary content and action hierarchy, then arrange elements using grouping, alignment and spacing. Compare repeated cards or rows against the same semantic roles, including missing/long values. Make the whole relationship understandable in reading/DOM order, rather than relying on visual proximity alone.

For a product card, inspect whether identity, useful distinguishing information, price/availability when relevant and the action can be understood together. Don't add a price to a noncommercial card just to satisfy a template. For a table, make comparisons and row actions clear; a decorative card conversion can destroy useful comparison.

**Output:** section-level rationale and affected components. **Retest:** long content, empty/error states, narrow/wide layout and focus traversal. Fix shared causes in the actual component when appropriate, preserving intentional variants.

## CT-03 — Fit the page to its task

The release outline identifies page families; use them as a choice set, not a required section list. For each page, write the goal, key information, required action, alternate path and completion evidence.

| Existing page family | Original review questions |
|---|---|
| About/profile | Can the intended person understand identity, relevance and available actions without fabricated claims or social proof? |
| Commerce/rental | Are selection, relevant costs/availability/conditions and the route to a correct booking/purchase clear? |
| Article/blog | Are title, reading hierarchy, useful context and related navigation understandable with real content? |
| Sign-in/sign-up | Is the correct access path clear, with credential recovery, errors and preserved safe input? |
| Policies | Can users locate and understand the necessary information without a decorative layout hiding it? |
| Admin/dashboard | Do status, priorities and next actions support the operational task, including no-data, stale-data and permission states? |

**Output:** page-task comparison with evidence. **Retest:** a real end-to-end task, not just the initial screenshot. Do not add testimonials, hero sections, charts or onboarding merely because another page archetype uses them.

## CT-04 — Evaluate visual examples without copying blindly

When comparing an example with the product, name the useful mechanism (clear hierarchy, stable grouping, readable controls), then test whether the same mechanism fits this audience/content. Preserve the local brand and existing successful conventions. Historical trends explain change; they don't establish that glassmorphism, gradients or a modern-looking dashboard improve usability. Aesthetic preference should remain distinguishable from task and access evidence.

Record the comparison, alternative, expected benefit and verification. Use the existing [visual protocol](../testing-protocols.md) and [design foundations](../design-foundations.md) for detailed measurements and state checks. Source CT-S1 in the research register supports the book structure; these four procedures are original agent instructions.
