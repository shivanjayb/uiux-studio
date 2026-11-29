# B7 — From user goals to behavior and implementation

## Evidence and edition boundary

The syllabus ISBN resolves to Cooper's 1995 *About Face*, while its author/title wording is inconsistent. The original edition's full text was not obtained. This expansion read the complete **30-page publisher excerpt of the fourth edition**, [Wiley excerpt](https://catalogimages.wiley.com/images/db/pdf/9781118766576.excerpt.pdf), and its [publisher contents](https://www.wiley.com/en-us/About+Face%3A+The+Essentials+of+Interaction+Design%2C+4th+Edition-p-9781118766576). These are labeled supplements; they cannot establish which detailed methods appear in 1995.

The excerpt discusses user goals, the implementation/mental/represented model distinction and an overview of a six-phase goal-directed design process. It is an overview, not full access to the later research/persona chapters. The AF procedures below are UIUX Studio's original operational adaptations. They do not guarantee business success or force a fixed team structure from historical examples.

## AF-01 — Separate goals, activities, tasks and implementation

Write the desired end condition in the person's terms and distinguish it from business targets and current UI actions. “Keep an appointment at a suitable time” is a goal; finding a record and choosing a slot are tasks; opening a modal is an implementation step. Preserve essential constraints while asking whether the current work is necessary to achieve the goal.

Use existing evidence or state the assumption. A requested feature can suggest a need but doesn't fully describe it. **Output:** goal/task/constraint distinction with the evidence source. **Verification:** an actual outcome, not the presence of a screen or button. Don't silently replace the product's purpose in pursuit of an imagined better goal.

## AF-02 — Compare three models

Record what the implementation actually does, what the person likely understands about the work and what the interface represents. Look for internal codes, technical transactions or data structures exposed as mandatory user decisions. Consider a clearer representation while preserving truthful consequences and necessary domain detail.

For scheduling, the backend may use internal resource IDs and status transitions; the interface may need understandable people, times and confirmation. Don't hide availability, fees or uncertainty to make the representation simpler. **Output:** mismatch record, alternative representation and validation plan. **Verification:** the intended audience can predict and understand the important effect; don't assert mental models from developer intuition alone.

## AF-03 — Connect research to models

Gather relevant user/context/domain evidence and stakeholder/technical constraints. Keep observed behaviors and goals traceable through any persona or workflow model. Avoid creating demographic biographies that don't influence decisions. If no research exists, keep a provisional hypothesis with a study plan instead of a fabricated research-backed persona.

Use scenario-based modeling to examine a representative desired experience and meaningful differences in usage. Include other people, environment and shared artifacts where they affect the task. **Output:** evidence → behavior pattern → goal/model chain. The excerpt explains the role of models; detailed collection follows the skill's research playbook, not an invented claim to the full persona chapter.

## AF-04 — Derive requirements before choosing widgets

For an important scenario, identify necessary information, actions, context and constraints. Distinguish what capability is required from how it will appear. Balance user, business and technical needs explicitly. Capture necessary access methods and error/recovery outcomes alongside the successful path.

**Output:** scenario-to-requirement record with acceptance evidence. A booking change might require showing the current arrangement, exploring allowed alternatives, reviewing consequences and verifying the new record; it does not inherently require a particular sidebar or modal. Reject only what is unsupported, not a legitimate constraint that makes the layout less minimal.

## AF-05 — Build and challenge the interaction framework

Choose an understandable structure for information, relationships, navigation and primary flows. Sketch alternatives at appropriate fidelity, using patterns and principles to resolve the actual problem. Inspect critical paths and validation scenarios including interruption, denied actions, absent data and failure.

The framework is a coherent product concept; visual styling follows its task relationships rather than compensating for missing behavior. **Output:** structure/flow concept and rationale, with useful alternatives. **Verification:** walkthrough/prototype evidence and participant gaps. Avoid building several disconnected attractive pages without a model of how work proceeds.

## AF-06 — Refine behavior, content and visual states

Specify real component behavior, data, language, transitions, layout and relevant access characteristics. Carry the goal through details: confirmation should explain what happened; pending state should not pretend success; correction should preserve useful work. Apply a consistent visual system without requiring identical appearance for different consequences.

**Output:** behavior/content/state specification and scoped implementation. **Verification:** actual critical task and alternate/recovery outcomes, shared components and supported input methods. A polished mockup can evaluate some visual choices; it cannot prove the implemented result.

## AF-07 — Support implementation without losing rationale

When engineering constraints change, assess the impact on the goal and agreed behavior. Propose a smaller coherent solution instead of allowing accidental local shortcuts to fragment the task. Keep the rationale and acceptance boundaries available to the implementation team. This can be lightweight for a small change; it doesn't require a separate organizational department.

**Output:** constraint/change/decision record and relevant retest. Don't use design consistency as a reason to overwrite unrelated code or user edits. General fixes are host-agent work, not the Python helper's automatic transformations.

## AF-08 — Reduce unnecessary work while preserving control

The public fourth-edition contents names topics including interaction flow, avoidable work, data entry/retrieval, undo, previews, differing needs and controls/dialogs. Those headings confirm topic scope, not access to the full chapter treatment. This original review asks which repeated entry, navigation, interruption or internal housekeeping can safely be reduced.

Choose a task and trace each step's contribution. Verify automation, defaults or reuse against permissions, correctness and user understanding. An expert repeated-use task may prioritize throughput differently from a first-use kiosk; don't apply a single novice tutorial to every context. Preserve manual correction and truthful consequences where required.

**Output:** work/consequence/alternative matrix. **Verification:** actual effort and error/recovery evidence, with satisfaction or business impact left unclaimed unless studied.

## Process compatibility

The fourth-edition overview's phases—research, modeling, requirements, framework, refinement and support—are distinct from the six-stage empathize/define/ideate/prototype/test/implement teaching frame already used in the syllabus guide. They can inform the same lifecycle; don't run duplicate ceremonies or label them identical. Use the smallest useful procedure that connects evidence, design and implementation in this task.

For detailed execution read [research](../research-playbook.md), [design development](../development-and-improvement.md) and [specialist tests](../testing-protocols.md). Record actual source/edition support with any attributed claim, while labeling agent-specific checklists and examples as original application.
