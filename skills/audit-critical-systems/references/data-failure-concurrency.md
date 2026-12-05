# Data, Failure, And Concurrency

<!-- toc:start -->
## Contents

- [Data, State, And Schema Evolution](#data-state-and-schema-evolution)
- [Failure Semantics](#failure-semantics)
- [Distributed Systems And Concurrency](#distributed-systems-and-concurrency)
<!-- toc:end -->

Audit detail for source of truth, schema and event evolution, migrations, data correction, and retention; failure semantics; and distributed-systems and concurrency behavior. Answer every "Ask:" list from evidence you inspect; record anything unresolved under Evidence Missing or Questions I Would Ask The Owner.

## Data, State, And Schema Evolution

### Long-Lived Systems Are Mostly Long-Lived Data

Code can be rewritten.

Data persists.

Audit the data model with more suspicion than the class model.

### Source Of Truth

Ask:

- What is the canonical source of truth?
- Are there derived read models?
- Can derived models be regenerated?
- What happens if source of truth and read model disagree?
- Who owns each record type?
- Are writes centralized?
- Are invariants enforced near the source of truth?

### Schema Versioning

Ask:

- Are schemas versioned?
- Are old records readable?
- Are old events replayable?
- Can new code read old data?
- Can old code tolerate new data during rollback?
- Are unknown enum values handled?
- Are optional fields truly optional?
- Are default values safe?

### Event Versioning

Ask:

- Are event payloads versioned?
- Are event names stable?
- Are semantic changes represented as new events?
- Is upcasting/downcasting explicit?
- Can historical events be interpreted with historical rules?
- Does replay use current code or versioned code?

### Migration Safety

Use expand/contract migration when possible:

1. Add new field/table/path.
2. Write both old and new.
3. Backfill.
4. Read new with fallback.
5. Validate equivalence.
6. Stop writing old.
7. Remove old after safe window.

Audit questions:

- Is migration reversible?
- Is rollback safe?
- Is backfill idempotent?
- Is backfill observable?
- Can migration be paused?
- Can migration be resumed?
- Can old and new code coexist?
- Is there a dual-write period?
- Is reconciliation defined?

### Data Correction

Ask:

- How are bad records corrected?
- Are corrections append-only or destructive?
- Are corrections audited?
- Are reports regenerated?
- Are downstream consumers notified?
- Can corrections violate historical reproducibility?

### Retention And Deletion

Ask:

- What must be retained for audit?
- What must be deleted for privacy?
- What must be anonymized?
- What is the retention clock?
- What systems receive deletion requests?
- How are deletion actions audited?
- How are legal holds handled?

---

## Failure Semantics

### Failure Taxonomy

Do not say “it handles errors” without classifying errors.

Use this taxonomy.

#### Validation Failure

Input is malformed or incomplete.

Expected behavior:

- reject safely
- return clear reason
- do not mutate durable state unless recording attempt is required

#### Business Rule Rejection

Input is well-formed but not allowed.

Expected behavior:

- record decision
- include rule version and reason
- do not retry as a technical failure

#### Transient Dependency Failure

A dependency times out or temporarily fails.

Expected behavior:

- retry with bounded policy
- preserve idempotency
- surface degraded state
- alert if budget exceeded

#### Permanent Dependency Failure

A dependency rejects or cannot perform operation.

Expected behavior:

- record terminal or repairable state
- do not retry forever
- expose operator path if needed

#### Partial Success

One side effect succeeded, another failed.

Expected behavior:

- persist progress
- reconcile
- compensate when appropriate
- never pretend the whole operation failed if an external side effect may have occurred

#### Duplicate Request

Same command arrives twice.

Expected behavior:

- dedupe by idempotency key or business key
- return previous result where possible
- never perform side effect twice

#### Stale Request

Request is based on old state.

Expected behavior:

- reject or merge explicitly
- preserve optimistic concurrency checks

#### Out-Of-Order Event

Events arrive in unexpected order.

Expected behavior:

- buffer, reject, or reconcile
- never silently apply invalid transition

#### Poisoned Message

A message always fails.

Expected behavior:

- isolate in dead-letter/repair queue
- alert
- preserve payload and failure reason

#### Schema Mismatch

Producer and consumer disagree.

Expected behavior:

- reject safely
- alert
- preserve raw payload
- avoid data loss

#### Operator Intervention

Human repair or override occurs.

Expected behavior:

- require authorization
- require reason
- record actor
- preserve before/after state

#### Disaster Recovery Failover

Region/database/service fails over.

Expected behavior:

- define RPO/RTO
- avoid split brain
- validate data consistency
- reconcile after recovery

### Failure Mode Matrix

Use this table.

```text
| Failure Mode | Detection | System Behavior | Retry? | Idempotency Requirement | Operator Action | Alert? | Test Coverage |
|---|---|---|---|---|---|---|---|
| Provider timeout after capture request | timeout + unknown provider status | mark PendingReconciliation | bounded | capture key | reconcile status | yes | failure injection |
```

### Rule

Any system that touches external side effects must treat “unknown outcome” as a first-class state.

---

## Distributed Systems And Concurrency

### Exactly-Once Is Usually A Lie

Most real systems provide at-least-once delivery, at-most-once attempts, or effectively-once behavior through idempotency and reconciliation.

Audit language carefully.

If someone says “exactly once,” ask:

- exactly once at which boundary?
- under what failure assumptions?
- after producer retry?
- after consumer crash?
- after network partition?
- after rollback?
- after replay?
- after external provider timeout?

### Idempotency

Ask:

- What is the idempotency key?
- Who generates it?
- What is its scope?
- How long is it retained?
- What result is returned for duplicates?
- Does it cover external side effects?
- Does it cover partial success?
- Can keys collide?
- Can users abuse idempotency keys?

### Ordering

Ask:

- Does correctness require ordering?
- Where is ordering guaranteed?
- What happens if events arrive out of order?
- Are sequence numbers used?
- Are versions monotonic?
- Are clocks trusted?
- Is ordering per entity or global?

### Transactions

Ask:

- What is inside the transaction?
- What is outside the transaction?
- Are external calls made inside database transactions?
- Are transactions too large?
- Are isolation levels understood?
- Are uniqueness constraints used to enforce invariants?
- Are locks bounded?

### Outbox / Inbox Pattern

Use when a database write and message publish must be coordinated.

Audit questions:

- Is the outbox written in the same transaction as domain state?
- Is publishing idempotent?
- Can the publisher resume?
- Are messages deduped by consumers?
- Is the outbox monitored?
- Are stuck messages alerted?

### Sagas And Compensation

Use when a business operation spans multiple systems without a single transaction.

Audit questions:

- What are the saga steps?
- Which steps are compensatable?
- Which are not?
- What is the semantic meaning of compensation?
- Is compensation audited?
- Can compensation fail?
- What is the terminal state after failed compensation?

### Leases And Fencing

Use when workers coordinate over shared resources.

Audit questions:

- Are leases time-bound?
- Are fencing tokens used?
- Can a paused worker resume with stale authority?
- Are clocks trusted?
- What happens during GC pauses, network partitions, or failover?

### Backpressure

Ask:

- What happens when input exceeds capacity?
- Are queues bounded?
- Is load shed safely?
- Are low-priority tasks degraded first?
- Can retries amplify failure?
- Are retry storms prevented?
- Are dead-letter queues monitored?
