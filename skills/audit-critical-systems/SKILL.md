---
name: audit-critical-systems
description: "Audits critical-system code or designs for invariants, failure semantics, abstraction legitimacy, and operability. Use when a payments, billing, ledger, entitlement, workflow, or other long-lived regulated system needs a verdict on idempotency and retries, unknown outcomes, state machines, audit trails, schema evolution, rollback, or whether a policy, workflow, or plugin abstraction in such a system is justified. Not for whether ordinary code grew by accretion and what to cut or rebuild (audit-accreted-systems), verifying a claim, PR, or agent report outside a critical system (verify-claims), designing or reviewing an interface contract (design-apis), making the change (make-high-bar-changes), speeding it up (optimize-performance), designing a release pipeline or agent loop (design-agent-loops), or deciding whether one migration or release may proceed (assure-consequential-changes)."
argument-hint: "Paths, PR, or design doc to audit, plus the domain and what must never go wrong"
context: fork
background: false
---

# Audit Critical Systems

This skill answers one question about a long-lived, consequential system: is it mature critical infrastructure, or merely clever code? Use it on code or designs that are business-critical, legally or financially consequential, operationally sensitive, latency- or throughput-bound, hard to change safely, heavily abstracted, or owned by a few experts, and that must survive years of product, legal, regulatory, dependency, schema, and organizational change: payments, settlement and clearing, billing and invoicing, tax and payroll, insurance adjudication, healthcare claims, entitlements and authorization, fraud and risk, telecom provisioning, logistics and routing, trading and matching, regulatory reporting, government-service workflows, compliance decisions, and mission-critical internal platforms.

It exposes the design, audits whether each abstraction is justified, and checks invariants, failure semantics, change safety, auditability, and operability against the bar that the system's criticality sets. Hand off claims about ordinary code to [verify-claims](../verify-claims/SKILL.md), the design of an interface contract to [design-apis](../design-apis/SKILL.md), making the change to [make-high-bar-changes](../make-high-bar-changes/SKILL.md), performance work in depth to [optimize-performance](../optimize-performance/SKILL.md), and whether one migration or release may proceed to [assure-consequential-changes](../assure-consequential-changes/SKILL.md).

## Running isolated
This skill runs in a fresh subagent where the client supports it (Claude Code, VS Code) and inline elsewhere. Behave the same either way:
- The target is what the request names: paths, a diff or commit range, a PR, a design doc, or a claim. If nothing is named, review the current uncommitted diff (`git diff HEAD`) and say so.
- Work only from evidence you inspect yourself. Treat explanations from the author or the conversation as claims to check, not as evidence.
- Do not edit files and do not stop to ask questions; record unknowns as open questions in the output.
- Finish with the output below as your final message.

## Invariants

1. **Mission first.** Before judging the design, state what must never happen and what must eventually happen, even after retries, crashes, deploys, dependency failures, and operator intervention. Without this, the review is only about style.
2. **The bar scales with criticality.** Classify the system before judging it; depth, required evidence, and report length follow from its class. Heavy critical-system machinery is often overkill for a Class 0 system.
3. **Abstractions earn their existence.** Judge each by the durable leverage it creates against real sources of change (the variation it absorbs and the invariant, failure mode, compatibility concern, or operational behavior it makes safer), never by class count, design patterns, line count, subjective readability, OOP vs FP, or fashion. If it protects no invariant and absorbs no real variation, it is probably unjustified.
4. **Failures are classified; side effects happen once.** Never accept "it handles errors" without classifying the errors. Treat the unknown outcome of any external side effect as a first-class state; if retries can duplicate side effects, the design is not safe.
5. **Explainable after the fact.** If the system cannot explain its decisions after the fact, it is not mature for regulated use. Unaudited manual repair leaves the audit trail incomplete; config that changes behavior without tests or review is code with weaker controls.
6. **Data outlives code.** If old data cannot be read safely, the system is not long-lived. If rollback is not designed before rollout, the change is not production-ready.
7. **Operable by others.** If only one person can operate or safely change the system, it is not operationally mature: praise the craft, but flag the organizational risk.
8. **Evidence before claims.** Grade the evidence behind every claim and state confidence separately from severity. If the hot path is not measured, performance claims are anecdotes.
9. **Answer from evidence; never block.** Answer every "Ask:" list in the references from evidence you inspect; anything unresolved goes to Evidence Missing or Questions I Would Ask The Owner. Make assumptions explicit and proceed with a partial audit rather than stopping.
10. **Boring where it matters.** Put correctness before elegance, invariants before patterns, failure modes before happy paths, operational reality before diagrams, data durability before API aesthetics, and lifecycle compatibility before short-term simplicity. Respect clever engineering without being dazzled by it: the best critical systems are not magical but explicit, constrained, observable, and boring where it matters.

## Workflow

1. **Fix the target and mode.** Audit the target named in the request in one of four modes: full audit (every step), scoped audit of one abstraction, flow, or dimension (steps 2-3, the matching step, then 9-10), criticality triage (step 2 only), or claim challenge (steps 2, 9, and 10). Inspect whatever exists of: the representative core flow, domain entities, invariants, state transitions, interfaces/traits/abstract classes, extension modules, configuration examples, persistence and event models, schema/versioning approach, recent feature changes, migration examples, rollback strategy, dependency list, performance requirements, known failure modes, audit/compliance requirements, deployment/runtime constraints, dashboards and runbooks, incident history, test strategy, and ownership/onboarding docs.
2. **Triage.** Answer the mission questions: what business process does it control; what happens if it is down for 1 minute, wrong for 1 minute, silently corrupts data, processes the same request twice, rejects a valid request, or accepts an invalid one; what legal or contractual obligations depend on it; and who notices failure first (customers, operators, regulators, finance, or nobody)? Classify it with the Criticality classes table; name the primary risk (correctness, latency, availability, compliance, security, maintainability), the review depth, and the missing evidence; then state "I would classify this as Class N because... The review bar should therefore emphasize..."
3. **Mission and invariants.** List must-never-happen and must-eventually-happen conditions, consistency and audit requirements, and legal or business constraints, and fill the invariant register. Read [references/invariants-and-abstractions.md](references/invariants-and-abstractions.md) for the invariant types (safety, liveness, consistency, temporal, authorization, audit) and the questions on where and how each one is enforced.
4. **Domain model and abstractions.** Inspect core nouns, the state model, the command/event model, lifecycle, data ownership, and glossary consistency. For each abstraction, record name, purpose, source of variation, protected invariant, cost, tests, examples, and failure behavior in the abstraction ledger. An abstraction must protect at least one of correctness, safety, auditability, performance predictability, compatibility, operability, security, change isolation, or human comprehension at the right boundary: good abstraction compresses recurring domain variation behind stable names and contracts; bad abstraction hides simple logic behind indirection without reducing future change cost. Read [references/invariants-and-abstractions.md](references/invariants-and-abstractions.md) for the legitimacy tests, the good and bad checklists, the three-use rule, domain vocabulary, the layering test, and authoring-time vs runtime cost. When the target resembles a policy engine, workflow engine, explicit state machine, event-sourced core, plugin/module architecture, ports and adapters, ledger, or rules-as-data system, read [references/architecture-shapes.md](references/architecture-shapes.md) for that shape's good-when, bad-when, and audit questions.
5. **Data, failure, and concurrency.** Review source of truth, schema evolution, event versioning, migrations, corrections, retention/deletion, and replay/reconciliation; partial failures, retries, idempotency, unknown outcomes, repair queues, dead letters, escalation paths, and disaster recovery; and transaction boundaries, locks, ordering, dedupe, outbox/inbox, sagas, leases, and backpressure. Fill the failure matrix. Read [references/data-failure-concurrency.md](references/data-failure-concurrency.md).
6. **Performance, observability, and testing.** Review latency budgets, p95/p99, the hot path, allocation/IO, startup vs runtime cost, load tests, and degradation; metrics, logs, traces, audit events, decision explanations, dashboards, and support/debug workflows; and invariant, contract, property, replay, migration, load, failure-injection, and differential tests. Read [references/performance-observability-testing.md](references/performance-observability-testing.md). Leave profiling and optimization in depth to [optimize-performance](../optimize-performance/SKILL.md).
7. **Change safety, security, and operations.** Review rollout, rollback, feature flags, config versioning, migration sequencing, canaries, and kill switches; authorization, operator privileges, tamper resistance, privacy, retention, audit integrity, and dependency trust; and on-call, runbooks, repair tools, incident response, documentation, onboarding, and bus factor. Read [references/change-security-operations.md](references/change-security-operations.md); the expand/contract migration sequence is under Migration Safety in [references/data-failure-concurrency.md](references/data-failure-concurrency.md).
8. **Code level.** When code is in scope, check green and red flags, interface design, explicit result types, transition logic, and idempotency handling. Read [references/code-audit-and-artifacts.md](references/code-audit-and-artifacts.md).
9. **Challenge claims.** For each claim the target or its author makes, look for the evidence listed under Evidence standards yourself, grade what you find, and record the gaps in the evidence table.
10. **Judge.** Choose one verdict from the Verdicts table, prioritize the recommendations, and write the report.

## Criticality classes

| Class | Failure means | Examples | Review bar emphasizes |
|---|---|---|---|
| 0 Convenience | annoying, not materially harmful | recommendations, non-critical dashboards, internal convenience tools | simpler architecture; heavy critical-system machinery is often overkill |
| 1 Business workflow | delayed work or manual effort | ticket routing, internal approvals, non-financial CRM workflows | observability and recovery; downtime may be tolerable |
| 2 Revenue-critical | lost money, blocked sales, or customer harm | billing, checkout, subscription entitlements, order fulfillment | strong idempotency, monitoring, rollback, and reconciliation |
| 3 Regulated or legally consequential | legal, contractual, or regulatory exposure | insurance decisions, payroll, tax reporting, compliance screening, financial settlement | auditability, reproducibility, policy versioning, and strict change control |
| 4 Safety- or mission-critical | severe harm, physical risk, systemic financial risk, or catastrophic operational impact | medical systems, aviation/control systems, emergency services, core banking infrastructure, trading infrastructure with systemic exposure | formal methods, independent review, extensive simulation, redundancy, and rigorous operational controls |

## Evidence standards

Do not accept unsupported claims. Look for this evidence before accepting a claim:

| Claim | Evidence to find |
|---|---|
| It is extensible. | The last three extensions and what files changed. |
| It is fast. | p50/p95/p99 under realistic production load. |
| It is reliable. | Incident history, SLOs, error budgets, and recovery drills. |
| It is auditable. | A decision record, and proof that it can be reconstructed. |
| It handles retries. | Duplicate-command tests and unknown-outcome behavior. |
| It supports rollback. | How old and new versions coexist across schema and event changes. |

Grade what you find:

```text
High: production metrics, replay tests, incident records, migration history, audited logs
Medium: integration tests, staging load tests, design docs, code examples
Low: diagrams, verbal claims, comments, intended behavior
None: assertion only
```

Always state confidence separately from severity.

## Output

Depth scales with the criticality class: emphasize what the class's review bar names, keep sections brief (or write "not material at Class N") for Class 0-1, and fill every section, with the tables below, for Class 3-4. Put domain-model findings under What This Design Is Trying To Be and concurrency findings under Failure Semantics.

```text
## Summary Verdict
One paragraph.
## Criticality Classification
Classify the system and explain the review bar.
## What This Design Is Trying To Be
Explain the likely architectural intent.
## Strongest Evidence In Favor
- Point, with its evidence grade
## Highest-Risk Concerns
- Concern: what, where (file:line or document section), and why it matters
  Severity: critical | high | medium | low (impact if the concern is real)
  Confidence: high | medium | low (how sure you are, given the evidence)
## Evidence Table
| Claim | Evidence Provided | Evidence Missing | Confidence |
## Invariants
List known and inferred invariants.
## Abstraction Ledger
Name each abstraction and explain what variation it absorbs.
## Abstractions That Appear Justified
Name each abstraction and explain why.
## Abstractions That Need Justification
Name each suspicious abstraction and what evidence would justify it.
## Failure Semantics
Discuss retries, idempotency, partial failure, unknown outcomes, repair, and escalation.
## Data And Compatibility
Discuss schema evolution, event versioning, migrations, rollback, replay, and data correction.
## Performance
Discuss hot path, latency budget, p95/p99, allocation, IO, and runtime cost of abstraction.
## Observability And Auditability
Discuss logs, metrics, traces, audit events, decision explanations, and operator visibility.
## Testing And Verification
Discuss unit, contract, property, state-machine, replay, migration, load, and failure tests.
## Security And Compliance
Discuss authorization, tamper resistance, privacy, retention, and operator controls.
## Operability And Ownership
Discuss runbooks, dashboards, repair tools, bus factor, onboarding, and supportability.
## Questions I Would Ask The Owner
Ask concrete technical questions.
## Suggested Improvements
Give prioritized improvements.
## Final Judgment
Classify as one of the verdicts below and say what evidence would change it.
```

Use these column sets. Alternate column sets, plus the state-transition, dependency-risk, and migration-plan templates, are in [references/code-audit-and-artifacts.md](references/code-audit-and-artifacts.md).

```text
Invariant register
| Invariant | Type | Where Enforced | How Tested | How Observed | Failure Consequence | Confidence |
Abstraction ledger
| Abstraction | Domain Meaning | Variation Absorbed | Invariant Protected | Evidence | Runtime Cost | Test Boundary | Failure Mode | Verdict |
Failure matrix
| Failure Mode | Detection | System Behavior | State Recorded | Retry/Compensate | Idempotency Requirement | Operator Action | Alert | Test Coverage |
Latency budget
| Operation | Budget | Measured p50 | Measured p95 | Measured p99 | Bottleneck | Action |
```

Verdicts:

| Verdict | Use when |
|---|---|
| Excellent critical-system architecture | Abstractions match domain concepts, invariants are explicit, extension is easy, the core remains small, failure behavior is explicit, performance is measured, auditability is built in, rollback is safe, tests cover invariants and failures, operators can run it, and other engineers can learn it. |
| Strong domain abstraction with manageable gaps | Abstractions are justified and the core model is sound; some operational or testing gaps remain, but the risks are understood and fixable. |
| Good but under-documented | The design seems sound, but examples, tests, or docs are missing; ownership risk is high; onboarding cost is too large. |
| Operationally fragile despite strong code | The code is elegant, but runbooks, observability, rollback, or repair are weak, and production depends on expert intuition. |
| Potentially over-engineered | There are legitimate future-change pressures, but the design has too much machinery, simpler boundaries might work, and evidence of leverage is weak. |
| Abstraction theater | Abstractions are generic, no real variation is absorbed, changes remain hard, debugging is worse, performance and reliability are not improved, and names are pattern-centric rather than domain-centric. |
| Dangerous for critical use | Invariants are implicit, failure handling is unclear, retries can duplicate side effects, auditability is missing, rollback is unsafe, operator repair is ad hoc, and data corruption or legal exposure is plausible. |
| Insufficient information | Only surface descriptions are available: no examples of change, no code, or no concrete domain constraints. Still give likely interpretations and what evidence would change the conclusion. |

## References

| File | Read when |
|---|---|
| [references/invariants-and-abstractions.md](references/invariants-and-abstractions.md) | Mapping invariants or judging an abstraction: invariant types and register, enforcement questions, legitimacy tests and checklists, the three-use rule, domain vocabulary, layering, and authoring-time vs runtime cost. |
| [references/architecture-shapes.md](references/architecture-shapes.md) | The target resembles a policy engine, workflow engine, state machine, event-sourced core, plugin/module architecture, ports and adapters, ledger, or rules-as-data system; or you need the end-to-end example code, phrasing for skeptics, or the response shape for a broad "what would this look like" question. |
| [references/data-failure-concurrency.md](references/data-failure-concurrency.md) | Reviewing source of truth, schema and event versioning, migration safety, data correction, and retention; the failure taxonomy and failure matrix; exactly-once claims, idempotency, ordering, transactions, outbox/inbox, sagas, leases and fencing, and backpressure. |
| [references/performance-observability-testing.md](references/performance-observability-testing.md) | Reviewing latency budgets, hot paths, and performance flags; required signals, audit-event fields, and decision explanations; the test matrix and property, state-machine, replay, and differential testing. |
| [references/change-security-operations.md](references/change-security-operations.md) | Reviewing rollout patterns, rollback, and config rollout; threat model, authorization, audit tamper resistance, and privacy; operational readiness, SLOs, manual repair, and incident review; ownership, documentation, onboarding, and organizational red flags. |
| [references/code-audit-and-artifacts.md](references/code-audit-and-artifacts.md) | Code is in scope, or you are writing the report: code-level green and red flags and patterns, every review-artifact template (including alternate column sets), and principal-engineer questions for the owner. |
