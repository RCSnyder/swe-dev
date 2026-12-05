# Invariants And Abstractions

<!-- toc:start -->
## Contents

- [Invariants First](#invariants-first)
- [Abstraction Legitimacy](#abstraction-legitimacy)
- [Domain Vocabulary](#domain-vocabulary)
- [Explaining “Abstractions On Abstractions”](#explaining-abstractions-on-abstractions)
<!-- toc:end -->

Audit detail for a critical system's invariants, abstraction legitimacy, domain vocabulary, and abstraction layering. Answer every "Ask:" list from evidence you inspect; record anything unresolved under Evidence Missing or Questions I Would Ask The Owner.

## Invariants First

### Definition

An invariant is a property that must always hold, regardless of feature changes, retries, crashes, deploys, migrations, concurrency, or operator actions.

In critical systems, invariants matter more than object models.

### Types Of Invariants

#### Safety Invariants

Something bad must never happen.

Examples:

- A payment must not be captured twice.
- A ledger must not become unbalanced.
- A user must not receive access without entitlement.
- A settled transaction must not be mutated in place.
- A decision must not be made using an unversioned rule set.

#### Liveness Invariants

Something necessary must eventually happen.

Examples:

- A submitted transaction must eventually settle, reject, or escalate.
- A pending workflow must not remain stuck forever without an alert.
- A retryable failure must eventually retry or be moved to repair.
- An operator override must eventually appear in the audit log.

#### Consistency Invariants

Related facts must agree.

Examples:

- Ledger total equals sum of entries.
- State machine state agrees with latest accepted transition.
- External provider status agrees with local terminal state after reconciliation.
- Read model can be regenerated from source of truth.

#### Temporal Invariants

Time relationships must hold.

Examples:

- Approval must occur before submission.
- Reversal must occur after original transaction.
- Rule version must be effective at decision time.
- Deadline-based escalation must occur within a defined interval.

#### Authorization Invariants

Only authorized actors can perform actions.

Examples:

- Manual override requires elevated permission.
- No user may approve their own high-risk request.
- Operator actions require reason codes.
- System identities are scoped to specific operations.

#### Audit Invariants

The system must be explainable after the fact.

Examples:

- Every material decision has recorded inputs, rule versions, actor, and timestamp.
- Every state transition has a reason.
- Every manual correction is linked to an operator and ticket.
- Historical decisions can be reconstructed.

### Invariant Register Template

Use this table when auditing.

```text
| Invariant | Type | Where Enforced | How Tested | How Observed | Failure Consequence | Confidence |
|---|---|---|---|---|---|---|
| Payment captured at most once | Safety | idempotency + provider reconciliation | property + replay tests | duplicate-capture alert | customer harm/legal exposure | Medium |
```

### Invariant Review Questions

Ask:

- Where is this invariant encoded?
- Is it enforced in one place or many?
- Is enforcement explicit or emergent?
- Does the database enforce it?
- Does the type system enforce it?
- Does the state machine enforce it?
- Do tests exercise it?
- Can an operator bypass it?
- Can a migration violate it?
- Can retry logic violate it?
- Can concurrency violate it?
- Can a partial deploy violate it?
- Can a stale module violate it?

### Strong Signal

A good abstraction usually protects or makes visible an invariant.

### Weak Signal

An abstraction that protects no invariant and absorbs no real variation is suspect.

---

## Abstraction Legitimacy

### Core Test

For every abstraction, ask:

```text
What real variation does this absorb?
```

Then ask:

```text
What invariant, failure mode, compatibility concern, or operational behavior does this make safer?
```

### Abstraction Ledger

Use this template.

```text
| Abstraction | Domain Meaning | Variation Absorbed | Invariant Protected | Runtime Cost | Test Boundary | Failure Mode | Verdict |
|---|---|---|---|---|---|---|---|
| Policy | Versioned decision logic | jurisdiction/product/customer/risk tier | decisions reproducible | low if precomputed | policy contract tests | reject/escalate | justified |
```

### Good Abstraction Checklist

A good abstraction should satisfy most of these:

- It has a domain name a non-engineer could partly understand.
- It removes duplication of business concepts, not just code syntax.
- It makes adding a common new case smaller and safer.
- It prevents invalid states or invalid transitions.
- It centralizes a cross-cutting concern such as audit, idempotency, retries, authorization, or compatibility.
- It has a stable contract.
- It can be tested independently.
- It makes failure behavior more explicit.
- It improves observability or explainability.
- It reduces the blast radius of future changes.
- It has examples of at least three real use cases.
- It does not require understanding the entire system to use correctly.
- It does not hide IO, locking, time, or retries behind a harmless-looking method.
- It is documented through examples, not only comments.
- It has an owner and a deprecation strategy.

### Bad Abstraction Checklist

An abstraction is suspicious if:

- It exists because “we might need it someday.”
- It has only one implementation and no clear second use case.
- Its name is generic rather than domain-specific.
- It hides business rules behind reflection, dynamic dispatch, or config magic.
- It makes debugging significantly harder.
- It forces simple changes through many files.
- It prevents local reasoning.
- It lacks tests at the abstraction boundary.
- It leaks implementation details.
- It creates a parallel language nobody understands.
- It is impossible to explain without saying “framework.”
- It makes performance unpredictable.
- It makes failure behavior implicit.
- It is owned by one person and feared by everyone else.
- It has extension points that can mutate global state.
- It accepts untyped maps where typed domain objects should exist.
- It allows plugins to bypass audit, auth, or idempotency.
- It makes deploy ordering fragile.

### The Three-Use Rule

An abstraction with one use is not automatically wrong, but it is provisional.

An abstraction becomes credible when:

1. there are at least three real use cases, or
2. the single use case is critical enough that the abstraction encodes an invariant, or
3. the abstraction represents a domain concept that must remain stable for many years.

### Good vs Bad Abstraction Example

Bad:

```java
class AbstractBusinessOperationProcessorFactoryManager {
    ProcessingResult process(ProcessingContextData contextData);
}
```

Better:

```java
interface Policy<C> {
    Decision evaluate(C context, RuleSetVersion version);
}

interface WorkflowStep<S> {
    StepResult<S> run(S state, ExecutionContext execution);
}

interface AuditSink {
    void record(AuditEvent event);
}
```

The better version names domain and operational responsibilities separately.

---

## Domain Vocabulary

### Prefer Domain-Revealing Names

Good names:

- `Policy`
- `Rule`
- `Decision`
- `Workflow`
- `Step`
- `State`
- `Transition`
- `Command`
- `Event`
- `LedgerEntry`
- `AuditTrail`
- `IdempotencyKey`
- `RetryPolicy`
- `SettlementPath`
- `Jurisdiction`
- `Entitlement`
- `Validator`
- `Module`
- `Adapter`
- `Port`
- `Clock`
- `Version`
- `Schema`
- `CompatibilityLayer`
- `ReconciliationJob`
- `RepairQueue`
- `ManualOverride`
- `ReasonCode`
- `EffectiveDate`
- `BusinessTime`
- `ProcessingTime`

Suspicious names:

- `AbstractProcessorFactory`
- `ManagerServiceImpl`
- `BaseHandlerDelegate`
- `CommonUtils`
- `OrchestratorHelper`
- `UniversalEngine`
- `GenericBusinessObject`
- `ProcessContextData`
- `ThingAdapterFactoryProvider`
- `DynamicRuleExecutionManager`
- `MetaWorkflowExecutor`
- `SuperContext`
- `GenericEventPayload`
- `GlobalRegistry`
- `MagicResolver`
- `DataBag`

Suspicious names are not automatically wrong, but they require justification.

### Domain Language Review

Ask:

- Could a senior domain expert recognize the nouns?
- Are the names stable across product changes?
- Are implementation details leaking into domain names?
- Are legal/business concepts represented explicitly?
- Are ambiguous business words defined?
- Is the same concept named differently in different modules?
- Are different concepts collapsed into one generic name?

---

## Explaining “Abstractions On Abstractions”

When the user asks what “abstractions on abstractions” might mean, explain that the system likely has layers like:

```text
Domain Primitive
  -> Rule
  -> Policy
  -> Workflow Step
  -> Workflow
  -> Module
  -> Runtime Engine
  -> Audit/Observability Layer
```

Example:

```text
RequireVerifiedIdentity
  is a Rule

HighValueTransferPolicy
  is a Policy composed of Rules

ReserveFunds
  is a Workflow Step

WireTransferWorkflow
  is a Workflow composed of Steps

USWireTransferModule
  contributes Policies and Workflows

TransferEngine
  executes Modules consistently

AuditTrail
  records every Decision and Transition
```

The design is good only if each layer answers a different domain or operational question.

If multiple layers answer the same question, it is probably needless indirection.

### Authoring-Time vs Runtime Abstraction

In high-performance systems, abstractions may exist at authoring time but disappear or become cheap at runtime.

Examples:

- policies compiled into decision tables
- workflows planned at startup
- rule sets pre-indexed by product/jurisdiction/effective date
- dependency graphs validated at deploy time
- plugin lookup resolved once, not per request
- configs parsed and validated before serving traffic
- code generated from schemas
- state transitions represented as small enums and tables

A system can be richly abstract in design but boring in the hot path.

Audit question:

```text
Is the abstraction paid for on every request, or paid once at build/startup/config-validation time?
```
