# Napkin Math and First-Principles Capacity Estimation

<!-- toc:start -->
## Contents

- [The Estimation Standard](#the-estimation-standard)
- [Order-of-Magnitude First](#order-of-magnitude-first)
- [Fermi Decomposition](#fermi-decomposition)
- [Dimensional Analysis](#dimensional-analysis)
- [Base Rates](#base-rates)
- [Maintain a Project Base-Rate Sheet](#maintain-a-project-base-rate-sheet)
- [Bound the Estimate](#bound-the-estimate)
- [Dominant-Term Reasoning](#dominant-term-reasoning)
- [Sensitivity Analysis](#sensitivity-analysis)
- [Feasibility Bands](#feasibility-bands)
- [Go Wide Before Going Deep](#go-wide-before-going-deep)
- [Estimate, Then Calibrate](#estimate-then-calibrate)
<!-- toc:end -->

Use napkin math before expensive implementation work and before interpreting benchmark results.

The goal is not precision.

The goal is to answer questions such as:

- Is this design physically plausible?
- Which resource should dominate?
- Which term is too large to ignore?
- Are two designs in the same performance class or separated by an order of magnitude?
- How much concurrency is required?
- How much memory, storage, bandwidth, or CPU should this workload consume?
- Is the measured result close to a plausible machine bound or surprisingly far away?

A useful estimate often needs only the correct exponent.

If the design target is 10 ms and the first-principles estimate is 10 seconds, do not spend a week refining the benchmark.

If two candidates estimate to 8 ms and 11 ms, the estimate is not decisive. Measure.

---

## The Estimation Standard

For important performance decisions, create a small model with:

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
Largest uncertainty:
Decision:
```

Prefer a useful rough calculation now over a precise calculation after the architecture is locked in.

---

## Order-of-Magnitude First

Start with powers of ten and one significant digit.

Examples:

- 87,000 requests/s -> `~1e5 requests/s`
- 1.7 KiB/event -> `~2 KiB/event`
- 43 ms -> `~4e-2 s`
- 850 MiB/s -> `~1 GiB/s`

Do not preserve fake precision in uncertain inputs.

The purpose of rounding is to make mental composition easy.

Refine only when the decision depends on the refinement.

### Precision ladder

Use this sequence:

1. exponent;
2. one significant digit;
3. conservative range;
4. measured calibration;
5. high-precision benchmark only when necessary.

If the decision is unchanged at step 2, stop.

---

## Fermi Decomposition

When a quantity is unknown, decompose it into quantities that are easier to estimate.

Example:

`daily_log_bytes`

can become:

`requests/day × log_events/request × bytes/log_event`

and:

`requests/day = requests/second × seconds/day`

Therefore:

`daily_log_bytes = RPS × 86,400 s/day × events/request × bytes/event`

A difficult question becomes multiplication of understandable terms.

### Decomposition rules

Prefer factors that are:

- measurable independently;
- familiar;
- stable enough to estimate;
- attached to explicit units.

If one factor is uncertain, bound it.

For example:

`payload = 1–4 KiB`

Do not hide uncertainty by choosing an unjustified exact number.

---

## Dimensional Analysis

Carry units through calculations.

Units are a lightweight type system for estimates.

Example:

`100,000 requests/s × 2 KiB/request`

gives:

`200,000 KiB/s`

which is approximately:

`200 MiB/s`

If the units do not cancel to the quantity you are trying to estimate, the equation is wrong.

### Required discipline

Write:

`RPS × bytes/request = bytes/s`

not:

`100000 × 2048 = 204800000`

The first form exposes the model.

The second exposes only arithmetic.

### Common unit errors

Watch for:

- bits vs bytes;
- MB vs MiB;
- seconds vs milliseconds;
- requests vs operations;
- logical bytes vs replicated physical bytes;
- compressed vs uncompressed bytes;
- payload bytes vs protocol bytes;
- CPU time vs wall time;
- per-core vs whole-machine throughput.

---

## Base Rates

Build intuition around a small set of memorable rates.

Base rates should be:

- rounded;
- easy to compose mentally;
- periodically revalidated;
- treated as scale references, not immutable constants.

A project with meaningful performance requirements should maintain environment-specific rates for:

- sequential memory bandwidth;
- random memory latency;
- hashing;
- serialization/deserialization;
- compression/decompression;
- syscall cost;
- sequential storage throughput;
- random storage latency;
- local network RTT/throughput;
- same-zone and same-region network RTT/throughput;
- cross-region RTT/throughput;
- database/cache round trips;
- blob/object storage latency and throughput;
- application-specific RPCs and queries.

### Contemporary scale reference

As of the 2026 measurements in `sirupsen/napkin-math`, useful rounded scales include approximately:

- sequential memory, single thread: `~20 GiB/s`;
- sequential memory, threaded: `~200 GiB/s`;
- random 64-byte memory access: `~20 ns`;
- non-cryptographic hashing: `~5 GiB/s`;
- fast serialization: `~1 GiB/s`;
- ordinary serialization: `~100 MiB/s`;
- syscall: `~300 ns`;
- sequential SSD read: `~8 GiB/s`;
- random 8 KiB SSD read: `~100 us`;
- compression: `~500 MiB/s`;
- decompression: `~1 GiB/s`;
- same-region network: order `~250 us` RTT and `~2 GiB/s`;
- simple database/cache query: order `~500 us`;
- single-stream blob GET: order `~80 ms` setup/latency and `~100 MiB/s`;
- inter-region network: tens to hundreds of milliseconds of RTT.

These are memorization-scale estimates.

They vary by:

- hardware;
- provider;
- topology;
- runtime;
- kernel;
- protocol;
- payload;
- concurrency;
- implementation.

When a decision is close, benchmark the actual environment.

When a decision differs by 10–100x, the approximate scale is often enough to eliminate a design.

---

## Maintain a Project Base-Rate Sheet

For performance-sensitive repositories, consider maintaining a small file such as:

`docs/performance/base-rates.md`

Record:

```text
Operation:
Measured latency:
Measured throughput:
Machine/environment:
Date:
Benchmark command:
Representative payload:
Notes:
```

Include application-specific facts such as:

- normal RPS;
- peak RPS;
- typical request size;
- p50/p95 object size;
- average queries/request;
- average RPCs/request;
- average rows scanned;
- cache hit rate;
- log bytes/request;
- working-set size.

The most useful senior-engineer intuition is often a compact internal model of the application's base rates.

Make that model explicit and reproducible.

---

## Bound the Estimate

Never rely on one fragile point estimate for important design decisions.

Use:

```text
Low:
Expected:
High:
```

or:

```text
Optimistic:
Nominal:
Conservative:
```

Choose ranges for uncertain factors.

Example:

Payload:
`1–4 KiB`

Peak RPS:
`50k–100k`

Compression:
`2–4x`

Then calculate plausible extremes.

### Do not stack optimism

A design that works only if:

- traffic is low;
- payload is small;
- compression is excellent;
- cache hit rate is high;
- network is unusually fast;

is not robust.

Evaluate at least one conservative combination.

---

## Dominant-Term Reasoning

After composing an estimate, compare the terms.

If one term is 10x larger than all others, it usually deserves attention first.

Example:

Memory copy:
`5 ms`

SSD write:
`20 ms`

Cross-region network:
`600 s`

The memory-copy estimate does not need refinement.

The network term decides feasibility.

This is one of the main powers of napkin math:

It tells you what not to spend time measuring yet.

---

## Sensitivity Analysis

Ask which assumptions can change the decision.

For each uncertain parameter:

- vary it by 2x;
- vary it by 10x when plausible;
- recompute.

If changing a parameter barely changes the answer, stop debating it.

If changing one assumption flips the decision, measure that assumption first.

### Sensitivity heuristic

Prioritize uncertainty that is both:

- large;
- decision-sensitive.

Ignore uncertainty that cannot alter the conclusion.

---

## Feasibility Bands

Use rough bands to choose the next action.

### More than 10x inside target

Example:

Target:
`1 s`

Estimate:
`50 ms`

Action:

- architecture is plausibly safe;
- retain headroom;
- benchmark representative implementation later.

### Within roughly 2–5x

Example:

Target:
`100 ms`

Estimate:
`60 ms`

Action:

- estimate is not decisive;
- prototype or benchmark early;
- inspect variance and tail behavior.

### More than 10x outside target

Example:

Target:
`100 ms`

Estimate:
`5 s`

Action:

- reject or redesign;
- do not rely on micro-optimization;
- identify which term must structurally change.

These are heuristics, not mathematical laws.

---

## Go Wide Before Going Deep

When several architectures are plausible:

1. sketch each candidate;
2. estimate major resource terms;
3. calculate order-of-magnitude latency/capacity/cost;
4. eliminate clearly dominated designs;
5. prototype the survivors;
6. benchmark only where the decision remains uncertain.

This reduces attachment to the first implementation.

It also helps reveal designs outside the current abstraction layer.

Order-of-magnitude improvements often require changing:

- data representation;
- service boundary;
- storage model;
- batching strategy;
- ownership;
- precomputation;
- replication;
- protocol;
- layer of computation.

Do not assume the best solution lives inside the current abstraction.

---

## Estimate, Then Calibrate

Napkin math is strongest as a feedback loop.

1. estimate;
2. implement or benchmark;
3. compare measured vs expected;
4. explain the difference;
5. update your base rates;
6. improve future estimates.

A mismatch is valuable.

If the estimate says `100 us` and measurement says `10 ms`, ask why.

Possible explanations:

- hidden copies;
- extra round trips;
- debug build;
- allocator behavior;
- protocol overhead;
- contention;
- queueing;
- runtime/JIT;
- poor access pattern;
- environment mismatch.

Do not merely replace the estimate with the measurement.

Learn the missing mechanism.
