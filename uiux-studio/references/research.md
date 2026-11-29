# Research preparation and survey use

Choose the question before the method. Discovery interviews/observation identify goals and context; usability sessions reveal task barriers; post-task forms capture perception; accessibility questions identify interaction barriers without seeking medical diagnoses; satisfaction questions capture an overall judgment. Survey responses alone do not establish task success or explain its causes.

The CLI generates four original forms in HTML, Markdown and JSON, plus a research plan and session guide. Supply product, audience, research_question and 1–20 realistic tasks in the JSON config. Unknown keys and invalid values are rejected; no project files or participant data are used to infer an audience. HTML escapes config text to prevent it becoming active markup. Optional `--kinds` selects a subset. Multiple form types are separate study tools, not randomized experimental variants.

## Prepare and pilot

Define the decision, research question, intended participants, recruiting approach and inclusion needs. Cover relevant experience levels, devices, languages and access methods. Determine sample size from the method and inference required; do not assert that one fixed participant count proves usability or representativeness. Ask about concrete recent behavior, avoid leading/double-barreled items, include not-applicable/skip routes, and pilot for understanding and burden.

Adapt tasks into believable scenarios without giving away the correct control. Define successful end state, stopping time, help policy and capture fields before a session. Record success, errors, assistance and timing independently of the survey. In a think-aloud session, note that speaking can alter task timing.

## Consent and collection

The generated consent wording is a draft. Before collection specify researcher/contact, purpose, duration, recording choice, storage/access, retention/deletion and withdrawal process. Do not collect unnecessary personal information. Participation and individual items should remain optional; avoid coercive recruitment. Accessibility preferences are useful context, not an invitation to solicit health histories.

HTML files are **local form previews**: controls work, but there is no submit button, backend, analytics, export or response storage. No responses leave the page. To collect answers, transfer reviewed items to an approved research platform or have the researcher record consented observations securely. Do not describe these previews as a hosted survey service.

## Analyze responsibly

Report recruitment, n and missing/not-applicable counts. Summarize ordinal response distributions; avoid presenting small differences as precise effects. Code free-text themes with anonymized examples and distinguish quotes from researcher interpretations. Triangulate self-report with observed outcomes. Label sampling bias, ambiguous wording and access gaps; do not fabricate participants or findings.

The post-task seven-point ease item and satisfaction questions are **not SUS, UEQ, an officially administered SEQ instrument or validated scales**. No standardized score or benchmark is provided. If a validated instrument is required, obtain the official wording, administration/scoring guidance and applicable permissions, and keep its scoring separate.

For A/B studies, specify hypothesis, outcome, random assignment, sample/power method, stopping rule and guardrails before launch. For interviews or qualitative usability work, seek explanations and failure mechanisms rather than population prevalence. Eye-tracking heatmaps can indicate attention but cannot alone explain understanding. Use the unit V map for the broader method comparison.
