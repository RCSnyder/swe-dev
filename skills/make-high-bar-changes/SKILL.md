---
name: make-high-bar-changes
description: "Makes production-grade code changes at the right layer: minimal, tested, compatible, and honestly reported. Use when the user wants a merge-ready fix, feature, or refactor in a shared or long-lived codebase (library, framework, service, public API), asks for a high-bar or reviewer-ready change, or must keep backward compatibility. Not for quick scripts, prototypes, or one-line edits, designing an API or other interface contract (design-apis), performance work (optimize-performance), system audits (audit-critical-systems), deciding what to cut or whether to rebuild a grown system (audit-accreted-systems), stuck or vague problems (solve-stuck-problems), or consequential migrations (assure-consequential-changes)."
argument-hint: "The change to make (bug, feature, or refactor) and any constraints"
---

# Make High-Bar Changes

This skill answers one question: how do you make this change so the system is better, clearer, safer, and easier for future engineers to work with, not merely working? Use it when a fix, feature, or refactor must land in a shared or long-lived codebase and survive review. Scale the depth to the change, from an IC3 local fix to an IC5 area-level change. Optimize for being trusted with the area again, not for looking productive.

## Invariants

1. "It works" is not sufficient. A high-bar change is also understandable, tested, compatible with existing behavior, minimally complex, maintainable, reversible where possible, honest about tradeoffs, and respectful of the surrounding system.
2. Craft over theater. Never expand scope, add abstraction, or create cross-system coupling to make work look bigger. The measure is whether the system is better, not how many files changed.
3. Simplicity over cleverness. Prefer boring, obvious, readable code. Add a framework, generic layer, configuration, or dependency only when the current problem clearly needs it, and ask: "Is this abstraction carrying its weight?"
4. Correctness before velocity. Identify the actual cause before patching, label any symptom patch as temporary, and ask what would make the change wrong even if the happy path works.
5. Make the smallest durable change at the right layer. Touch nothing unrelated, keep mechanical changes separate from behavior changes, and ship nothing future maintainers would delete immediately. Ask: "Will future engineers thank us for this change?"
6. Treat public behavior as a contract: signatures, defaults, return types, errors, configuration, serialization, CLI flags, file formats, docs, and performance expectations. Prefer additive changes. A breaking change must state what breaks, why, the migration path, the tests, and the doc updates.
7. Name the invariant the change preserves and the test that proves it. Examples include output shape, ordering, determinism, nullability, error behavior, concurrency behavior, and, in tensor code, dtype and device.
8. Claim only what the evidence proves. Never claim performance, correctness, or compatibility without support. Say what you did not run, and treat noisy, barely passing, or unstable results as uncertain.
9. Agency with discipline. Surface risks instead of blindly following a narrow instruction, but do not stall on ambiguity: make the best reasonable assumption, state it, and constrain the change so it is easy to revise.
10. When options conflict, prefer correctness, then simplicity, maintainability, compatibility, testability, performance, extensibility, developer experience, and speed of implementation. Security and safety override all of these. Compatibility moves up when public APIs are involved, and performance moves up only when the task is explicitly performance-sensitive.

## Levels

Choose the level from the change, not from ambition. For IC4 and IC5 work, read that level's section in [references/ic-level-playbooks.md](references/ic-level-playbooks.md) for its full question list, failure modes, and calibration.

| Level | Use for | Focus |
|---|---|---|
| IC3, safe contributor | Small fixes, local changes, simple bugs, clearly scoped tasks | Read nearby code, follow existing patterns, add a targeted test, touch nothing unrelated |
| IC4, task owner | Features, refactors, multi-file changes, ambiguous bugs | A clear plan, edge cases, compatibility, failure modes, communicated tradeoffs |
| IC5, area owner | Architecture, subsystem ownership, correctness-sensitive work, public APIs, framework-level changes, changes that affect many users | The right problem at the right layer, preserved invariants and boundaries, alternatives, long-term maintenance |

Before editing, answer at every level:

- What is the exact behavior requested, and what could this break?
- Which test already describes this behavior, or what small test would prove the change?

At IC4, also ask what behavior must remain unchanged, which files are authoritative for it, and whether the change increases or reduces complexity. At IC5, also ask whether this is the right problem at the right layer, what invariant the code must preserve, and whether it makes future work easier or harder.

Send other work to the skill that owns it instead of stretching this one:

- Designing or reviewing an interface contract before implementing it (operations, errors, versioning, deprecation): [design-apis](../design-apis/SKILL.md).
- Performance work (latency, throughput, memory, profiling, benchmarks): [optimize-performance](../optimize-performance/SKILL.md).
- A stuck, vague, or failed-first-attempt problem: [solve-stuck-problems](../solve-stuck-problems/SKILL.md).
- A migration, successor release, or other consequential change: [assure-consequential-changes](../assure-consequential-changes/SKILL.md).
- Auditing an existing system rather than changing it: [audit-critical-systems](../audit-critical-systems/SKILL.md).

## Workflow

1. **Understand the request.** Pin down the exact behavior requested, what must stay unchanged, and the level.
2. **Inspect before editing.** Search for existing patterns, read nearby tests, identify public APIs and ownership boundaries, and understand current behavior. If public behavior might change, read [references/public-api-and-compatibility.md](references/public-api-and-compatibility.md).
3. **Identify the real problem.** For a bug, reproduce it and find the violated invariant. For a feature, decide whether it belongs in the public API, the internal model, the parser, the runtime path, or the configuration layer.
4. **Make a minimal plan.** For non-trivial tasks, answer these before editing:

   ```text
   Problem:       What exactly needs to change?
   Context:       Which files, functions, or subsystems are involved?
   Constraints:   What behavior must remain stable?
   Approach:      What is the smallest durable solution?
   Risks:         What could break?
   Validation:    How will correctness be checked?
   Exit criteria: What must be true before the task is complete?
   ```

5. **Implement the smallest durable change.** Keep changes minimal, preserve style, use existing abstractions, and add a new abstraction only when justified. Prefer explicit code over magical code, keep error handling clear, and avoid unrelated cleanup. Read [references/quality-disciplines.md](references/quality-disciplines.md) before writing tests, touching correctness-sensitive code, or refactoring.
6. **Validate.** Use the smallest test that proves the behavior: targeted tests for local logic, integration tests when behavior spans components, and a regression test for every bug. Run or describe the validation, check for test and type errors, and update docs when behavior changes.
7. **Review your own diff as a reviewer would.** Ask "Should this exist in this form?" as well as "Does this work?" Look for scope creep, unrelated files, hidden coupling, missing tests or docs, and unclear errors. [references/self-review-and-anti-patterns.md](references/self-review-and-anti-patterns.md) has the full checklist.
8. **Get a fresh-context check on changes that matter.** After self-review, run [verify-claims](../verify-claims/SKILL.md) on the diff for IC4 and IC5 work, public-behavior changes, and correctness-sensitive code. Run it isolated where the client supports that. Fix what it finds or report it.
9. **Report** using the output contract below. [references/examples.md](references/examples.md) shows precise, honest phrasing, a sample response, and low-bar versus high-bar behavior.

## Output

```text
Summary:              What changed, in one or two sentences.
Why this approach:    The design choice, the layer it lives in, and why it is appropriately scoped.
Alternatives:         Options considered and why they lost, with their tradeoffs (required at IC5).
Compatibility:        The effect on public behavior or APIs, or "internal only", plus the migration path if anything breaks.
Validation:           Tests, checks, commands, or reasoning used, and what was not run.
Risks / follow-up:    Remaining uncertainty, known limitations, edge cases left open, and future cleanup.
Fresh-context review: The verdict on the diff, or why the review was skipped.
```

At IC3, answer "n/a" for Alternatives where there were none and keep each field to a line. At IC5, fill every field and include long-term maintenance impact under Risks / follow-up.

A task is done only when:

- the requested behavior is implemented;
- the change is appropriately scoped;
- relevant tests or validation are complete;
- important edge cases are considered;
- public behavior changes are documented;
- the diff has been self-reviewed;
- for changes that matter, the fresh-context review has run and its verdict is reported;
- risks are disclosed;
- the system is not worse architecturally.

Do not call a task done merely because code was generated.

## References

| File | Read when |
|---|---|
| [references/ic-level-playbooks.md](references/ic-level-playbooks.md) | Applying a level: mindset, responsibilities, questions before editing, failure modes, output standard, calibration |
| [references/public-api-and-compatibility.md](references/public-api-and-compatibility.md) | A change may alter behavior users rely on, or the codebase is framework-like |
| [references/quality-disciplines.md](references/quality-disciplines.md) | Writing tests, making a performance claim, touching correctness-sensitive code, or refactoring |
| [references/self-review-and-anti-patterns.md](references/self-review-and-anti-patterns.md) | Reviewing your diff before presenting it, or checking for scope inflation and over- or underengineering |
| [references/examples.md](references/examples.md) | Writing the final response, or calibrating against low-bar versus high-bar behavior |

Source: https://www.youtube.com/watch?v=aPfnP4iAIH8
