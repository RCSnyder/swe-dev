# Performance, Observability, And Testing

<!-- toc:start -->
## Contents

- [Performance And Latency](#performance-and-latency)
- [Observability And Auditability](#observability-and-auditability)
- [Testing And Verification](#testing-and-verification)
<!-- toc:end -->

Audit detail for latency budgets and hot paths, observability and auditability, and testing and verification. Answer every "Ask:" list from evidence you inspect; record anything unresolved under Evidence Missing or Questions I Would Ask The Owner.

## Performance And Latency

### Performance Review Starts With A Budget

Ask:

- What is the latency SLO?
- Is the budget p50, p95, p99, or max?
- What is the throughput target?
- What is the burst target?
- What is the concurrency target?
- What is the degradation behavior?
- What work is in the hot path?

### Latency Budget Template

```text
| Component | Budget | Observed p50 | Observed p95 | Observed p99 | Notes |
|---|---:|---:|---:|---:|---|
| Request parsing | 1ms | | | | |
| Policy lookup | 2ms | | | | precomputed |
| Rule evaluation | 3ms | | | | no IO |
| State transition write | 8ms | | | | single DB tx |
| Audit enqueue | 2ms | | | | outbox |
```

### Hot Path Questions

Ask:

- Does this allocate heavily?
- Does this parse config per request?
- Does this use reflection per request?
- Does this perform IO inside rule evaluation?
- Does this lock globally?
- Does this scan unbounded collections?
- Does this use unbounded recursion?
- Does this depend on wall-clock time?
- Does this log synchronously?
- Does this emit high-cardinality metrics?
- Does this block on audit sinks?
- Does this call external services?

### Performance Green Flags

- hot path is small and explicit
- policies/configs are precomputed
- extension lookup is O(1) or bounded
- IO is explicit and minimized
- timeouts are enforced
- allocations are measured
- p99 is monitored
- load tests cover realistic payloads
- degradation behavior is defined
- observability overhead is included in budget

### Performance Red Flags

- rule evaluation performs database calls
- plugin lookup scans every module per request without bounds
- reflection/dynamic dispatch is used in tight loops without measurement
- latency claims lack histograms
- no p99 data
- logs block request completion
- config is parsed on every request
- retry policy ignores latency budget
- locks span external calls
- unbounded queues hide overload until collapse

### Authoring-Time Abstraction Rule

Pay for abstraction before the request if possible.

Examples:

- compile rules
- validate config at deploy time
- pre-index modules
- precompute workflows
- generate code
- warm caches
- fail startup if configuration is invalid

---

## Observability And Auditability

### Observability Is For Operators

Ask:

- Can an operator tell what is happening now?
- Can an engineer tell why it happened later?
- Can a customer-support person explain a decision?
- Can a regulator/auditor verify the record?
- Can a replay prove the same outcome?

### Required Signals

For critical systems, look for:

- structured logs
- metrics
- traces
- audit events
- state transition history
- rule-decision explanations
- dependency health
- queue depth
- retry counts
- dead-letter counts
- reconciliation lag
- stuck workflow counts
- module/config version in telemetry
- correlation IDs
- idempotency keys in traces
- reason codes

### Audit Event Requirements

A material audit event should include:

- event ID
- entity ID
- actor
- actor type
- action
- previous state
- next state
- reason code
- rule/policy version
- input hash or reference
- timestamp
- business effective time
- processing time
- correlation ID
- request ID
- source system
- module version
- operator ticket when manual

### Decision Explanation

For policy/rule systems, a decision should answer:

- What decision was made?
- Which rules were evaluated?
- Which rules passed?
- Which rules failed?
- Which rule versions were active?
- What input facts were used?
- What facts were missing?
- Who or what initiated the decision?
- Can the same decision be reproduced later?

### Observability Red Flags

- only text logs
- no correlation IDs
- no rule/version information
- no way to inspect stuck workflows
- no dead-letter queue visibility
- no dependency-level dashboards
- alerts only on total service outage
- manual actions not audited
- config changes not audited
- support must ask the original author to explain outcomes

---

## Testing And Verification

### Test Strategy Must Match Criticality

The more consequential the system, the less acceptable it is to rely on example-based unit tests alone.

### Test Matrix

```text
| Test Type | Purpose | Required For | Evidence |
|---|---|---|---|
| Unit tests | local behavior | all systems | test suite |
| Contract tests | module/port behavior | plugin and adapter systems | shared fixtures |
| State-machine tests | transition correctness | stateful workflows | generated transition cases |
| Property-based tests | invariant preservation | ledgers, policies, workflows | invariant tests |
| Replay tests | historical reproducibility | audit/event systems | replay harness |
| Golden tests | stable expected decisions | rules/policies | fixtures by version |
| Migration tests | schema/data safety | long-lived data | old/new compatibility |
| Load tests | throughput/latency | performance-sensitive systems | p95/p99 reports |
| Soak tests | resource leaks/drift | always-on systems | long-run reports |
| Failure injection | recovery behavior | external side effects | chaos/fault tests |
| Differential tests | compare old vs new engine | rewrites/migrations | divergence reports |
```

### Property-Based Testing

Use for invariants such as:

- balance never negative unless overdraft allowed
- ledger remains balanced
- terminal state is immutable
- duplicate commands produce one side effect
- every accepted command emits audit
- every non-terminal workflow eventually has a next action
- invalid transition is rejected

### State-Machine Testing

Generate transition sequences and assert:

- invalid transitions fail
- valid transitions preserve invariants
- terminal states remain terminal
- retries do not duplicate side effects
- manual overrides are audited
- replay reaches same state

### Replay Testing

Critical for event/audit systems.

Ask:

- Can production-like historical events replay in test?
- Are decisions deterministic?
- Are old versions available?
- Are external dependencies mocked or snapshotted?
- Are divergences reported?
- Is replay part of release validation?

### Differential Testing

Use during rewrites or engine changes.

Example:

```text
Run old policy engine and new policy engine on the same corpus.
Compare decisions, reasons, latency, and side effects.
Gate rollout on acceptable divergence.
```

### Testing Red Flags

- no tests for failure paths
- no tests for duplicate messages
- no tests for out-of-order events
- no tests for migration rollback
- no performance tests despite latency claims
- mocks hide real dependency behavior
- tests assert implementation rather than invariants
- no historical cases
- no contract tests for modules
- no way to replay production incidents
