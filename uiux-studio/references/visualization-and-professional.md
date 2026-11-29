# Visualization taxonomy, impact and professional practice — Unit V

Use when the product displays data or when planning the professional lifecycle. These are original applied explanations of the syllabus topics, not exact textbook wording. Data visualizations are not required in an app that has no data-question need.

## Seven data types

| Type | Meaning | Design consequence and check |
|---|---|---|
| One-dimensional | Items organized principally along one dimension, such as an ordered textual list | Make order, search, selection and relevant item detail understandable; test finding a known and an unknown item. |
| Two-dimensional | Data with two spatial dimensions, such as a map or a 2D field | Preserve useful spatial relationships, orientation and scale; test zoom/pan plus a suitable accessible non-map route to needed information. |
| Three-dimensional | Data with three spatial dimensions, such as a physical model or volume | Address occlusion, viewpoint, depth and interaction demands; use 3D only when it supports the task and supply alternatives where relevant. |
| Temporal | Data indexed by time or intervals | Make units, timezone, granularity, gaps and comparison intervals explicit; avoid implying continuity through missing periods. |
| Multidimensional | Records with several attributes | Choose encodings/filtering for the questions, manage density and show selected/filter context; do not map every attribute to a competing visual channel. |
| Tree | Hierarchical parent/child relationships | Express levels and location; support expansion, path context and meaningful labels without requiring every branch open. |
| Network | Nodes and relationships without a necessary single-parent hierarchy | Identify relationship meaning and direction where relevant; manage clutter and provide ways to inspect important nodes/edges without assuming a visual hairball is usable. |

An application may combine types. A temporal network is not forced into only one category. Establish the user's question and data quality before selecting an encoding.

## Seven information tasks

- **Overview:** communicate the broad distribution/structure so users can orient before examining individual details. Check whether the summary hides missing data or overstates certainty.
- **Zoom:** change the scale or level of inspection while preserving a useful sense of location. Check reset and keyboard/alternate controls where relevant.
- **Filter:** constrain the visible subset by meaningful criteria. Show active filters, resulting count or scope and a clear reset path. Distinguish no matching results from no data.
- **Details on demand:** expose item-level information when needed without forcing it all into the initial view. Avoid hover-only essential detail; test focus/touch routes.
- **Relate:** compare or understand relationships between items/attributes. Confirm comparable units/denominators and make selection relationships perceivable.
- **History:** retain or explain prior exploration/actions so users can return or understand how they reached the current state. Check back/reset/undo or documented state where appropriate.
- **Extract:** obtain a relevant subset or representation for further work. Include necessary units, filters, timestamps and context so exports do not mislead.

Choose tasks according to the user's goal. A static summary chart need not implement every exploration feature. Record a reason when a task is not relevant.

## Challenges and validation

Inspect incorrect axes/baselines, unsuitable aggregation, misleading ordering, tiny differences exaggerated by scale, missing denominators, stale content, uncertainty, clutter and inappropriate chart type. Validate numerical claims against actual data when available. A picture cannot establish that the underlying query is correct.

Test empty/extreme/large datasets and long labels. Check responsiveness and runtime cost without hiding categories or distorting the data. Include accessible text/table equivalents when they support the same information need; verify they contain actual useful values, not a generic “chart” label. Preserve filter/selection context across representations.

Ask a real information question (“Which interval has the largest increase, and how certain is that?”), then observe whether the view supports an accurate answer. Distinguish a correct answer from a guessed one or a visually attractive display. Review outcomes using the visualization specialist protocol.

## Individual and societal impact

Individual outcomes include task correctness, productivity, learning, confidence, satisfaction, control and privacy. Ask who bears extra work or risk. A confusing date or misleading chart can matter more in a consequential context than a decorative inconsistency.

Societal effects include inclusion/exclusion, accessibility of public services, access to education/health information, communication and distribution of harms/benefits. Evaluate relevant power and consent differences. Do not infer broad social benefit from adoption, conversion or a small convenience sample. Document who was not represented and unresolved risks.

## Trends, case studies and practice

The official syllabus names industry trends and case studies without enumerating particular technologies. AI, personalization, voice, design systems and immersive interaction are package examples, not a verified current-market list or mandatory features. Evaluate a trend by the user's problem, foreseeable failure and evidence of benefit. Keep current product advice separate and verify it when actually making a tool recommendation.

A useful case study states the original problem, constraints, research/evidence, alternative decisions, implemented solution, evaluation method, observed outcome and remaining uncertainty. Don't invent completion-rate improvements or attribute a business change to design without adequate evidence.

Professional practice includes ethical research, collaboration, versioned decisions, accessible implementation, writing, handoff and ongoing evaluation. Design, research, engineering and product responsibilities should be clear even in a small team. Maintain the evidence behind a decision so future updates don't repeat a solved problem.

Career roles can overlap: UI/visual designers own composition and component states; UX/interaction designers own goals, flows and behavior; researchers frame studies and synthesize evidence; information architects organize content; writers shape understandable language; accessibility specialists assess inclusive operation; usability specialists plan evaluation; product designers connect decisions across the lifecycle; front-end developers implement and verify behavior. The syllabus names career opportunities, not a guarantee of current openings, salary or one required job title.
