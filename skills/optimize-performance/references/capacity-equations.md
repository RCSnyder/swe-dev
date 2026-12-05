# Core Capacity Equations

<!-- toc:start -->
## Contents

- [Data rate](#data-rate)
- [Storage accumulation](#storage-accumulation)
- [CPU capacity](#cpu-capacity)
- [Memory capacity](#memory-capacity)
- [Fan-out](#fan-out)
- [Little's Law](#littles-law)
- [Fixed latency plus bandwidth](#fixed-latency-plus-bandwidth)
- [Bandwidth-delay product](#bandwidth-delay-product)
- [Serial stages](#serial-stages)
- [Parallel stages](#parallel-stages)
- [Pipeline throughput](#pipeline-throughput)
- [Batching](#batching)
- [Compression break-even](#compression-break-even)
- [Cache break-even](#cache-break-even)
- [Index break-even](#index-break-even)
- [Cost estimation](#cost-estimation)
<!-- toc:end -->

Memorize the forms below.

Do not memorize answers.

## Data rate

`bandwidth = event_rate × bytes/event`

Examples:

`requests/s × bytes/request = bytes/s`

`messages/s × bytes/message = bytes/s`

If an operation causes amplification:

`physical_bandwidth = logical_bandwidth × amplification_factor`

Amplification may come from:

- replication;
- indexes;
- protocol overhead;
- retries;
- fan-out;
- multiple copies;
- read-modify-write behavior.

---

## Storage accumulation

`storage = event_rate × bytes/event × duration`

For daily accumulation:

`bytes/day = events/s × bytes/event × 86,400`

For retention:

`retained_bytes = bytes/day × retention_days`

For replicated storage:

`physical_bytes = retained_bytes × replication_factor`

Add index or metadata amplification separately.

---

## CPU capacity

If average CPU time per request is known:

`cores_at_100_percent = requests/s × CPU_seconds/request`

Provisioned cores should include headroom:

`cores_required = cores_at_100_percent / target_utilization`

Example:

`20,000 requests/s × 200 us CPU/request`

`= 4 CPU-seconds/second`

`= ~4 fully utilized cores`

At a 60% target utilization:

`4 / 0.6 ~= 7 cores`

This is a capacity estimate, not a latency prediction.

---

## Memory capacity

For resident per-item state:

`memory = item_count × bytes/item`

Include:

- allocator overhead;
- object headers;
- indexes;
- pointers;
- fragmentation;
- duplicate representations;
- caches;
- replication.

If the estimate is sensitive to overhead, measure actual resident size.

---

## Fan-out

If every incoming request causes `f` downstream operations:

`downstream_ops/s = incoming_RPS × f`

If downstream payload is `b` bytes/op:

`downstream_bandwidth = incoming_RPS × f × b`

Retries multiply this further.

A local-looking code change can create system-wide load amplification.

---

## Little's Law

For a stable system:

`in_flight = throughput × latency`

Conventionally:

`L = λW`

where:

- `L` is average items in the system;
- `λ` is average arrival/throughput rate;
- `W` is average time in the system.

Software interpretation:

`concurrency ~= requests/s × seconds/request`

Example:

`10,000 requests/s × 100 ms`

`= 10,000 × 0.1`

`= ~1,000 requests in flight`

This gives immediate estimates for:

- connection requirements;
- task counts;
- queue occupancy;
- buffer requirements;
- concurrent RPCs.

### Inverse forms

`throughput ~= concurrency / latency`

`latency ~= in_flight / throughput`

These forms are extremely useful for sanity checks.

If one connection performs a request every 100 ms, one connection can complete only about 10 requests/s without pipelining.

To sustain 10,000 requests/s at that latency requires about 1,000 operations in flight somewhere.

---

## Fixed latency plus bandwidth

A useful transfer model is:

`time ~= fixed_latency + bytes / throughput`

For a request requiring `r` serialized round trips:

`time ~= r × RTT + bytes / bandwidth + compute`

This separates:

- startup/coordination cost;
- bulk transfer cost;
- local computation.

### Crossover size

The size where latency and transfer time are equal is:

`crossover_bytes = latency × bandwidth`

This is the same dimensional idea as a bandwidth-delay product.

Below the crossover size, fixed latency tends to dominate.

Above it, throughput tends to dominate.

---

## Bandwidth-delay product

For a path:

`BDP = bandwidth × RTT`

This is approximately the amount of data that must be in flight to fill the path.

If:

`bandwidth = 1 GiB/s`

and:

`RTT = 100 ms = 0.1 s`

then:

`BDP ~= 100 MiB`

A single serialized small request cannot saturate that path.

High-throughput transfers may require:

- large windows;
- pipelining;
- concurrent ranges;
- multiple requests;
- batching.

This explains why high bandwidth does not imply low latency and why concurrency can unlock throughput.

---

## Serial stages

For strictly serial stages:

`latency_total = latency_1 + latency_2 + ... + latency_n`

The critical path is additive.

Removing a stage can be more valuable than making every stage slightly faster.

---

## Parallel stages

For independent work launched together:

`latency_parallel ~= max(stage_latencies) + coordination_overhead`

not:

`sum(stage_latencies)`

Use this only when work is truly independent.

Parallel syntax does not remove real dependencies.

---

## Pipeline throughput

For an ideal steady-state pipeline:

`throughput <= min(stage_throughputs)`

The slowest stage limits steady-state flow.

Pipeline latency may still be approximately the sum of stage latencies.

Do not confuse high pipeline throughput with low per-item latency.

---

## Batching

Suppose `n` operations each pay fixed latency `L` and transfer time `S/B`.

Individually:

`T_individual ~= n × L + n × S/B`

As one batch:

`T_batch ~= L + n × S/B`

Potential fixed-cost saving:

`~(n - 1) × L`

Batching is powerful when fixed overhead dominates.

But batching can increase:

- queueing delay;
- memory use;
- tail latency;
- failure blast radius.

Model both sides.

---

## Compression break-even

For uncompressed size `S`, I/O bandwidth `B`, compression throughput `C_comp`, decompression throughput `C_decomp`, and compression ratio `r` where `r > 1`:

Without compression:

`T_plain ~= S / B`

With compression:

`T_compressed ~= S / C_comp + (S / r) / B + S / C_decomp`

Compression helps latency/throughput only when the reduced I/O cost exceeds compression/decompression cost.

On a slow network, compression may be an obvious win.

On very fast memory or local storage, compression may lose unless it also improves cache or working-set behavior.

Measure representative data because compression ratio is workload-dependent.

---

## Cache break-even

A cache is useful when expected saved work exceeds lookup, fill, invalidation, memory, and consistency cost.

A rough expected-time model:

`T_cached ~= hit_rate × T_hit + miss_rate × T_miss`

where:

`T_miss` includes cache lookup plus underlying work and fill.

Compare against:

`T_uncached`

Also model:

- memory footprint;
- invalidation;
- write amplification;
- stampedes;
- cold-start behavior.

Never evaluate a cache by hit rate alone.

---

## Index break-even

An index trades:

- storage;
- write cost;
- maintenance complexity;

for:

- lower read work;
- fewer bytes scanned;
- better lookup latency.

Approximate:

`read_savings_per_second = reads/s × work_saved/read`

`write_cost_per_second = writes/s × extra_work/write`

The index is operationally compelling when read savings dominate relevant costs and the memory/storage footprint is acceptable.

Still inspect actual query plans.

---

## Cost estimation

Translate resource rates into money only after translating the workload into resources.

Examples:

`storage_cost = physical_GB_month × price/GB_month`

`egress_cost = GB_egress × price/GB`

`compute_cost ~= instance_hours × price/hour`

For rough comparisons, the relative resource model is often more stable than provider pricing.

Pricing changes.

Bytes, CPU-seconds, and request counts are the deeper quantities.
