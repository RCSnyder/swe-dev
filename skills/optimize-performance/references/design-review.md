# Design Review

<!-- toc:start -->
## Contents

- [Structure is a reasoning aid](#structure-is-a-reasoning-aid)
- [Correctness-by-Construction](#correctness-by-construction)
- [Napkin Math as an Architectural Test](#napkin-math-as-an-architectural-test)
- [Architecture Review](#architecture-review)
- [Abstraction Discipline](#abstraction-discipline)
- [Clean-Code Discipline](#clean-code-discipline)
- [Testing and Proof Discipline](#testing-and-proof-discipline)
- [Anti-Patterns](#anti-patterns)
- [Review Heuristics](#review-heuristics)
<!-- toc:end -->

## Structure is a reasoning aid

Structure is valuable when it reduces the amount of state a human must hold in mind.

Good structure lets a maintainer reason locally about:

- what enters;
- what leaves;
- what remains invariant;
- what can happen next;
- what work is performed;
- what resources are consumed.

Abstraction is successful when it compresses reasoning without destroying information needed to make engineering decisions.

Abstraction that hides essential cost, state, failure, or ordering is not simplification. It is displaced complexity.

---

## Correctness-by-Construction

Performance work becomes safer when the code has explicit correctness structure.

### Start from invariants

For stateful logic, write down relations that must remain true.

Examples:

- `used <= capacity`
- `cached_value == f(source_state)` when cache is valid
- every request ID is unique among in-flight operations
- queue indices preserve FIFO order
- aggregate count equals sum of member counts
- sorted region remains sorted after insertion
- reference count equals number of owning references

Then design operations around preserving these relations.

### Prefer representations that make invalid states difficult

A representation is not neutral.

It determines:

- what is cheap;
- what is expensive;
- what is easy to prove;
- what can become inconsistent.

Choose state that makes the important operations and invariants direct.

Avoid state duplicated without a maintenance rule.

When duplicating state for performance, define the synchronization invariant explicitly.

### Refine one decision at a time

For non-trivial algorithms:

1. describe the desired effect at a high level;
2. choose one unresolved operation;
3. refine only that operation;
4. state what new invariant or representation it introduces;
5. preserve all earlier contracts;
6. repeat until executable.

This prevents accidental coupling between unrelated decisions.

It also keeps alternatives open longer.

### Separate what from how at each level

At each refinement boundary, be able to say:

- what this operation guarantees;
- how the current implementation achieves it.

If the two cannot be separated, the abstraction may be poorly chosen.

This is especially important in performance-sensitive code because the "how" may later change while the "what" must remain stable.

---

## Napkin Math as an Architectural Test

Before accepting a design, answer:

### CPU

- CPU-seconds/request?
- Expected RPS?
- Cores at 100%?
- Cores at target utilization?
- Is the work parallelizable?
- Is compute actually likely to dominate?

### Memory

- Items?
- Bytes/item?
- Working set?
- Replication?
- Temporary buffers?
- Allocation rate?
- Is the design bandwidth-bound or capacity-bound?

### Storage

- Bytes written/s?
- Bytes read/s?
- Random or sequential?
- fsync required?
- Write amplification?
- Retention?
- Replication?

### Network

- Calls/request?
- RTT per dependency?
- Serialized round trips?
- Bytes transferred?
- Same host/zone/region/continent?
- BDP?
- Required in-flight operations?

### Database

- Queries/request?
- Rows scanned/query?
- Index behavior?
- Result bytes?
- Connection concurrency?
- Lock/contention risk?

### Object storage

- Request count?
- First-byte latency?
- Object size?
- Single-stream throughput?
- Can ranges/multipart/concurrency be used?

### Cost

- CPU-hours?
- Stored bytes?
- Bytes transferred?
- Requests?
- Replication?
- Headroom?

If these cannot be estimated even roughly, the design is not yet understood well enough to make strong performance claims.

---

## Architecture Review

For proposed designs, answer these before approval.

### Computation

- What is the minimal semantic job?
- What work is unavoidable?
- What work is incidental to this design?
- Does the architecture mirror the computation or obscure it?

### Dependency structure

- What is the longest serial dependency chain?
- Which dependencies are real?
- Which are accidental?
- Which operations can overlap?
- Are remote operations unnecessarily sequential?

### Data

- What representation matches dominant operations?
- How much data moves?
- How many transformations occur?
- How many copies occur?
- Is data arranged for the way it is consumed?
- Does the abstraction hide access patterns?

### State

- What invariants connect duplicated or cached state?
- Who owns mutation?
- How is invalidation handled?
- Can inconsistent states be represented?

### Boundaries

For every:

- service;
- queue;
- database;
- RPC;
- module;
- abstraction layer;
- serialization format;

ask:

> What capability does this boundary buy, and what does it cost?

A boundary may buy:

- independent deployment;
- fault isolation;
- information hiding;
- replaceability;
- security;
- ownership clarity.

Its costs may include:

- latency;
- serialization;
- copying;
- versioning;
- retries;
- failure modes;
- loss of batching;
- loss of locality.

Do not add expensive boundaries by default.

### Modularity

A useful module hides a design decision likely to change.

Do not mechanically divide systems by chronological processing steps if that causes every likely change to touch many modules.

Good modularity reduces the blast radius of change.

Performance-sensitive design should especially hide replaceable implementation choices while exposing enough cost information for callers to make sound decisions.

### Scale

Estimate behavior at:

- current workload;
- 10x workload;
- worst realistic workload;
- peak concurrency;
- large input;
- skewed input.

Look for cliffs:

- quadratic growth;
- unbounded queues;
- lock contention;
- fan-out explosions;
- memory duplication;
- cache collapse;
- rate-limit saturation.

Do not demand infinite scalability.

Do identify where the design stops being valid.

---

## Abstraction Discipline

Abstraction is a tool for managing reasoning.

It is not automatically good or bad.

### A good abstraction

A good abstraction:

- has a clear semantic contract;
- hides a decision that may change;
- reduces the caller's reasoning burden;
- does not require callers to know irrelevant detail;
- preserves important cost visibility;
- does not prevent batching/specialization without reason;
- makes invariants easier to state.

### A dangerous abstraction

Be suspicious when an abstraction:

- makes remote calls look like local calls;
- makes allocation invisible in a hot path;
- hides repeated iteration;
- hides synchronization;
- destroys data locality;
- forces one-item-at-a-time processing;
- prevents callers from controlling lifetime;
- mixes policy with mechanism;
- adds indirection with no change-isolation benefit.

### Cost transparency

APIs need not expose implementation trivia.

They should expose enough semantic information that important costs are predictable.

Examples:

Prefer:

- `fetch_many(ids)` over forcing N calls to `fetch(id)`;
- explicit ownership/lifetime over invisible copying;
- iterators whose traversal complexity is documented;
- APIs that distinguish cached/local/remote behavior when that distinction matters.

The goal is not "zero abstraction."

The goal is abstraction that preserves engineering truth.

---

## Clean-Code Discipline

Readable code and performant code are not opposites.

Prefer:

- meaningful names;
- direct control flow;
- explicit state transitions;
- cohesive functions;
- explicit ownership;
- representations matching operations;
- comments explaining invariants and tradeoffs.

Reject "cleanliness" when it introduces:

- unnecessary polymorphism;
- needless allocation;
- hidden I/O;
- excessive indirection;
- fragmented data;
- repeated transformations;
- excessive service boundaries;
- generic machinery around one stable use case.

Do not remove useful abstractions merely because abstraction exists.

Judge whether each abstraction carries its weight.

---

## Testing and Proof Discipline

Testing and reasoning answer different questions.

### Reasoning

Use invariants, contracts, and refinement to answer:

- Why should this be correct for the whole class of allowed executions?
- Which conditions make the transformation valid?
- Which states are impossible?

### Testing

Use tests to answer:

- Did this implementation preserve behavior on exercised cases?
- Did a previously observed bug stay fixed?
- Does the optimized path agree with a reference path?
- Does integration behavior remain intact?

Tests can demonstrate failure.

Passing tests do not prove the absence of all failures.

For high-risk logic, improve both the reasoning structure and the test evidence.

---

## Anti-Patterns

### "Optimize later" architecture

Bad when today's decision creates:

- mandatory serialization;
- chatty protocols;
- rigid data layout;
- hidden ownership;
- impossible batching;
- distributed transactions;
- irreversible coupling.

Later optimization may then mean redesign, not tuning.

### Premature-optimization dismissal

Do not confuse:

- speculative micro-tuning;
with
- preserving efficient architecture.

Reject the first when unsupported.

Practice the second continuously.

### Profile-only engineering

Profiles locate observed cost.

They do not identify:

- unnecessary requirements;
- avoidable architecture;
- a better algorithm not present in the program;
- a missing batch API;
- a bad service boundary.

### Model-only engineering

Models identify expected cost.

They do not reveal:

- compiler/runtime surprises;
- workload skew;
- hidden contention;
- cache effects;
- unexpected library behavior;
- actual production hot paths.

### Cleverness without a contribution model

Do not optimize a local operation without estimating its contribution to the whole.

Use Amdahl-style bounds.

### Cache without invariant

A cache is duplicated state.

Without an invalidation/version rule, it is a correctness bug waiting to happen.

### Parallelism without dependency analysis

Adding threads/tasks does not remove serial dependencies.

It may add:

- synchronization;
- contention;
- scheduling overhead;
- memory pressure.

Parallelize independent work, not syntax.

### Abstraction worship

Patterns and abstractions are tools, not goals.

### Hardware worship

Do not tune cache lines while a needless remote request dominates.

### Unmeasured intuition

Intuition generates hypotheses.

Measurements decide observed effects.

### Measurement worship

Measurement without a model can optimize symptoms indefinitely.

Use theory to ask better questions.

### Irreversible specialization

Do not scatter hardware-specific or workload-specific assumptions throughout the codebase.

Isolate them behind a stable semantic boundary.

---

## Review Heuristics

Use these questions in code review.

### Computation

- What work does this change cause at runtime?
- Is all of that work necessary?
- How often does it happen?
- What grows with input size?

### Data

- What data moves?
- What is copied?
- What is allocated?
- What is retained?
- Does the layout match access patterns?

### Dependencies

- What must wait for what?
- Did this introduce a new serial dependency?
- Can independent work overlap?

### I/O

- Did query/RPC/syscall count change?
- Can this be batched?
- Is expensive work hidden behind an innocent-looking method?

### Correctness

- What invariant does this rely on?
- Does the optimization preserve it?
- Is duplicated state synchronized?

### Evidence

- What is measured?
- What is estimated?
- Is the benchmark representative?
- Does the claimed improvement matter end-to-end?

### Future change

- What likely adaptation became easier?
- What likely adaptation became harder?
- Did this close an optimization path?
