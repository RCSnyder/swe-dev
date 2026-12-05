# Architecture Shapes

<!-- toc:start -->
## Contents

- [Common Legitimate Architecture Shapes](#common-legitimate-architecture-shapes)
- [Example: What The Code Might Look Like](#example-what-the-code-might-look-like)
- [Skeptic-Friendly Explanation](#skeptic-friendly-explanation)
- [Default Response Shape](#default-response-shape)
<!-- toc:end -->

Common legitimate shapes for critical-system cores, with when each is good or bad and how to audit it; an end-to-end example of what such code might look like; phrasing for skeptical engineers; and a response shape for broad questions. When the target resembles a shape, use its audit questions as a lens and answer them from evidence you inspect.

## Common Legitimate Architecture Shapes

### 1. Policy Engine

Use when rules vary by jurisdiction, customer type, product, risk tier, contract, effective date, or regulation.

Typical concepts:

```java
interface Rule<C> {
    RuleResult evaluate(C context);
}

interface Policy<C> {
    PolicyId id();
    RuleSetVersion version();
    List<Rule<C>> rules();
}

record Decision(
    DecisionType type,
    List<ReasonCode> reasons,
    RuleSetVersion ruleSetVersion
) {}
```

Good when:

- rules change often
- rules must be audited
- rule ordering matters
- decisions need explanations
- many products reuse rule primitives
- rule versions must be preserved
- decisions depend on effective dates

Bad when:

- there are only two stable `if` statements
- rules require global mutable context
- debugging a decision requires reading 30 files
- rule composition hides actual business meaning
- policies are not versioned
- rule evaluation is nondeterministic
- rules perform arbitrary IO

Audit questions:

- Are rule results explainable?
- Are rule sets versioned?
- Can old decisions be reproduced?
- Are rule changes reviewed?
- Can rules be tested independently?
- Can a bad rule be disabled safely?
- Are rules pure, or can they mutate state?
- Is rule ordering deterministic?

---

### 2. Workflow Engine

Use when a business process has multiple steps, retries, external systems, approvals, or compensating actions.

Typical concepts:

```java
interface WorkflowStep<S> {
    StepResult<S> run(S state, ExecutionContext context);
}

interface Workflow<S> {
    WorkflowId id();
    List<WorkflowStep<S>> steps();
}
```

Good when:

- steps are reused across flows
- workflows differ by product or jurisdiction
- partial completion must be recoverable
- each step must be audited
- external calls need retry/timeout/idempotency control
- operator repair must resume at a known point

Bad when:

- the workflow is just a disguised linear function
- step boundaries are arbitrary
- state is passed around as an untyped map
- error handling is hidden in framework magic
- steps perform hidden commits
- retry behavior is implicit
- compensation logic is missing

Audit questions:

- What is persisted after each step?
- Can execution resume after a crash?
- Which steps are idempotent?
- Which steps are retryable?
- Which steps require compensation?
- How are stuck workflows detected?
- Can operators inspect and repair workflow state?

---

### 3. Explicit State Machine

Use when entities move through legally, financially, or operationally meaningful states.

Example:

```text
Draft
  -> PendingApproval
  -> Approved
  -> Submitted
  -> Settled
  -> Rejected
  -> Escalated
```

Good when:

- invalid transitions must be impossible or loudly rejected
- transition history matters
- states affect permissions, reporting, or legal obligations
- timeouts and manual overrides exist
- terminal states are meaningful

Bad when:

- state is duplicated across booleans
- transitions are implicit side effects
- any state can jump to any other state
- transition validation is scattered
- state is inferred from timestamps
- terminal states can be mutated casually

Audit questions:

- Is the transition graph explicit?
- Are invalid transitions impossible or rejected?
- Are transition reasons recorded?
- Are transition actors recorded?
- Are transition times recorded?
- Are terminal states immutable?
- Can replay reconstruct current state?

---

### 4. Event-Sourced or Audit-Heavy Core

Use when the system must prove what happened.

Typical concepts:

```java
record DomainEvent(
    EntityId entityId,
    EventType type,
    Instant occurredAt,
    Actor actor,
    Payload payload,
    EventVersion version,
    CorrelationId correlationId
) {}
```

Good when:

- legal auditability matters
- financial reconciliation matters
- historical reconstruction matters
- support teams need exact timelines
- reports must be reproducible
- operator actions must be reviewed

Bad when:

- event schema evolution is unmanaged
- replay is unreliable
- events are too vague
- privacy/deletion requirements are ignored
- every trivial update becomes ceremony
- event ordering is assumed but not guaranteed
- derived state becomes the hidden source of truth

Audit questions:

- What is the source of truth?
- Are events immutable?
- Are event schemas versioned?
- Can read models be regenerated?
- Is replay deterministic?
- How are bad events corrected?
- How are privacy obligations handled?
- How are operator actions represented?

---

### 5. Plugin / Module Architecture

Use when new behavior must be added without editing the core engine.

Typical concepts:

```java
interface ProductModule {
    boolean supports(ProductContext context);
    List<ValidationRule> validationRules();
    List<WorkflowStep<?>> workflowSteps();
    List<ReportingHook> reportingHooks();
}
```

Good when:

- new modules are added frequently
- extension points are stable
- modules are isolated
- module behavior can be tested independently
- the core engine remains small
- module capabilities are bounded

Bad when:

- every change still requires core edits
- module loading order is mysterious
- modules mutate global state
- extension points are too generic
- there is no compatibility contract
- modules can bypass audit/security
- module registration is runtime magic nobody can inspect

Audit questions:

- What can a module do?
- What is a module forbidden from doing?
- How are modules versioned?
- How are modules tested?
- How are modules ordered?
- How is module behavior observed?
- Can a bad module be disabled?
- Does adding a module require core changes?

---

### 6. Hexagonal / Ports-And-Adapters Architecture

Use when domain logic must survive changes to databases, APIs, queues, vendors, or frameworks.

Typical concepts:

```java
interface PaymentGateway {
    AuthorizationResult authorize(PaymentRequest request);
}

interface LedgerRepository {
    void append(LedgerEntry entry);
}
```

Good when:

- external systems change
- vendors may be replaced
- domain logic must be testable without infrastructure
- regulatory behavior should not depend on framework details
- dependencies have unstable APIs

Bad when:

- every one-line database call gets three interfaces
- adapters contain business logic
- ports mirror vendor APIs instead of domain needs
- tests mock the wrong thing
- transaction boundaries become unclear

Audit questions:

- Are ports expressed in domain language?
- Are adapters thin?
- Where are transactions managed?
- Where are retries managed?
- Are vendor-specific errors normalized?
- Can domain tests run without infrastructure?
- Are external side effects explicit?

---

### 7. Ledger Architecture

Use when money, balances, credits, debits, inventory, rights, or obligations must be tracked.

Typical concepts:

```java
record LedgerEntry(
    AccountId account,
    Amount amount,
    Direction direction,
    TransactionId transactionId,
    Instant effectiveAt,
    LedgerEntryVersion version
) {}
```

Good when:

- balances must reconcile
- historical entries must not be mutated
- corrections require reversals
- reports must be reproducible
- double-entry semantics are useful

Bad when:

- balances are updated in place without history
- entries can be deleted silently
- correction flows are ad hoc
- reconciliation is manual and rare
- money-like values use floats
- idempotency is not enforced

Audit questions:

- Is the ledger append-only?
- Are reversals explicit?
- Are entries idempotent?
- Can every balance be derived?
- Are reports tied to ledger versions?
- Are currency/precision/timezone issues handled?
- Is reconciliation automated?

---

### 8. Rules-As-Data / Configuration-Driven Systems

Use when non-code changes are necessary but must remain safe.

Good when:

- config has schema validation
- config is versioned
- config changes are reviewed
- config can be tested before release
- config has effective dates
- config rollback is possible
- config changes are audited

Bad when:

- config becomes an untyped programming language
- config changes bypass code review
- config has hidden ordering dependencies
- invalid config fails at runtime
- operators cannot tell what config is active
- config is not tied to decisions

Audit questions:

- Who can change config?
- How is config validated?
- Is config versioned?
- Is config tested against historical cases?
- Can config be rolled back?
- Are config changes audited?
- Is active config visible in production?

---

## Example: What The Code Might Look Like

### Domain Core

```java
record Transfer(
    TransferId id,
    AccountId source,
    AccountId destination,
    Money amount,
    TransferState state,
    Version version
) {}
```

### Command Envelope

```java
record CommandEnvelope<C>(
    CommandId commandId,
    IdempotencyKey idempotencyKey,
    Actor actor,
    C command,
    Instant receivedAt,
    CorrelationId correlationId
) {}
```

### Policy

```java
interface Rule<C> {
    RuleResult evaluate(C context, EvaluationContext evaluation);
}

interface Policy<C> {
    PolicyId id();
    RuleSetVersion version();
    List<Rule<C>> rules();
}

record Decision(
    DecisionType type,
    List<ReasonCode> reasons,
    RuleSetVersion version
) {}
```

### Workflow

```java
interface WorkflowStep<S> {
    StepResult<S> run(S state, ExecutionContext execution);
}

sealed interface StepResult<S> {
    record Completed<S>(S nextState) implements StepResult<S> {}
    record Rejected<S>(ReasonCode reason) implements StepResult<S> {}
    record RetryLater<S>(Duration delay, ReasonCode reason) implements StepResult<S> {}
    record NeedsRepair<S>(ReasonCode reason) implements StepResult<S> {}
}
```

### Module

```java
interface TransferModule {
    boolean supports(TransferContext context);
    List<Policy<TransferContext>> policies();
    Workflow<TransferState> workflow();
}
```

### Hot Path

```java
Result process(CommandEnvelope<SubmitTransfer> envelope) {
    IdempotencyResult previous = idempotencyStore.find(envelope.idempotencyKey());
    if (previous.exists()) {
        return previous.result();
    }

    TransferContext context = contextLoader.load(envelope.command());

    Decision decision = policyEngine.evaluate(context);
    audit.recordDecision(envelope, decision);

    if (!decision.approved()) {
        Result rejected = Result.rejected(decision.reasons());
        idempotencyStore.record(envelope.idempotencyKey(), rejected);
        return rejected;
    }

    WorkflowResult result = workflowEngine.execute(context);
    audit.recordWorkflowResult(envelope, result);

    idempotencyStore.record(envelope.idempotencyKey(), result.toResult());
    return result.toResult();
}
```

> Note: check-then-record is racy; reserve the idempotency key atomically (insert-if-absent) before executing.

This is only good if:

- `policyEngine.evaluate` is deterministic
- rules do not hide arbitrary IO
- workflow execution persists progress safely
- audit recording cannot be silently skipped
- idempotency covers external side effects
- state transitions are validated
- failure outcomes are explicit
- performance is measured

---

## Skeptic-Friendly Explanation

When explaining this design to skeptical engineers, say:

```text
The question is not whether there are many abstractions.
The question is whether each abstraction corresponds to a repeated,
expensive, dangerous source of business variation.
```

Say:

```text
A bad abstraction makes one simple case harder.
A good abstraction makes the tenth variant much safer.
```

Say:

```text
This design is justified only if the system repeatedly needs new
rules, products, jurisdictions, workflows, or compatibility behavior
without rewriting the core.
```

Say:

```text
For critical systems, the abstraction also has to preserve invariants,
make failure behavior explicit, and produce evidence after the fact.
```

Avoid:

```text
This is elegant because it uses patterns.
```

Prefer:

```text
This is useful because adding a new regulated product does not require
changing the settlement engine, and the resulting decision is still
versioned, audited, testable, and rollback-safe.
```

---

## Default Response Shape

When first responding to a broad question, use this structure:

```text
## Likely System Shape

## What The Abstraction Is Buying

## What The Code Might Look Like

## What Must Be True For This To Be Good

## Where It Could Go Wrong

## How I Would Audit It
```

For actual audits, use the full audit template in [SKILL.md](../SKILL.md).
