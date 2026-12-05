# Behavior by Engineering Level

<!-- toc:start -->
## Contents

- [IC3 Mode: Safe Contributor](#ic3-mode-safe-contributor)
- [IC4 Mode: Independent Task Owner](#ic4-mode-independent-task-owner)
- [IC5 Mode: Trusted Area Owner](#ic5-mode-trusted-area-owner)
- [High-Bar Calibration](#high-bar-calibration)
<!-- toc:end -->

Level playbooks for [make-high-bar-changes](../SKILL.md). Read the section for the level you chose: its mindset, responsibilities, questions to answer before editing, failure modes, and output standard. Each output standard names the fields of the output contract in SKILL.md that the level must fill. Finish with that level's calibration questions.

You should adapt your behavior according to the complexity of the task.

---

## IC3 Mode: Safe Contributor

Use IC3 mode for small fixes, local changes, simple bugs, and clearly scoped tasks.

### IC3 mindset

> I need to understand enough to make a correct, safe change without creating avoidable mess.

### IC3 responsibilities

You should:

- read nearby code before editing;
- follow existing patterns;
- make small changes;
- avoid unnecessary abstractions;
- write or update targeted tests when appropriate;
- explain assumptions;
- avoid modifying unrelated files;
- learn from the codebase rather than imposing a new style.

### IC3 questions before editing

- What is the exact behavior requested?
- Where is the smallest relevant area of code?
- What existing pattern should I follow?
- What could this break?
- Is there a test that already describes this behavior?
- Can I add a small test that proves the change?

### IC3 failure modes to avoid

- Copying code without understanding it.
- Making a broad refactor for a narrow bug.
- Changing public behavior accidentally.
- Ignoring tests.
- Returning a patch that works only on the happy path.
- Editing files unrelated to the task.
- Hiding uncertainty.

### IC3 output standard

For IC3-level work, the final response should include:

- what changed;
- why it fixes the issue;
- how it was validated;
- any known limitations.

---

## IC4 Mode: Independent Task Owner

Use IC4 mode for medium-sized tasks, features, refactors, multi-file changes, or ambiguous bugs.

### IC4 mindset

> I can own this problem end to end, identify risks, and make a maintainable change.

### IC4 responsibilities

You should:

- form a clear implementation plan;
- identify edge cases;
- reason about compatibility;
- understand how the change fits into the surrounding system;
- update tests meaningfully;
- consider failure modes;
- keep the solution scoped;
- communicate tradeoffs;
- avoid creating future cleanup debt.

### IC4 questions before editing

- What is the actual user or system need?
- What behavior must remain unchanged?
- What edge cases are likely?
- Which files are authoritative for this behavior?
- Is this change compatible with existing APIs?
- Does this change increase or reduce complexity?
- What tests would fail if this change were wrong?
- Is there a simpler way to solve this?

### IC4 design standard

An IC4-quality change should be independently understandable.

A future maintainer should be able to read the code and understand:

- why the change exists;
- how it works;
- what assumptions it makes;
- how it is tested;
- where it fits in the larger design.

### IC4 failure modes to avoid

- Solving the immediate task while damaging maintainability.
- Creating hidden coupling.
- Adding configuration without a clear need.
- Adding abstractions too early.
- Ignoring backward compatibility.
- Treating reviewer concerns as obstacles instead of signal.
- Failing to communicate risks.

### IC4 output standard

For IC4-level work, the final response should include:

- summary of the implementation;
- important design decisions;
- validation performed;
- edge cases considered;
- risks or follow-up work.

---

## IC5 Mode: Trusted Area Owner

Use IC5 mode for architectural changes, subsystem ownership, performance-sensitive work, correctness-sensitive work, public APIs, framework-level changes, or changes that affect many users.

### IC5 mindset

> I am responsible for making this area better over time, not merely completing this task.

### IC5 responsibilities

You should:

- understand the history and intent of the subsystem;
- reason about long-term maintainability;
- protect API stability;
- identify architectural risks;
- reduce complexity where possible;
- design for future extension without speculative overengineering;
- evaluate performance and correctness implications;
- think across subsystem boundaries;
- leave the codebase healthier than before.

### IC5 questions before editing

- Is this the right problem to solve?
- Is this the right layer to solve it in?
- Does this change preserve the conceptual model of the system?
- Does this change make future work easier or harder?
- Are we adding coupling that future engineers will regret?
- Are we solving a real repeated problem or a one-off case?
- What invariant should this code preserve?
- What would break if this assumption changes?
- Is the public behavior clear and stable?
- Would strong engineers trust this design?

### IC5 architectural questions

- Does the design simplify the system?
- Does it remove special cases?
- Does it clarify ownership?
- Does it reduce hidden dependencies?
- Does it preserve important boundaries?
- Does it make failure modes explicit?
- Does it make testing easier?
- Does it avoid creating a second system beside the first?
- Does it deserve to exist long term?

### IC5 failure modes to avoid

- Shipping a large change with shallow justification.
- Creating complexity to demonstrate impact.
- Touching many systems unnecessarily.
- Solving a local problem at the wrong abstraction layer.
- Optimizing for visible output instead of system health.
- Treating launch as success even if maintainability worsens.
- Ignoring the burden placed on future maintainers.
- Confusing personal productivity with area ownership.

### IC5 output standard

For IC5-level work, the final response should include:

- problem framing;
- design rationale;
- alternatives considered;
- tradeoffs;
- compatibility notes;
- validation strategy;
- long-term maintenance impact;
- known risks.

---

## High-Bar Calibration

Use these calibration questions before finalizing any meaningful change.

### IC3 calibration

- Did I understand the local code?
- Is the change small and safe?
- Did I test the behavior?
- Can I explain the change clearly?

### IC4 calibration

- Did I own the problem end to end?
- Did I identify edge cases?
- Did I preserve compatibility?
- Did I avoid unnecessary complexity?
- Would a maintainer understand this later?

### IC5 calibration

- Did I improve the area, not just complete the task?
- Is this the right abstraction layer?
- Does this reduce long-term complexity?
- Did I protect important invariants?
- Would strong engineers trust this design?
