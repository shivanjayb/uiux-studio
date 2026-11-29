# Units I–V: syllabus-to-practice map

Source boundary: the course-content coverage is now checked against the user-supplied **three-page official syllabus**, course 2313402, K.K.Wagh Institute of Engineering Education and Research, Pattern 2023, Semester VII. All pages were text-extracted and visually inspected. See [source/provenance](syllabus-source.md), [all-topic matrix](syllabus-coverage.md) and [explicit topic notes](topic-notes.md). The earlier teaching conversation supplies supplementary explanations; the official document governs the named topic inventory. Detailed teaching notes and procedures below are original practical synthesis. Book IDs B1–B7 resolve in [books.md](books.md). Complete book texts were not supplied; no claim of exhaustive book knowledge or fully automatic testing is made.

Contents: I humans/visual UI/tools; II experience/usability/process; III management/evaluation; IV interaction/controls/devices; V service quality/visualization/evaluation/professional practice. Each section provides decisions and evidence to gather. Use [lifecycle gates](../assets/lifecycle-checklists.md) to record completion.

## Unit I — Introduction and overview of UI

### Humans, perception and cognition

Input channels include vision, hearing and touch. Output includes speech, typing, gestures and movement. Design for combinations of channels and abilities: text alternatives, captions, keyboard access, perceivable feedback and device-appropriate controls. Do not require a single sensory cue to understand a state.

Distinguish sensory memory (iconic/echoic/haptic), working/short-term memory and long-term memory. Episodic memory concerns experiences; semantic memory concerns knowledge. Semantic networks, frames, scripts and production rules describe ways knowledge and actions may be organized. Translate these models into recognizable objects, meaningful grouping, visible status and familiar sequences. Forgetting may reflect interference as well as time. Prefer recognition to unsupported recall. Chunking helps when groups are meaningful to the audience; memory estimates do not prescribe a menu count.

Thinking includes reasoning, problem-solving and decision-making. Emotion and stress affect attention and error recovery. The Stroop effect illustrates interference between competing signals: conflicting text and color should not encode opposing instructions. Consider individual differences in age, culture, language, sensory/motor ability and experience. Validate the actual task; do not infer usability from a demographic stereotype.

**Evidence:** keyboard and assistive-technology task observations, comprehension probes, error/recovery notes, and layouts under translation and zoom. **Static support:** IMG_ALT, DOC_LANG, HEADING_ORDER are incomplete source cues. **Books:** B2, B4, B6.

### Interface foundations and composition

UI comprises visual/interactive controls; UX includes the broader experience before, during and after interaction. Roles may include research, information architecture, interaction, visual/product design, writing, accessibility and front-end development; assign decisions rather than assuming one role covers all evidence.

Historical progression from command-based computing to GUI, web, mobile and newer modalities explains inherited conventions. Platform, navigation, wording, visual, interaction, feedback and accessibility conventions reduce learning when they match user expectations. Do not preserve a convention that obstructs the intended task without testing alternatives.

Screen-based interfaces combine templates and content. Formal elements include layout, typography, colors, images, icons and graphics. Typography anatomy (baseline, x-height, ascenders/descenders, stem, bowl, counter, terminal and spine) informs legibility and visual fit; it cannot determine a universal font choice. Active elements include buttons, radios, dropdowns, navigation, toggles, checkboxes, modals and sliders. Compose them through hierarchy, alignment, proximity, spacing and balance; verify long text and empty/error states.

Visual communication must express meaning and priority, including for users who cannot perceive the chosen color or image. Interface applications include web/mobile, e-commerce, wearables, smart homes, social/education/games and AR/VR; local source auditing covers only a subset of web artifacts.

### Process, tools and prototypes

Use user/task/environment analysis → design → implementation → validation as an iterative frame. A wireframe explores structure; a mockup explores visual detail; a prototype tests behavior. Select low/mid/high fidelity to resolve the current uncertainty. The official syllabus mentions Sketch, InVision (historical), Axure RP, Figma, Flutter and mockups. Treat them as examples of design/prototyping/implementation categories rather than mandatory dependencies or verified current product recommendations. Flutter is an implementation framework, not equivalent to a wireframing tool.

**Evidence:** component/state inventory, content model, responsive prototypes and design rationale. **Books:** B1, B3, B5. Browser inspection is necessary for layout and legibility.

## Unit II — User experience

### Foundations, users and designing experience

Use user-centered, research-driven, iterative work. Good design supports users' goals, clear choices, feedback, consistency, accessibility and recovery. Poor design often manifests as confusion, needless effort, hidden state or repeated error; aesthetic preference alone is weak evidence.

Use interviews and observation to understand needs and workarounds; surveys to describe self-report; usability testing to observe behavior. Personas must trace to evidence or be labeled hypotheses. Journeys describe an experience over time; user flows show task paths; information architecture organizes content; experience maps capture broader context and emotions. Do not treat a flow drawn by the team as proof that people understand it.

UX includes usefulness/functionality, usability, content, aesthetics and emotional response. Layout principles include contrast, alignment, proximity, hierarchy and whitespace, supported by grids and responsive behavior. A Z scanning pattern may describe some simple layouts; it is not a universal reading law. Validate reading order in the actual language/content.

Interaction design covers actions and system responses. Microinteractions should communicate status without distraction. Distinguish affordances (possible actions) from signifiers (perceivable cues). Navigation should communicate current location, destinations and route back; breadcrumbs, search or sticky navigation are context-dependent tools, not mandatory features.

### Usability, universal usability and principles

Measure effectiveness, efficiency and satisfaction for defined tasks and contexts; include learnability, memorability, error tolerance and retention where relevant. Practical evidence includes completion rate/time, errors, assistance and user statements. Define denominators and successful completion before measuring.

Universal usability considers equitable use, flexibility, simple interaction, perceivable information, error tolerance and low effort across varied users. GUI concepts include windows, icons, menus, controls, direct manipulation and feedback; web UI additionally depends on browser behavior, responsiveness and connectivity. Accessibility is part of the task, not a later visual polish pass.

Apply consistency, feedback, error prevention, recognition, user control and meaningful simplicity. Gestalt proximity/similarity/closure/continuity/figure-ground can explain grouping; check whether relationships are also expressed semantically. Hick's law suggests organizing complex choice; Fitts's law suggests considering target size and distance. Pareto is a prioritization hypothesis, not guaranteed 80/20 data. Norman's affordances, signifiers, mapping, constraints and feedback are review lenses, not a source-code scoring formula.

### Process and release

Empathize → define → ideate → prototype → test → implement is a useful cycle; revisit earlier assumptions as evidence changes. Expert evaluation, user testing and A/B experiments answer different questions. Release with monitoring and a route for feedback. AI, personalization, voice and immersive interaction are package examples illustrating the syllabus topic of trends, not automatic improvements or a statement of current market adoption. Applications span mobile/web, commerce, education, health, finance and navigation; high-consequence contexts need domain-specific evaluation.

**Evidence:** validated problem statement, task flow/prototype results, defined metrics, accessibility review and release feedback. **Static support:** VIEWPORT and ZOOM_DISABLED are narrow hints. **Books:** B1–B7 as relevant; B3/B7 for tasks, B2 for cognition.

## Unit III — Design process

### Managing design

Organizational support includes team roles, collaboration, management commitment and user participation. Four pillars: UI requirements; guidelines and processes; software tools; expert reviews and usability testing. Establish an owner and evidence gate for each. Waterfall, iterative and Agile methods organize delivery differently; research and validation still need to happen at useful times.

Human considerations include physical, sensory, cognitive, emotional, cultural and environmental constraints. Requirements should specify users, tasks and context, not only a list of screens. Include acceptance criteria such as successful completion with relevant access methods and recovery from interruptions.

### Principles and measurement

Learnability includes predictability, familiarity, consistency and transfer/generalizability. Flexibility includes appropriate ways of interacting. Robustness includes observability, recoverability, responsiveness and task support. Formative assessment improves a developing design; summative assessment evaluates a defined result. Neither can be reduced to visual preference.

Measure learning time, performance speed, errors, retention and satisfaction. Objective measures may include success, time, steps, assistance and response latency; self-report complements these observations. Report sample/context and uncertainty; distinguish correlation from a demonstrated cause.

The recovered faculty outline distinguishes **Theo Mandel's three golden rules** (user control, reduced memory load, consistency) from **Shneiderman's eight rules** (consistency, universal usability, feedback, closure, error prevention, reversibility, user control and reduced memory load). Use both as inspection lenses, preserving this distinction rather than claiming a single universally titled list.

### Evaluation and professional constraints

Expert reviews inspect principles; cognitive walkthroughs inspect how a newcomer understands task steps; usability testing observes representative users; acceptance testing checks predefined requirements. Record reproducible observations, affected tasks, impact and retest conditions. Avoid counting the same underlying issue several times across screens.

Legal topics in the recovered outline include copyright, patents, privacy, accessibility, licensing, liability and consent. Identify relevant scope and specialist ownership. This package does not determine applicable law or certify compliance.

**Evidence:** requirements-to-test traceability, decision log, measured task results, issue owners and acceptance records. **Static support:** no static rule establishes sound management or user satisfaction. **Books:** B4, B6, with B7 for goals.

## Unit IV — Interaction styles and controls

### Styles and menus

Compare command-line, menu-driven, form-based, direct manipulation, conversational, gestural and natural-language styles according to user expertise, discoverability and task repetition. Direct manipulation includes selecting, dragging, moving and resizing visible objects; provide alternatives where required and avoid assuming a pointer. Virtual environments add spatial, motion and device constraints outside this CLI's scope.

Menus can be linear, hierarchical, simultaneous, contextual, mega or tabbed; breadth/depth should follow content and observed findability. Main, secondary, utility, quick-action and dynamic menus serve different functions. Labels should use familiar, concise, consistent language with coherent grouping. Test current state, keyboard navigation and search where useful. Graphical patterns (pull-down, pop-up, dropdown, ribbon, tile, tabs, carousel, sidebar and floating menus) are choices, not a checklist of features to implement.

### Forms, dialogs and commands

Form fill-in requires clear labels, input purpose, grouping, reasonable formats, validation and actionable recovery. Controls include text fields, selects, radios, checkboxes, toggles and submit/reset actions. Preserve input after errors and distinguish selection from immediate action. Explain consequences where important.

Modal dialogs constrain interaction with the underlying view; modeless dialogs allow it. Alerts, input prompts and progress dialogs serve different purposes. Test focus, naming, background interaction, dismissal, Escape where appropriate and return to the invoking control. A role attribute alone does not create correct modal behavior.

Command organization/functionality includes discoverability, access and execution. Menus, toolbars, contextual actions, shortcuts, voice and progressive disclosure can coexist. Use meaningful action names and recognizable abbreviations. Linear, hierarchical, ribbon/grid and command-line structures should match tasks and skill levels.

### Devices, collaboration and implementation

Keyboard, mouse, touch, microphone, stylus and controllers provide input; screens, speakers and haptics provide output; touchscreens, headsets and watches combine modalities. Test the supported combinations and environmental constraints rather than assuming desktop equivalence.

Collaboration requires clear sharing, permissions, versions, conflicts and feedback. Social participation includes profiles, likes, comments, sharing, hashtags, stories and notifications; evaluate consent, exposure and control when relevant. Implementation support includes toolkits, components, frameworks, events and testing tools. Reusing a component reduces some inconsistency but does not establish accessible integration.

**Evidence:** complete task paths with keyboard/pointer/assistive technology, form error/recovery demonstrations, dialog behavior and shared-state scenarios. **Static support:** FIELD_LABEL, EMPTY_ACTION, DUPLICATE_ID, POSITIVE_TABINDEX, BLANK_REL, CLICK_ONLY, DIALOG_REVIEW and FOCUS_OUTLINE are partial candidates. **Books:** B3, B4, B5, B6, B7.

## Unit V — Usability evaluation and design issues

### Quality of service and visual design

Responsiveness, reliability, consistency, efficiency and availability shape experienced quality. Response-time impact models relate delays to attention and productivity; variability can undermine predictability even when averages look acceptable. Measure distributions under representative conditions and give honest progress/cancellation/recovery. Do not interpret a psychological timing heuristic as a universal latency budget.

Balance function and fashion: visual appeal can affect perceived usability while concealing task failures. Error messages should identify the problem and next useful action without blame or loss of input. Cover input, authentication, system, network and permission failures. Screen/web/window design includes titles, navigation, content, controls, scrolling, resize and status; web applications should respect expected browser navigation. Color involves hue, saturation, brightness, contrast, harmony and meaning. Rendered contrast depends on actual foreground/background/state; this CLI does not calculate it.

### Information visualization

Match data type to user task: one-dimensional, two-dimensional, three-dimensional, temporal, multidimensional, tree or network. Support overview, zoom, filter, details-on-demand, relate, history and extract where the task calls for them. Verify axes, scales, units, comparisons, provenance, uncertainty and an accessible alternative. Watch clutter, misleading charts, large datasets, data quality, keyboard barriers and performance. Individual effects include learning/productivity/satisfaction/privacy; societal effects include inclusion and access to education, health and public services.

### Evaluation methods

- Usability testing: users attempt realistic tasks; define outcomes before observing.
- Heuristic evaluation: reviewers identify candidate issues using stated principles; reconcile duplicates and disagreement.
- Cognitive walkthrough: at each step ask whether a newcomer forms the goal, sees the action, associates it with the goal and understands feedback.
- Surveys/questionnaires: measure self-report with neutral items, clear anchors, optional answers and a sampling plan.
- Eye tracking: fixations/saccades and heatmaps inform attention questions; gaze alone does not establish comprehension or success.
- A/B testing: predefine outcome, assignment, sample/power approach and guardrails; don't stop early simply because an effect appears favorable.
- Remote testing: select moderated/unmoderated methods based on the question, tool access and support needs.
- Think-aloud: reveals interpretation but can alter timing; distinguish concurrent verbalization from uninterrupted task measurement.
- Comparative evaluation: use comparable tasks, participants and conditions; account for order/learning effects.

Industry trends and career roles provide professional context, not source checks. Case studies should show problem → research → solution → evaluation → outcome, including limitations. Professional practice requires collaboration, ethics, accessible design, documentation and iteration. Potential roles include UI/UX/product/interaction designer, researcher and usability specialist.

**Evidence:** latency distributions, failure-state demonstrations, chart task tests, study design/results and a prioritized follow-up plan. **Static support:** AUTOPLAY is only a review cue. **Books:** especially B4/B6, plus B1/B5 for visual composition and B7 for behavior.
