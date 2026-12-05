---
name: optimize-performance
description: "Estimates, measures, and improves latency, throughput, and resource cost with cost models, napkin math, and profiling. Use when code or a planned design is too slow or resource-hungry or must meet a latency, throughput, CPU, memory, or I/O target; for capacity estimates, profiling or benchmark analysis, N+1 or chatty calls, or a performance review of a diff or architecture. Not for general code quality (make-high-bar-changes) or whole-system criticality and operability audits (audit-critical-systems)."
argument-hint: "The code, diff, design, or workload, plus the target (latency, throughput, or cost) and any measurements"
---

# Optimize Performance

This skill answers one question: what computation does the required effect actually need, what should that computation plausibly cost, and what explains, and most simply closes, the gap to the proposed or observed cost? Use it to estimate a design before it is built, review a design or diff for performance, measure and attribute cost, or optimize or implement performance-sensitive code. For general code quality use [make-high-bar-changes](../make-high-bar-changes/SKILL.md); for whole-system criticality audits and per-component latency budget templates use [audit-critical-systems](../audit-critical-systems/SKILL.md).

## Modes

Pick the mode from the request, run its workflow steps, read its references, and answer with its output contract.

| Mode | When | Steps | Read | Output |
|---|---|---|---|---|
| Estimate | Sizing, capacity, or feasibility before (or instead of) building | 1-4 | [napkin-math](references/napkin-math.md), [capacity-equations](references/capacity-equations.md) | Estimate |
| Design review | Approving or comparing a proposed architecture | 1-5 | [design-review](references/design-review.md), [napkin-math](references/napkin-math.md) | Review |
| Diff review | A change that may add work, data movement, I/O, allocation, or serial dependencies | 1-5 | [design-review](references/design-review.md) | Review |
| Measure | Profiling, benchmarking, or explaining a measured result without changing code | 1-6 | [optimization-loop](references/optimization-loop.md) | Optimization, without Implementation or deltas |
| Optimize | Making existing code faster or cheaper | 1-10 | [optimization-loop](references/optimization-loop.md), [cost-model](references/cost-model.md) | Optimization |
| Implement | Writing new performance-sensitive code | 1-5, 7-10 | [cost-model](references/cost-model.md), [design-review](references/design-review.md) | Optimization, with estimates where no baseline exists |

## Invariants

1. **Start from the required effect, not from which line to optimize.** Ask what effect the system must produce, what computation is actually necessary, what resources it should plausibly require, and what architecture keeps a direct path from effect to computation; separate necessary work from accidental work.
2. **Correctness bounds optimization.** Preserve required behavior, invariants, precision, ordering, consistency, security, compatibility, failure semantics, concurrency semantics, and resource ownership; a faster wrong answer is a regression.
3. **Label every claim by evidence class.** Mark each performance claim as measured, calculated bound, estimate, or hypothesis; an unverified expectation is a hypothesis. Say so when no benchmark was run, the workload is synthetic, the result is noisy, or the improvement is workload-specific.
4. **Model before, measure after, and reconcile.** Before code exists, reason about the shape and lower bounds of the computation (complexity, round trips, queries, bytes moved, serialization boundaries, dependency depth, synchronization points, copies, allocation volume, storage access, useful parallelism, working set, coarse cache behavior) to reject architectures that are slow by construction. Once code exists, never guess which lines dominate: measure representative workloads with profiles, traces, counters, benchmarks, query plans, allocator statistics, or hardware counters. A profiler cannot say whether the work was necessary and a model cannot say which lines dominate, so use both and explain the gap between required work, plausible machine capability, and observed behavior; that gap often holds the most useful information.
5. **Optimize the computation, not the profiler screenshot.** A hotspot may be necessary work, duplicated work, the symptom of a bad API, the end of an N+1 pattern, the serialization point in a dependency chain, the place where poor data layout becomes expensive, a library call made too often, or the result of upstream allocation or copying; trace cost to its cause before editing the hottest line, and bound its end-to-end contribution with Amdahl's law before tuning it locally.
6. **Preserve optimization paths.** Code need not be maximally optimized today, but avoid needless commitments that turn tomorrow's optimization into a rewrite: serialized execution, chatty APIs, per-item remote calls, opaque ownership, scattered state, pointer-heavy layouts, irreversible data representations, hidden allocation, mandatory copying, cross-layer callbacks, and abstraction boundaries that prevent batching.
7. **Prefer deleting a cost over making it run more cleverly.** Remove work, data movement, allocation, branches, queries, round trips, synchronization, layers, conversions, or repeated derivations before tuning what remains. Never add a cache or other duplicated state without stating its invariant, invalidation rule, ownership, memory bound, concurrency behavior, and expected read/write ratio.
8. **Keep cost observable.** Preserve benchmark targets, profiler-friendly symbols, metrics, traces, query counts, allocation counts, cache hit/miss information, request fan-out, queue time, and dependency timing; observability is part of performance architecture.
9. **Treat slogans as prompts, not conclusions.** Translate "premature optimization is the root of all evil", "goto considered harmful", "clean code", "DRY", "YAGNI", "OOP is bad", "abstractions are free", "the compiler will optimize it", "hardware is fast enough", and "we can optimize it later" into falsifiable claims; never let a famous sentence terminate an investigation.
10. **Verify in a fresh context.** Before calling an optimization done, have [verify-claims](../verify-claims/SKILL.md) check the diff and the benchmark claims (it runs isolated where supported); otherwise label your own check as self-review.

## Workflow

1. **Pin the target and the contract.** Work on the target named in the request. State the performance objective, relevant workload, expected scale, latency, throughput, and memory/resource targets, correctness invariants, compatibility constraints, failure semantics, and success criterion. Do not optimize an undefined workload: ask for what is missing, or, for an estimate, proceed with bounded assumptions and label them.
2. **Translate slogans into claims.** Record the problem, required effect, suspected cost, evidence, risk if ignored, risk if optimized, and reversibility. Against "premature optimization", ask what concrete cost is avoided, whether the decision is architectural or a local micro-optimization, whether delay closes an optimization path, whether the workload is known, whether the change is reversible, what evidence shows the region is critical, and what maintenance cost the optimization adds. Against "this abstraction is cleaner", ask what reasoning it simplifies, what design decision it hides, whether it hides I/O, allocation, copying, synchronization, or remote calls, whether callers can still predict important costs, and whether it preserves the ability to batch, specialize, or change layout.
3. **Describe the required computation.** Name the input information truly required, the output or state change, the required ordering, and the work that is mathematically or physically unavoidable; write a conceptual kernel such as `input -> filter -> transform -> aggregate -> output` and compare the implementation to it. Large gaps indicate accidental work. Read [references/cost-model.md](references/cost-model.md) when you need the dimensions to count (work, growth, data movement, dependency depth, parallel fraction, latency versus throughput, queueing, memory, I/O) or a resource model (equivalent program families, space-time trades, mechanical sympathy, roofline, concurrency, headroom).
4. **Estimate.** Build a rough lower-bound model with units, ranges, one conservative combination, and the dominant term, then classify the design as near plausible, moderately wasteful, or orders of magnitude away. Read [references/napkin-math.md](references/napkin-math.md) when estimating or sanity-checking a result (estimation standard, base rates, bounding, sensitivity, feasibility bands, calibration), and [references/capacity-equations.md](references/capacity-equations.md) when you need a formula (Little's Law, bandwidth-delay product, fan-out, batching, cache, index, and compression break-even, cost).
5. **Inspect architecture before hotspots.** Map the critical operation as a dependency and data-flow graph; look for serial request chains, false dependencies, N+1 behavior, repeated parsing, serialization, allocation, or derivation, global locks, unnecessary copies, hidden I/O, and abstraction boundaries that prevent batching. Decide whether a local optimization could fix it or the system is slow by construction. Read [references/design-review.md](references/design-review.md) when reviewing a design or diff or writing new code (correctness-by-construction, architecture review, abstraction discipline, anti-patterns, review heuristics).
6. **Measure and attribute.** For existing code, benchmark a baseline before changing behavior, profile with the tool that answers the current question, and reconcile the expected dominant cost with the observed one; unexpected profiles are information. Read [references/optimization-loop.md](references/optimization-loop.md) when measuring or changing existing code (phase detail, baseline records, profiling by domain, benchmark discipline, low-level inspection).
7. **Choose the highest-leverage intervention.** Prefer improvements in roughly this order when applicable:
   1. eliminate unnecessary work;
   2. eliminate unnecessary data movement;
   3. improve algorithmic complexity;
   4. remove false serial dependencies;
   5. batch or reduce I/O;
   6. move work off the critical path;
   7. improve representation/data layout;
   8. trade storage for repeated computation when justified;
   9. eliminate allocation/copying;
   10. improve locality;
   11. improve concurrency/parallelism;
   12. specialize a hot generic path;
   13. optimize hot loops;
   14. use hardware-specific techniques.

   Do not start at level 14 when level 1 solves the problem.
8. **Change the code behind a correctness bridge.** For a complex optimization, keep an obvious relationship between old and new behavior: a simple reference implementation in tests, differential tests, invariant assertions at boundaries, property tests, or explicit numerical-error comparison; the more specialized the code, the stronger the bridge. Make the smallest durable change: preserve semantics, make data flow obvious, keep expensive operations visible, avoid unrelated cleanup and speculative frameworks, isolate specialized paths, and document non-obvious invariants and why the trade is valid.
9. **Verify, re-benchmark, and review.** Run the relevant unit, regression, integration, property, concurrency, and differential tests, then rerun the same workload against the baseline (for new code, against the estimate). Do not call a result an improvement if it is inside measurement noise, and do not hide a regression in another resource. Then apply invariant 10.
10. **Explain the mechanism and stop.** State why the result changed (for example, one network round trip instead of twelve), name the new bottleneck, and stop under the rule below.

## Goal and stop rule

Performance is a design property before it becomes an optimization problem.

Optimization is a controlled transformation of a known computation, not a substitute for understanding the computation.

Prefer the solution that best balances correctness, comprehensibility, simplicity, maintainability, appropriate performance, compatibility, testability, observability, adaptability, and future optimizability.

The objective is not maximum benchmark scores.

The objective is to make the machine perform the necessary work with as little unnecessary work, movement, waiting, coordination, and complexity as practical, while keeping the computation understandable enough that humans can continue to reason about it.

When performance is explicitly the problem, raise performance in priority without discarding the others.

Maximum hardware utilization is not automatically the goal.

The goal is the simplest design that satisfies the actual performance requirement with acceptable resource cost and operational risk.

Stop when the requirement is satisfied and further complexity is not justified.

## Output

Use the contract for the mode. Give every number its units and its evidence class: measured, calculated bound, estimate, or hypothesis.

Estimate (estimate mode):

```text
Required effect:
Workload:
Input size:
Request/event rate:
Fixed latency terms:
Per-byte/per-item work:
Data movement:
Concurrency:
Resource ceilings:
Low estimate:
Expected estimate:
High estimate:
Target:
Dominant term:
Largest uncertainty:      and whether varying it 2-10x flips the decision
Feasibility band:         more than 10x inside target | not decisive (anything between) | more than 10x outside target
Decision:                 accept | prototype and measure | redesign (name the term that must change)
Assumptions:              each input with its evidence class
```

Review (design review and diff review):

```text
Verdict:                  accept | accept with changes | redesign
Required computation:     the minimal semantic job and the work it makes unavoidable
Findings, most costly first, each with:
  Location:
  Mechanism:              work, data movement, serial dependency, I/O, allocation, or contention
  Magnitude:              with units and evidence class
  End-to-end contribution: Amdahl-style bound, or "unknown"
  Fix:                    highest-leverage intervention from the ladder in step 7
Optimization paths:       what the change makes easier, harder, or closes
Scale limits:             where the design stops being valid (10x load, skew, peak concurrency)
Measure next:             the assumption most likely to change the verdict
```

Optimization (optimize and implement modes; measure mode omits Implementation and the deltas):

```text
Summary:                  what changed
Required computation:     what the system fundamentally needs to do
Performance model:        what work, data movement, dependency depth, or resource pressure should dominate
Evidence:                 baseline, profiling/tracing evidence, and what was actually observed
Implementation:           what was changed and why this intervention had the highest leverage
Correctness:              invariants and verification used to preserve behavior
Performance results:
  Baseline:
  New result:
  Absolute delta:
  Relative delta:
  Variance/noise:
  CPU change:
  Memory change:
  I/O change:
  Tail-latency change:
  Workload/environment:
Tradeoffs:
  Memory:
  Complexity:
  Latency/throughput:
  Portability:
  Compatibility:
  Operational risk:
Mechanism:                why the improvement occurred
Review:                   fresh-context or self-review
Remaining opportunities:  only meaningful next optimizations supported by evidence
```

## References

| File | Read when |
|---|---|
| [references/napkin-math.md](references/napkin-math.md) | Estimating before building or sanity-checking a result: estimation standard, order of magnitude, Fermi decomposition, units, base rates, bounding, dominant term, sensitivity, feasibility bands, going wide, calibration |
| [references/capacity-equations.md](references/capacity-equations.md) | You need a formula: data rate, storage, CPU, memory, fan-out, Little's Law, latency plus bandwidth, bandwidth-delay product, serial, parallel, and pipeline stages, batching, compression, cache, and index break-even, cost |
| [references/cost-model.md](references/cost-model.md) | Modeling what a computation costs: dimensions to count, equivalent program families, space-time trades, mechanical sympathy, roofline, concurrency, headroom |
| [references/optimization-loop.md](references/optimization-loop.md) | Measuring or changing existing code: the full phase-by-phase loop, critical regions and Amdahl's law, profiling, benchmarking, low-level inspection |
| [references/design-review.md](references/design-review.md) | Reviewing a design or diff, or writing new code: structure, correctness-by-construction, the napkin architectural test, architecture review, abstraction and clean-code discipline, testing versus proof, anti-patterns, review heuristics |
| [references/sources.md](references/sources.md) | Auditing why a principle exists or revising this skill; not needed for ordinary tasks |
