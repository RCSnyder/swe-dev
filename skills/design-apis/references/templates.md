# Output templates (adapt to scope)

Detail for [design-apis](../SKILL.md). Read for a standard or deep design, review, comparison, ADR, or migration deliverable.

## Design RFC / living design document

- Title, owner, status, date, decision requested, scope, evidence mode and stage.
- Problem, stakeholders/consumer jobs, desired outcome, goals/anti-goals, current baseline and costs, unknowns/assumptions.
- Context diagram: system boundary, source of truth, consumers, dependencies, trust/failure domains, ownership. Happy and failure sequences.
- Requirements and constraints: domain invariants, authority, SLO/cost/resource limits, deployment/compatibility, safety/privacy, known evidence.
- Metric hierarchy: metric, denominator/unit/window, baseline, target or TBD, guardrail, validation method, owner.
- Alternatives: no change/simple baseline, other viable option(s), tradeoffs, evidence, chosen design and why, revisit trigger.
- Contract: domain types and identifiers, operations with inputs/outputs, semantics/errors/effects, state transitions, consistency, idempotency, auth, limits, version; sample client/requests, representative negative/recovery case; machine-readable schema where appropriate.
- Risks: threat model, failure and concurrency, cognitive walkthrough, native/ML/agent special cases, mitigations, residual risk.
- Verification: tests by risk, workload, acceptance criteria, baseline comparison, actual results vs planned/not run.
- Integration and migration: old/new consumers, ownership, rollout/canary, abort, rollback/forward recovery, deprecation.
- Operations: monitoring/alerts, incident runbook, capacity/cost, support, ownership and update triggers.
- Open decisions, prioritized work, gates and verdict, references.

## Review report

Summary: verdict (BLOCK / REVISE / CONDITIONAL / READY FOR STAGE), stage, mode, release hold if applicable, top fix, strongest evidence-backed strength, scope/evidence limitations.

Evidence map: source/path/version, what inspected, what supports or contradicts, confidence, gaps. Include actual implementation vs stated intent.

Gate table: gate | status | evidence | next step/owner. Use N/A with reason; unknowns are visible.

Gradecard: lens | 0–4/U/N/A | confidence | evidence | stage adequacy. Count applicable, evidenced, unknown, and critical fails; never average away a blocker.

Findings ordered by impact: ID | severity/confidence | evidence location | violated property | concrete impact | fix | acceptance test | owner/effort if known. Include exact minimal examples/diffs when possible. Separate confirmed defects, risks, and hypotheses. State evidence-backed strengths and practices to preserve. Prioritized fix plan: now, next, later, dependencies, expected impact and verification; no invented estimates. Residual risks, untested items, sources and commands/results.

## Compare / ADR

Decision, status, context, requirements/anti-goals, baseline, alternatives, criteria and weights only if justified, evidence and uncertainty, chosen option, trade-offs, reversible experiment, migration, revisit trigger and owner. Hard constraints are feasibility gates, not weighted preferences. Include rejected alternatives and why. Mark assumptions; no false precision.

## Change / migration plan

Change summary; contract dimensions affected; affected versions/consumers; compatibility inventory and proof; old/new examples; migration order, dual-read/write or adapter when justified, data backfill and reconciliation; version/deprecation policy; test matrix; telemetry/guardrails, abort, rollback/forward recovery; owner/comms and exit criteria. Explicitly separate source, binary, wire, behavioral, operational and learned-convention implications.

## Operation card

Intent | principal/tenant/scope | inputs/units/default/limits | preconditions | output/postconditions/invariants | side effects/transaction | error/retry/unknown result | concurrency/idempotency | freshness/ordering | deadline/cancel/ownership | sensitive data | versions | observability | examples and tests.
