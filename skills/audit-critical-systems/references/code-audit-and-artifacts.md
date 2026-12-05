# Code Audit And Review Artifacts

<!-- toc:start -->
## Contents

- [Code-Level Audit](#code-level-audit)
- [Review Artifacts](#review-artifacts)
- [Principal Engineer Questions](#principal-engineer-questions)
<!-- toc:end -->

Code-level green and red flags with example patterns, review-artifact templates, and principal-engineer questions for the owner. Some templates here are alternate column sets; for the report, use the canonical set in [SKILL.md](../SKILL.md). Answer every "Ask:" list from evidence you inspect; record anything unresolved under Evidence Missing or Questions I Would Ask The Owner.

## Code-Level Audit

### Green Flags In Code

Look for:

- small interfaces
- domain names
- explicit state transitions
- typed inputs and outputs
- clear failure results
- idempotency keys
- append-only audit records
- versioned schemas
- deterministic rule evaluation
- documented extension examples
- contract tests
- property tests for state machines
- bounded plugin capabilities
- clear hot-path performance controls
- explicit time source
- explicit transaction boundaries
- explicit retry policies
- correlation IDs
- no hidden IO in pure-looking methods

### Red Flags In Code

Watch for:

- abstract base classes with lifecycle hooks nobody understands
- inheritance where composition would suffice
- stringly typed context maps
- global registries
- reflection-based magic
- hidden ordering dependencies
- exception swallowing
- unclear retries
- lack of idempotency
- unbounded plugin behavior
- mutable shared state
- no versioning
- no audit trail
- no explanation of decisions
- no tests around contracts
- no performance budgets
- external calls inside DB transactions
- silent fallback to unsafe defaults
- catch-all exception handlers
- business rules spread across adapters
- time calls scattered throughout code
- state represented by many booleans
- destructive updates to historical records
- no handling for unknown enum values
- unchecked config at startup

### Interface Design

Good interface:

```java
interface Rule<C> {
    RuleResult evaluate(C context, EvaluationContext evaluation);
}

record EvaluationContext(
    RuleSetVersion ruleSetVersion,
    Instant businessTime,
    CorrelationId correlationId
) {}
```

Bad interface:

```java
interface Processor {
    Object process(Map<String, Object> context);
}
```

The good interface makes time, version, and traceability explicit.

### Failure Return Types

Prefer explicit result types over exception-driven business flow.

Example:

```java
sealed interface StepResult<S> {
    record Completed<S>(S nextState) implements StepResult<S> {}
    record Rejected<S>(ReasonCode reason) implements StepResult<S> {}
    record RetryLater<S>(Duration delay, ReasonCode reason) implements StepResult<S> {}
    record NeedsRepair<S>(ReasonCode reason) implements StepResult<S> {}
}
```

This forces callers to handle meaningful outcomes.

### State Transition Example

```java
record Transition<S>(
    S from,
    S to,
    Actor actor,
    ReasonCode reason,
    Instant occurredAt
) {}
```

Good transition logic should:

- validate `from`
- validate `to`
- validate actor permission
- persist transition
- emit audit event
- reject invalid transitions loudly

### Idempotency Example

```java
record CommandEnvelope<C>(
    CommandId commandId,
    IdempotencyKey idempotencyKey,
    C command,
    Actor actor,
    Instant receivedAt
) {}
```

Good idempotency should:

- dedupe by stable key
- persist first result
- return consistent duplicate response
- cover external side effects
- be scoped to the business operation
- expire only when safe

---

## Review Artifacts

### 1. Abstraction Ledger

```text
| Abstraction | Domain Meaning | Variation Absorbed | Invariant Protected | Evidence | Runtime Cost | Verdict |
|---|---|---|---|---|---|---|
```

### 2. Invariant Register

```text
| Invariant | Type | Enforcement | Test Coverage | Observability | Risk If Broken | Confidence |
|---|---|---|---|---|---|---|
```

### 3. Failure Matrix

```text
| Failure | Detection | State Recorded | Retry/Compensate | Operator Path | Alert | Test |
|---|---|---|---|---|---|---|
```

### 4. State Transition Table

```text
| From | Event/Command | To | Guard | Side Effects | Audit Event | Invalid Handling |
|---|---|---|---|---|---|---|
```

### 5. Dependency Risk Table

```text
| Dependency | Criticality | Timeout | Retry | Fallback | Circuit Breaker | Failure State |
|---|---|---|---|---|---|---|
```

### 6. Latency Budget

```text
| Operation | Budget | Measured p50 | Measured p95 | Measured p99 | Bottleneck | Action |
|---|---:|---:|---:|---:|---|---|
```

### 7. Migration Plan

```text
| Phase | Change | Compatibility | Rollback | Validation | Owner |
|---|---|---|---|---|---|
```

### 8. Evidence Table

```text
| Claim | Evidence Provided | Evidence Missing | Confidence |
|---|---|---|---|
```

---

## Principal Engineer Questions

Ask these when the design is serious.

### Correctness

- What are the top five invariants?
- Where are they enforced?
- Which are enforced by the database?
- Which are enforced by the type system?
- Which are only enforced by convention?
- Which tests prove them?

### Failure

- What happens after a timeout with unknown external outcome?
- What happens after duplicate delivery?
- What happens after partial success?
- What happens after out-of-order messages?
- What happens after schema mismatch?
- What happens after operator error?

### Data

- What is the source of truth?
- Can read models be regenerated?
- Are schemas versioned?
- Are old events replayable?
- How are corrections represented?
- How do rollback and migration interact?

### Performance

- What is the p99 budget?
- What is in the hot path?
- What is precomputed?
- What allocates?
- What blocks?
- What are the load-test results?

### Operations

- What wakes someone up?
- What dashboard do they inspect?
- What repair tools exist?
- What is the runbook?
- What is the kill switch?
- When was disaster recovery last tested?

### Ownership

- Who besides the author can extend it?
- How long does onboarding take?
- What examples exist?
- What contract tests protect module authors?
- What changes require senior review?
