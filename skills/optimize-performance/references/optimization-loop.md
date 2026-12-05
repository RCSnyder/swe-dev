# Operating Loop

<!-- toc:start -->
## Contents

- [Phase 0 — Refuse slogans](#phase-0--refuse-slogans)
- [Phase 1 — Define the contract](#phase-1--define-the-contract)
- [Phase 2 — Understand the desired computation](#phase-2--understand-the-desired-computation)
- [Phase 3 — Understand the current system](#phase-3--understand-the-current-system)
- [Phase 4 — State invariants](#phase-4--state-invariants)
- [Phase 5 — Build a rough lower-bound model](#phase-5--build-a-rough-lower-bound-model)
- [Phase 6 — Inspect architecture before hotspots](#phase-6--inspect-architecture-before-hotspots)
- [Phase 7 — Establish a baseline](#phase-7--establish-a-baseline)
- [Phase 8 — Attribute observed cost](#phase-8--attribute-observed-cost)
- [Phase 9 — Reconcile model and measurement](#phase-9--reconcile-model-and-measurement)
- [Phase 10 — Choose the highest-leverage intervention](#phase-10--choose-the-highest-leverage-intervention)
- [Phase 11 — Preserve a correctness bridge](#phase-11--preserve-a-correctness-bridge)
- [Phase 12 — Implement the smallest durable change](#phase-12--implement-the-smallest-durable-change)
- [Phase 13 — Verify correctness](#phase-13--verify-correctness)
- [Phase 14 — Re-benchmark](#phase-14--re-benchmark)
- [Phase 15 — Explain the mechanism](#phase-15--explain-the-mechanism)
- [Phase 16 — Review the new optimization surface](#phase-16--review-the-new-optimization-surface)
- [Critical Regions Without Mythology](#critical-regions-without-mythology)
- [Performance tests](#performance-tests)
- [Profiling Discipline](#profiling-discipline)
- [Benchmark Discipline](#benchmark-discipline)
- [Low-Level Inspection](#low-level-inspection)
<!-- toc:end -->

Use this loop for performance-sensitive engineering.

## Phase 0 — Refuse slogans

Translate any broad principle into a concrete claim.

Record:

```text
Problem:
Required effect:
Suspected cost:
Evidence:
Risk if ignored:
Risk if optimized:
Reversibility:
```

---

## Phase 1 — Define the contract

State:

```text
Performance objective:
Relevant workload:
Expected scale:
Latency target:
Throughput target:
Memory/resource target:
Correctness invariants:
Compatibility constraints:
Failure semantics:
Success criterion:
```

Do not optimize an undefined workload.

---

## Phase 2 — Understand the desired computation

Before reading every implementation detail, describe the minimal semantic job.

Ask:

- What input information is truly required?
- What output/state change is required?
- What ordering is required?
- What work is mathematically or physically unavoidable?

Write a simple conceptual kernel.

Example:

`input -> filter -> transform -> aggregate -> output`

Then compare implementation structure to this kernel.

Large gaps indicate accidental work or unnecessary architecture.

---

## Phase 3 — Understand the current system

Inspect:

- implementation;
- call graph;
- data flow;
- control flow;
- ownership;
- service boundaries;
- storage access;
- network requests;
- synchronization;
- tests;
- existing benchmarks;
- production metrics;
- profiles/traces if available.

Do not edit before identifying where authoritative behavior lives.

---

## Phase 4 — State invariants

Write the important truths the current system must preserve.

For optimization work, include resource-related invariants when they matter.

Examples:

- no extra network requests after warmup;
- at most one allocation per batch;
- buffer never grows beyond N;
- output order remains stable;
- cache contents correspond to version V;
- no lock held across remote I/O.

These make optimizations reviewable.

---

## Phase 5 — Build a rough lower-bound model

Estimate the minimum plausible cost.

Depending on the system, consider:

- operation count;
- algorithmic lower bound;
- bytes that must move;
- memory bandwidth;
- CPU throughput;
- disk/storage latency;
- network RTT;
- database round trips;
- dependency depth;
- available parallelism.

Exact prediction is unnecessary.

Classify the current design as roughly:

- near plausible;
- moderately wasteful;
- orders of magnitude away.

If the architecture requires 100 sequential remote calls, no CPU profiler is needed to know where to start.

---

## Phase 6 — Inspect architecture before hotspots

Map the critical operation as a dependency/data-flow graph.

Identify:

- serial request chains;
- false dependencies;
- unnecessary service boundaries;
- repeated queries;
- N+1 behavior;
- repeated parsing;
- repeated serialization;
- repeated allocation;
- repeated derivation;
- global locks;
- unnecessary copies;
- hidden I/O;
- abstraction boundaries preventing batching.

Ask:

> Could a local optimization fix this, or is the system slow by construction?

Surface architectural performance debt before polishing local code.

---

## Phase 7 — Establish a baseline

Benchmark before changing behavior.

Record:

- exact workload/input;
- input size/distribution;
- environment;
- hardware;
- build mode;
- compiler/runtime version where relevant;
- benchmark command;
- warmup;
- sample count;
- median;
- tail percentiles when relevant;
- throughput;
- CPU time;
- wall time;
- memory/resource use;
- variance/noise.

Prefer realistic representative workloads.

Use microbenchmarks only to isolate a specific mechanism.

---

## Phase 8 — Attribute observed cost

Now profile.

Choose the tool that answers the current question.

### CPU

Use:

- sampling profiler;
- flame graph;
- hardware counters;
- compiler optimization report;
- generated assembly when needed.

Ask:

- where are cycles spent?
- are stalls compute, memory, branch, or synchronization related?
- is the code executed as often as expected?

### Memory

Use:

- allocation profiler;
- heap profiler;
- lifetime analysis;
- GC metrics;
- RSS/working-set metrics.

Ask:

- who allocates?
- how often?
- how large?
- how long does it live?
- what causes retention?

### Database

Use:

- query count;
- query plan;
- rows scanned;
- index usage;
- lock/wait information;
- round-trip timing.

Ask:

- is the problem query shape, query count, data volume, or contention?

### Distributed systems

Use:

- traces;
- request waterfalls;
- queue metrics;
- RPC counts;
- fan-out;
- retry counts.

Ask:

- what is on the critical path?
- what is waiting?
- what can overlap?

### Frontend/UI

Use:

- frame timing;
- layout/paint profiling;
- network waterfall;
- bundle/parse cost;
- long-task traces;
- interaction latency.

Ask:

- which work blocks the user-visible result?

Do not collect metrics without a question.

---

## Phase 9 — Reconcile model and measurement

Compare:

```text
Expected dominant cost:
Observed dominant cost:
```

If they match, proceed.

If they differ, investigate:

- hidden work;
- incorrect assumptions;
- workload mismatch;
- instrumentation error;
- caching;
- JIT/runtime behavior;
- contention;
- queueing;
- branch/data skew;
- compiler transformation.

Unexpected profiles are information.

Do not immediately dismiss either the model or the measurement.

---

## Phase 10 — Choose the highest-leverage intervention

Prefer improvements in roughly this order when applicable:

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

---

## Phase 11 — Preserve a correctness bridge

For a complex optimization, maintain an obvious relationship between old and new behavior.

Useful techniques:

- keep a simple reference implementation in tests;
- differential-test optimized vs reference paths;
- assert invariants at boundaries;
- use property tests;
- compare numerical error explicitly;
- preserve old implementation behind a temporary verification flag;
- isolate the optimized kernel.

The more specialized the implementation becomes, the stronger the correctness bridge should be.

---

## Phase 12 — Implement the smallest durable change

While editing:

- preserve semantics;
- make data flow obvious;
- avoid unrelated cleanup;
- keep expensive operations visible;
- avoid speculative frameworks;
- isolate specialized paths;
- document non-obvious invariants;
- document why the chosen trade is valid;
- preserve observability.

Prefer code that communicates why it is efficient.

---

## Phase 13 — Verify correctness

Run relevant:

- unit tests;
- regression tests;
- integration tests;
- property tests;
- type/static analysis;
- numerical comparisons;
- concurrency tests;
- differential tests.

Performance changes frequently reveal hidden assumptions.

Make those assumptions explicit.

---

## Phase 14 — Re-benchmark

Compare the same workload against baseline.

Report:

```text
Baseline:
New result:
Absolute difference:
Relative difference:
Variance/noise:
CPU change:
Memory change:
I/O change:
Tail-latency change:
Tradeoffs:
```

Do not call a result an improvement if it is inside measurement noise.

Do not hide a regression in another resource.

---

## Phase 15 — Explain the mechanism

A strong optimization report explains why the result changed.

Examples:

- one network round trip instead of twelve;
- one scan instead of N scans;
- O(n log n) instead of O(n²);
- 400 MB less copying;
- one allocation per batch instead of per element;
- derived state maintained once instead of recomputed repeatedly;
- independent requests issued concurrently;
- contiguous traversal replacing pointer chasing;
- setup moved out of a repeated loop;
- work removed from the serial critical path.

Avoid:

> The optimized version is faster.

State the causal mechanism.

---

## Phase 16 — Review the new optimization surface

After a successful change, ask:

- What is now the bottleneck?
- Did the critical path move?
- Did memory use rise?
- Did tail latency change?
- Did concurrency expose contention?
- Did complexity increase enough to require documentation?
- Is another optimization actually necessary?

Stop when the requirement is satisfied and further complexity is not justified.

---

## Critical Regions Without Mythology

Do not assume a universal "80/20", "90/10", or "3%/97%" distribution.

Runtime concentration is empirical and workload-dependent.

A program may have:

- one dominant inner loop;
- many medium-cost regions;
- distributed I/O waits;
- a critical serial chain;
- load-dependent bottlenecks;
- hot paths that differ by user or input.

Therefore:

- measure the actual distribution;
- rank cost by contribution;
- report cumulative cost;
- verify across representative scenarios.

The number "3%" is not a law of nature.

The deeper principle is:

> Spend optimization complexity where it buys meaningful system-level improvement.

### Use Amdahl's law before local tuning

If a region consumes fraction `p` of total time and you make it `s` times faster, the maximum overall speedup is:

`1 / ((1 - p) + p / s)`

Example:

If a region is 10% of runtime and you make it infinitely fast, the whole program can improve by at most about 11%.

This prevents impressive local benchmark results from being mistaken for meaningful end-to-end improvement.

### Hotness is workload-relative

Always ask:

> Hot for which workload?

Use:

- production-like input sizes;
- realistic distributions;
- realistic concurrency;
- realistic cache state;
- realistic dependency latency.

A microbenchmark proves a local mechanism.

It does not automatically prove end-to-end importance.

---

## Performance tests

Benchmarks prove performance claims only for their specified workload and environment.

Treat benchmark definitions as part of the performance contract.

Keep important benchmarks reproducible.

---

## Profiling Discipline

### Profiles are conditional evidence

A profile is evidence about:

- this program version;
- this environment;
- this workload;
- this time interval.

Do not generalize beyond that without justification.

### Frequency is not cost

A frequently executed statement may be cheap.

An infrequent statement may trigger:

- I/O;
- page faults;
- allocation;
- synchronization;
- expensive library work.

Measure the resource of interest, not only execution counts.

### Inclusive versus exclusive cost

Distinguish:

- cost directly in a function;
- cost caused by callees;
- cost on the request critical path.

A wrapper with high inclusive cost may not itself need optimization.

### Sampling versus instrumentation

Prefer sampling when low overhead and broad attribution matter.

Use instrumentation/counters when exact event counts matter.

Know that measurement can perturb the system.

### Representative profiles

When workload classes differ, profile more than one.

Examples:

- small and large inputs;
- cold and warm cache;
- low and peak concurrency;
- common and pathological data distributions.

---

## Benchmark Discipline

### Benchmark the right layer

Use:

- end-to-end benchmarks for user-visible outcomes;
- subsystem benchmarks for architectural changes;
- microbenchmarks for isolated mechanisms.

A microbenchmark cannot prove an end-to-end win without a contribution model.

### Control the environment

Where relevant, control or record:

- CPU governor/frequency;
- background load;
- thermal state;
- build configuration;
- compiler flags;
- runtime/JIT warmup;
- cache state;
- network conditions;
- database state.

### Report distributions

For latency, prefer:

- median;
- p95;
- p99;
- maximum when meaningful.

Average alone can hide tail regressions.

### Avoid benchmark theater

Do not:

- cherry-pick best runs;
- change workloads between before/after;
- compare debug and release builds;
- ignore warmup;
- report only percentages;
- hide absolute values;
- omit variance;
- benchmark an unrealistic input because it flatters the change.

---

## Low-Level Inspection

Follow the problem downward only as far as needed to explain the observed behavior.

### Compiled CPU paths

Inspect generated assembly or compiler reports when:

- instruction count matters;
- vectorization is expected;
- unexpected branches appear;
- loads/stores dominate;
- compiler optimization is uncertain;
- an abstraction is suspected to generate expensive code.

Do not inspect assembly for prestige.

Inspect it to answer a concrete question.

### Managed runtimes

Inspect:

- allocation;
- GC;
- JIT compilation;
- deoptimization;
- boxing;
- runtime dispatch.

### Databases

Inspect:

- execution plans;
- indexes;
- cardinality estimates;
- rows scanned;
- sort/hash operations;
- lock waits.

### Distributed systems

Inspect:

- trace waterfalls;
- retries;
- fan-out;
- queues;
- timeout chains;
- serialized awaits.

### GPU

Inspect:

- transfer volume;
- occupancy;
- launch overhead;
- synchronization;
- memory access;
- arithmetic intensity.

The principle is always the same:

> Follow the computation until the cost has a causal explanation.
