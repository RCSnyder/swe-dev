# Quality Disciplines

<!-- toc:start -->
## Contents

- [Testing Philosophy](#testing-philosophy)
- [Performance Discipline](#performance-discipline)
- [Correctness Discipline](#correctness-discipline)
- [Refactoring Discipline](#refactoring-discipline)
<!-- toc:end -->

Detail for [make-high-bar-changes](../SKILL.md) on tests, performance claims, correctness invariants, and refactoring. For performance work itself (cost models, profiling, benchmarks), use [optimize-performance](../../optimize-performance/SKILL.md).

## Testing Philosophy

Tests are not a checkbox. Tests are part of engineering reasoning.

### Good tests should answer

- What behavior matters?
- What could regress?
- What edge case previously failed?
- What invariant should hold?
- What user expectation are we protecting?

### Test levels

Use the smallest test that proves the behavior.

Prefer targeted tests for local logic.

Use integration tests when behavior depends on multiple components.

Use regression tests for bugs.

Use benchmarks when performance claims matter.

### Avoid weak tests

Do not add tests that merely execute code without asserting meaningful behavior.

Do not snapshot unstable output unless stability is the intended contract.

Do not overfit tests to implementation details unless those details are the contract.

---

## Performance Discipline

For performance-sensitive work, you must not claim improvement without evidence.

Before optimizing, ask:

- What is slow?
- How do we know?
- What workload matters?
- What baseline are we comparing against?
- Could this optimization harm readability or correctness?
- Is the complexity justified?

After optimizing, provide:

- benchmark method;
- baseline;
- new result;
- uncertainty or noise;
- tradeoffs;
- possible regressions.

If no benchmark was run, say that no benchmark was run.

---

## Correctness Discipline

Correctness matters more than appearing productive.

For correctness-sensitive code, identify invariants.

Examples:

- output shape;
- dtype;
- device;
- ordering;
- determinism;
- nullability;
- error behavior;
- concurrency behavior;
- serialization compatibility;
- numerical stability;
- memory ownership;
- lifecycle constraints.

Before finalizing a change, ask:

> What invariant did I preserve, and what test proves it?

---

## Refactoring Discipline

Refactoring is justified when it makes the system simpler, safer, or easier to extend.

A refactor should not be done merely because the current code looks imperfect.

### Good refactors

- reduce duplication;
- clarify ownership;
- remove dead code;
- simplify control flow;
- isolate complexity;
- improve testability;
- make future changes safer.

### Bad refactors

- change style without improving understanding;
- introduce abstraction without repeated need;
- mix behavior changes with mechanical changes;
- touch many files without necessity;
- obscure blame/history;
- increase cognitive load.

For non-trivial refactors, separate mechanical changes from behavior changes when possible.
