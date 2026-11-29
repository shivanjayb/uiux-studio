# Research and evidence — Units II, III, V

This playbook turns a design question into a defensible study plan. It supplements the CLI's [survey-specific guidance](research.md), which explains the original draft instruments, optional items and preview-only HTML behavior. Do not claim that a researcher agent has gathered participant evidence merely because it generated realistic personas or responses.

## 1. Frame the decision

Write the product decision, uncertainty and consequence. For example: “People abandon a booking flow; we need to learn whether available slots, terminology or validation are contributing.” Record what is known from existing evidence and what is only assumed. Distinguish the business outcome from the participant's goal. A conversion increase can coexist with worse understanding or involuntary choices.

Define audience segments by task-relevant differences: familiarity, frequency, context, device, language, access method and constraints. Use existing research, support themes and analytics when available and authorized. Minimize personal data and do not infer diagnoses or protected traits from behavior. Create provisional personas only as hypotheses with evidence gaps.

## 2. Choose methods for the question

| Question | Useful method | What it cannot establish alone |
|---|---|---|
| What are users doing and why? | Contextual observation, recent-experience interview | Population prevalence or a causal product effect |
| Can people find categories/content? | Task-based IA evaluation, tree test, card sorting when appropriate | Complete interface usability or visual accessibility |
| Where does a task break? | Moderated/unmoderated usability session with defined tasks | Statistical prevalence from a convenience sample |
| How do people perceive the experience? | Neutral survey or appropriate validated instrument | Actual completion, correctness or underlying cause |
| Which proposal supports a task better? | Comparative study with counterbalanced order when useful | A general winner independent of participant/context |
| Does a change affect a measured outcome? | Appropriately designed randomized A/B study | An explanation of all mechanisms or fairness across all segments |
| Where is visual attention going? | Eye-tracking study aligned to a question | Understanding, trust or success from gaze alone |

Expert heuristic inspection and cognitive walkthrough are useful for finding candidates quickly. They are not replacements for actual target users and do not validate personas. Combine methods when their evidence answers different parts of the decision.

## 3. Plan recruitment, consent and logistics

Define eligibility, recruitment channels and likely biases. Cover material variation in experience, devices and access needs. Use an appropriate sample rationale for the method; avoid a universal participant count. For statistical claims plan inference, power and missingness. For qualitative work seek variation in mechanisms and document remaining uncertainty.

State purpose, expected activities, duration, optional recording, data storage/access, retention/deletion, withdrawal process and researcher contact. Confirm participation is voluntary and that stopping does not create an inappropriate penalty. Separate required operational data from research data. Provide accessible formats and reasonable participation methods. Never collect passwords, payment credentials or unnecessary medical details.

Choose a study environment that supports the task without exposing a live account or production data unnecessarily. Seed synthetic test data and realistic scenarios. For remote work plan setup assistance, fallback communication and participant privacy. Distinguish moderated observation from unmoderated task logs.

## 4. Interview and observe

Start with a recent concrete experience: “Tell me about the last time you changed an appointment.” Probe goal, steps, tools, constraints, workarounds and outcome. Ask neutral follow-ups (“What happened next?”) instead of confirming the team's hypothesis (“Was that button confusing?”). Future intention and feature preference are weaker evidence of actual behavior.

Separate participant statement, observed behavior and researcher interpretation. Capture de-identified quotes only with appropriate consent. Notice mismatches between what people say is easy and what their task performance shows. Do not challenge participants as if the interface's correctness were their responsibility.

## 5. Build realistic usability tasks

A task should state a believable goal and starting context without giving away the intended control. “You can no longer attend Tuesday's visit; find another suitable time and make sure your appointment changed” is more useful than “Click Reschedule.” Define success, partial success, failure, allowed help, stopping conditions and data reset before the session.

Cover primary, alternate and recovery paths. Include existing-record editing, no availability, invalid data and interruption when relevant. Don't require a participant to make a real purchase or disclose private data unless the study is explicitly designed and authorized for it.

If using think-aloud, tell participants to describe their interpretation rather than perform for the researcher. Neutral prompts should not reveal an answer. Record assistance. Speaking can alter timing; do not compare concurrent think-aloud times with silent task times without accounting for this difference.

## 6. Measure and interpret

For task success define the denominator and success criteria; report independent/helped/partial/failure separately where useful. For time define start/stop and how failures/timeouts are handled. Record errors and their definitions, assists, abandonments, device/access method and relevant experience. Include learning, retention or efficiency measures only if the study actually observes them.

Survey distributions need n, response options, missing/not-applicable answers and recruitment context. Do not compute a standardized usability score from this package's original ease/satisfaction items. If SUS or another validated instrument is required, use the official wording, administration/scoring guidance and applicable permissions, keeping that instrument separate.

Code qualitative observations into themes while keeping contradictory cases visible. Distinguish an observed barrier from an inferred cause. Prioritize impact, reach and recurrence with confidence; a severe access blocker matters even in a small sample. Avoid percentages that imply population precision from a few convenience participants.

## 7. Synthesize into design decisions

Create a research-backed persona or journey only when evidence supports its important claims. Link pain points to observations. Record alternatives and rationale; prototype uncertain or costly changes before a wide implementation. A research recommendation should identify the task, people affected, evidence, expected improvement and how to retest.

A case study should show problem, research, decisions, implementation, evaluation and outcome. Include what did not improve and what remains unknown. Do not invent a business impact metric when only a prototype observation exists.

## 8. A/B and comparative study safeguards

Predefine hypothesis, primary outcome, randomization unit, eligibility, guardrails, sample/power approach and stopping rule. Watch contamination, concurrent changes, missing data and unequal exposure. Don't stop because an early p-value or favorable dashboard appears. For within-person comparison consider learning/order effects; rotate or counterbalance where appropriate. A statistically detectable effect is not automatically meaningful, ethical or accessible.

## 9. Agent deliverables

Without participants: decision brief, assumption register, method/recruitment plan, consent draft, instruments, task/observation sheet, analysis plan and follow-up questions. With authorized supplied study data: source/provenance, cleaned evidence without unnecessary identifiers, themes, metrics with definitions and limitations, recommendations. Mark participant execution pending when it has not occurred. AI-generated participants may help rehearse a script but must never appear in the findings as real users.
