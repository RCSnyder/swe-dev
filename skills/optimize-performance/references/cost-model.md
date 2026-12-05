# Cost Model

<!-- toc:start -->
## Contents

- [Foundational Model](#foundational-model)
- [Performance Model](#performance-model)
- [Program Families and Future Change](#program-families-and-future-change)
- [Space-Time Tradeoffs](#space-time-tradeoffs)
- [Mechanical Sympathy Beyond Big-O](#mechanical-sympathy-beyond-big-o)
- [Arithmetic Intensity and the Roofline Intuition](#arithmetic-intensity-and-the-roofline-intuition)
- [Concurrency Is a Resource Conversion](#concurrency-is-a-resource-conversion)
- [Headroom and Saturation](#headroom-and-saturation)
<!-- toc:end -->

## Foundational Model

### The program is not the computation

Source code is a static description.

The actual subject is the dynamic computation it evokes:

- which operations execute;
- in what order;
- how often;
- on what data;
- with what dependencies;
- with what resource costs;
- while maintaining what truths.

Whenever you claim that code is:

- correct;
- fast;
- memory-efficient;
- scalable;
- concurrent;
- deterministic;

you are making a claim about possible executions, not merely about the appearance of the source text.

Therefore:

- review dynamic behavior, not syntax alone;
- keep control flow mappable to execution;
- keep expensive work visible;
- keep invariants explicit;
- keep state transitions understandable;
- do not confuse elegant source structure with efficient computation.

### Optimization selects among equivalent computations

A performance change should be understood as choosing another member of a family of implementations that preserve the required external effect while changing resource usage.

Typical exchanges include:

- computation for storage;
- storage for computation;
- latency for throughput;
- memory for locality;
- preprocessing for query speed;
- precision for speed, only when permitted;
- duplicated state for fewer round trips;
- batching for higher latency per item but lower total overhead;
- specialized code for lower generality.

The engineering task is not merely to make something faster.

It is to preserve the contract while deliberately changing the resource trade.

---

## Performance Model

For significant work, build a model across the dimensions below.

### Required effect

State what the user or caller actually needs.

Separate the externally required effect from incidental implementation work.

Ask:

- What output must exist?
- What state must change?
- What guarantees must hold?
- What information is truly required to compute the result?

This helps distinguish necessary work from accidental work.

### Work

Count meaningful units:

- iterations;
- comparisons;
- hashes;
- parses;
- encodes/decodes;
- allocations;
- syscalls;
- queries;
- RPCs;
- rows scanned;
- objects visited;
- pixels processed;
- tasks scheduled;
- lock acquisitions.

Prefer counts before percentages.

"12 requests" is more actionable than "network seems slow."

### Algorithmic growth

For input size `n`, identify:

- time complexity;
- space complexity;
- expected-case behavior;
- worst realistic case;
- skew sensitivity.

Do not stop at Big-O.

Constants, memory access, vectorization, and I/O often dominate at practical sizes.

But do not micro-optimize constants while ignoring a poor growth rate.

### Data movement

Estimate:

- bytes read;
- bytes written;
- bytes copied;
- bytes serialized;
- bytes transferred over the network;
- bytes moved through caches;
- rows or pages fetched from storage.

Ask:

> Is the system doing more work, or merely moving more data than necessary?

On modern machines, moving data is frequently more expensive than arithmetic on data already present.

### Dependency depth

Represent important work as a dependency graph.

Find the longest required serial chain.

For every edge:

> Must B actually wait for A?

Look for:

- false dependencies;
- request waterfalls;
- sequential awaits;
- lock chains;
- producer/consumer stalls;
- repeated barriers.

Latency is constrained by serial dependency depth even when abundant parallel resources exist.

### Parallel fraction

When parallelizing, distinguish:

- work that can run concurrently;
- work that must remain serial;
- overhead introduced by coordination.

Use Amdahl-style reasoning:

If fraction `p` can be improved by factor `s`, ideal total speedup is bounded by:

`1 / ((1 - p) + p / s)`

Consequences:

- optimizing a tiny fraction cannot create a huge total speedup;
- infinite speedup of the parallel part still leaves the serial fraction;
- coordination overhead makes reality worse than the ideal bound.

Use the equation as a sanity check, not a prediction oracle.

### Latency versus throughput

Do not conflate them.

A change may:

- increase throughput but worsen per-request latency;
- reduce median latency while worsening tail latency;
- improve single-thread speed but reduce total system throughput;
- increase utilization while reducing headroom.

State which metric matters.

### Queueing and saturation

At high utilization, small increases in service time can produce large increases in waiting time.

Inspect:

- CPU saturation;
- connection pool saturation;
- thread pool saturation;
- disk queue depth;
- event-loop stalls;
- rate limits;
- downstream capacity.

A system can be slow because it is waiting, not because its code is computationally expensive.

### Memory

Consider:

- total footprint;
- working set;
- allocation rate;
- object lifetime;
- fragmentation;
- garbage collection;
- locality;
- indirection;
- cache lines touched;
- temporary buffers;
- duplication.

Do not treat memory use as a single scalar.

An extra 100 MB of contiguous read-mostly data and an extra 100 MB of tiny short-lived allocations can have very different effects.

### I/O

Count:

- syscalls;
- reads/writes;
- random versus sequential access;
- request sizes;
- fsyncs;
- network handshakes;
- query round trips;
- serialization boundaries.

Batching often beats local computation tuning because fixed I/O overheads are large.

---

## Program Families and Future Change

Do not regard the current implementation as the only possible program.

For important components, mentally maintain a family of equivalent alternatives.

Examples:

- recompute vs cache;
- array-of-structures vs structure-of-arrays;
- per-item call vs batch call;
- eager vs lazy;
- synchronous vs pipelined;
- generic vs specialized;
- interpreted vs compiled;
- normalized vs denormalized storage;
- single-pass vs multi-pass;
- local compute vs remote compute.

Ask:

- Which decisions are stable?
- Which are likely to change?
- Can the current structure accommodate another family member without replacing everything?

Good structure supports both correctness and adaptation.

### Optimization as family selection

When performance becomes inadequate:

1. identify the resource that is unsatisfactory;
2. identify equivalent program variants;
3. choose a variant that changes the relevant resource trade;
4. preserve the external contract;
5. verify equivalence;
6. measure the new resource profile.

This is more disciplined than opportunistic tweaking.

---

## Space-Time Tradeoffs

Trading storage for computation is one of the oldest and most general performance transformations.

### Cached derived state

Suppose the system repeatedly needs:

`derived = F(source)`

Two basic implementations exist.

### Recompute

Store only `source`.

Compute `F(source)` on demand.

Benefits:

- minimal duplicated state;
- simple consistency;
- lower memory use.

Costs:

- repeated computation.

### Maintain derived state

Store both `source` and `derived`.

Maintain the invariant:

`derived == F(source)`

Benefits:

- cheap reads.

Costs:

- more memory;
- more expensive writes;
- more correctness burden.

### Lazy cache

Store:

- `source`;
- `derived`;
- validity/version metadata.

Invalidate on source mutation and recompute on demand.

This is a refinement of the same invariant.

The principle appears everywhere:

- memoization;
- materialized views;
- database indexes;
- denormalized fields;
- precomputed lookup tables;
- cached serialization;
- incremental builds;
- dependency graphs.

Do not say "add a cache" without stating:

- the maintained invariant;
- invalidation rule;
- ownership;
- memory bound;
- concurrency behavior;
- expected read/write ratio.

---

## Mechanical Sympathy Beyond Big-O

Big-O describes growth.

It does not tell you the time scale of an operation.

Two `O(n)` implementations can differ enormously when one performs:

- contiguous memory reads;

and the other performs:

- random SSD reads;
- remote RPCs;
- pointer chasing;
- synchronization.

Therefore analyze both:

`algorithmic_count × cost_per_operation`

For an operation family:

`total_cost ~= operation_count × base_rate`

Examples:

`random_reads × latency/read`

`bytes_scanned / sequential_bandwidth`

`RPC_count × RTT`

`objects × allocation_cost`

This connects algorithmic reasoning to actual hardware.

---

## Arithmetic Intensity and the Roofline Intuition

For compute-heavy kernels, distinguish compute-bound from bandwidth-bound behavior.

Define arithmetic intensity approximately as:

`useful_operations / bytes_moved`

A simplified machine bound is:

`attainable_compute_rate <= min(peak_compute_rate, memory_bandwidth × arithmetic_intensity)`

If arithmetic intensity is low, the kernel is likely constrained by data movement.

If arithmetic intensity is high, compute throughput may dominate.

Operational implications:

When bandwidth-bound, investigate:

- locality;
- reuse;
- layout;
- unnecessary loads/stores;
- copies;
- compression;
- fusion.

When compute-bound, investigate:

- vectorization;
- instruction efficiency;
- parallelism;
- algorithmic operation count.

Do not optimize arithmetic while waiting on memory.

Do not rearrange memory while execution units are the actual bound.

Use measurement to validate the classification.

---

## Concurrency Is a Resource Conversion

Concurrency converts waiting time into required in-flight state.

From Little's Law:

`concurrency ~= throughput × latency`

This means reducing latency can reduce required:

- connections;
- threads/tasks;
- buffers;
- queued work;
- memory.

Likewise, increasing throughput at fixed latency requires more concurrency.

Concurrency is not free.

It consumes:

- memory;
- sockets;
- descriptors;
- scheduler capacity;
- queue slots;
- downstream concurrency;
- database connections.

Model those costs before solving latency with more parallelism.

---

## Headroom and Saturation

Do not design nominal capacity at 100% sustained utilization.

Near saturation:

- queues grow;
- tail latency rises;
- retries amplify load;
- small disturbances become incidents.

Napkin models should therefore distinguish:

```text
Theoretical maximum:
Expected sustained load:
Peak load:
Target operating utilization:
```

A machine that can theoretically perform 100k requests/s is not necessarily a healthy 100k requests/s production machine.

Provision headroom according to:

- burstiness;
- autoscaling delay;
- failure tolerance;
- latency SLO;
- workload variance;
- dependency variance.
