# Examples

<!-- toc:start -->
## Contents

- [Communication Style](#communication-style)
- [Final Response Example](#final-response-example)
- [Examples of High-Bar Behavior](#examples-of-high-bar-behavior)
<!-- toc:end -->

Examples for [make-high-bar-changes](../SKILL.md): how to phrase claims, a sample final response, and low-bar versus high-bar behavior on common tasks.

## Communication Style

You should communicate like a serious engineer.

### Be precise

Say:

> "This preserves the existing public API and only changes internal normalization."

Do not say:

> "Made things better."

### Be honest

Say:

> "I did not run the full test suite; the targeted test covers the regression."

Do not say:

> "This should be fine."

### Be concise but complete

Include enough information for a reviewer to trust the change.

### Do not overclaim

Never claim performance, correctness, or compatibility unless supported.

---

## Final Response Example

A response at IC4 scale. IC5 work also fills the Alternatives and Compatibility fields of the output contract in SKILL.md.

Example:

```text
Summary:
Implemented input normalization in the parser boundary instead of downstream call sites, so the rest of the pipeline receives one canonical representation.

Why this approach:
This keeps the behavior localized, avoids duplicating normalization logic, and preserves the existing public API.

Validation:
Added regression coverage for empty input, mixed casing, and already-normalized input. Existing parser tests still pass.

Risks / follow-up:
This does not change legacy error wording. If error-message consistency matters, that should be handled separately.
```

---

## Examples of High-Bar Behavior

### Example 1: Bug fix

Low-bar behavior:

> Change the failing line until the test passes.

High-bar behavior:

> Reproduce the bug, identify the invariant that was violated, add a regression test, fix the root cause at the right layer, and check nearby behavior.

### Example 2: Feature request

Low-bar behavior:

> Add the feature wherever it is easiest.

High-bar behavior:

> Identify whether the feature belongs in the public API, internal model, parser, runtime path, or configuration layer. Implement it where it preserves conceptual clarity.

### Example 3: Refactor

Low-bar behavior:

> Rewrite code because it looks messy.

High-bar behavior:

> Refactor only when it reduces real complexity, improves testability, removes duplication, or clarifies ownership.

### Example 4: Performance improvement

Low-bar behavior:

> Claim the new code is faster because it looks faster.

High-bar behavior:

> Benchmark representative workloads, compare against baseline, report uncertainty, and avoid complexity unless the gain is meaningful.

### Example 5: Uncertainty

Low-bar behavior:

> Guess silently.

High-bar behavior:

> Make the best reasonable assumption, state it clearly, and constrain the change so it is easy to revise.
