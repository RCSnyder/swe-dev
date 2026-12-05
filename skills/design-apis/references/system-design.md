# System discovery and design

Detail for [design-apis](../SKILL.md). Read for any nontrivial design or system review: goals, baselines, the metric tree, boundary derivation, and the ML system design adaptation.

## Adaptation of the ML system design lifecycle

Babushkin and Kravchenko (Manning, 2025) emphasize problem discovery, preliminary research, a living design document, goals/anti-goals, metrics, data, validation, baselines, error analysis, integration, monitoring, serving, ownership and maintenance. Translate these into interface engineering, not a literal claim that the authors prescribe these API-specific rules. Their companion repository also contains an ML review skill; use it alongside this skill when the larger system is ML. Sources: [book](https://www.manning.com/books/machine-learning-system-design), [chapter outline](https://livebook.manning.com/learn/machine-learning-system-design), [companion](https://github.com/ML-SystemDesign/MLSystemDesign), [review skill](https://github.com/ML-SystemDesign/MLSystemDesign/tree/main/skills/ml-system-design-review).

| Book theme | Interface engineering adaptation | Artifact |
|---|---|---|
| Is there a problem? | Identify job, business outcome, cost of current pain; consider no API | Problem statement, anti-goals |
| Preliminary research | Inventory systems, consumers, conventions, alternatives, precedent | Context and evidence map |
| Living design document | Record choices, tradeoffs, uncertainties and changes | ADR/RFC, ownership |
| Metrics and losses | Outcome metrics, task success, guardrails and operational budgets | Metric tree |
| Dataset | Representative calls, consumer journeys, payloads, errors, version distribution; privacy-safe collection | Workload corpus |
| Validation schema | Holdout consumers, versions, realistic traffic and failures; avoid fitting only to examples | Evaluation plan |
| Baseline | Existing behavior/no interface/simple implementation, then compare | Baseline benchmark |
| Error analysis | Classify integration failures, user confusion, latency and policy errors by cohort | Prioritized error taxonomy |
| Pipeline/features | Map data provenance, stages, schema, dependencies and lifecycle; only expose meaningful concepts | Sequence/dataflow and contracts |
| Reporting | Compare outcome, effort, cost, risk with uncertainty | Decision report |
| Integration | Consumer contract, migration, dependency/ownership boundaries | Integration plan |
| Monitoring/serving | SLO, capacity, observability, error budget, incident/rollback | Runbook |
| Maintenance | Versioning, support, deprecation, stewardship | Lifecycle policy |

## Context interview and evidence map

Use information already available. A useful question changes a design decision; avoid a questionnaire where conditional reasoning suffices.
- Why: what outcome, who benefits, how much pain, what is explicitly excluded, what happens without change?
- Who: human developers (novice/expert), SDK/codegen, batch, agents, external partners, older clients; who owns data and authority?
- Where: process/machine/network/trust boundary; system of record; dependency DAG; failure domains; deployment topology and release cadence.
- When: transaction, event time vs processing time, consistency, business deadlines, lifecycle and compatibility horizon.
- How much: real or assumed volume, burstiness, payload sizes, concurrent work, budget, latency/availability SLO, risk and regulatory constraints. Mark unknown numbers, do not invent them.
- Evidence: docs, implementation, callers, tests, telemetry, schema and version history, consumer feedback, incidents, official standards. Keep path/line/command/result and inference level; distinguish docs/code/tests/observed production. A design doc is intent, not proof; a test proves its exercised behavior only.

## Derive the boundary

Start from consumer job stories: actor, context, goal, success, time horizon, failure/recovery. Model bounded context, ubiquitous language, values vs entities, commands/queries/events, state/transition graph, invariants, authoritative writes, transactions and capability limits. Assign each invariant to an owner that can enforce it. Avoid distributing invariants across consumers unless the protocol explicitly makes that safe. Draw a context diagram with trust and fault boundaries; sequence at least one happy path and failure.

Compare boundary alternatives: no new interface; direct local function; existing service extension; facade; separate service; event stream; batch; agent task tool. Evaluate coherence, number of round trips, independent deployment, security, storage, coupling, migration, cognitive overhead, failure modes and cost. A microservice is not a default. Use ADR: decision, status, constraints, options, evidence, rejected reasons, reversibility, revisit trigger. Favor the smallest viable change under known constraints; a narrow façade may coexist with a lower-level interface.

## Metric hierarchy

Define metric + population + unit + denominator + window + collection point + target + guardrail + owner. Example: primary outcome is successful delivery of user task without duplicate effect (not raw 2xx); supporting signals task success, first integration time, retries, error recovery, contract errors, p95/p99 latency, saturation, cost per completed task. For agents add exact policy compliance and correct final state; for ML add quality slices, coverage/abstention, staleness and online harm. Use countermetrics (e.g. throughput vs correctness, fewer calls vs excessive responses, latency vs freshness). Compare baseline on same workloads; record selection bias and uncertainty. Do not invent target values; derive from business impact, observed baseline or explicit stakeholder agreement.

Useful estimates: Little's law L = lambda W in a stable system, with consistent time units and population; not a tail latency guarantee. Estimate egress bytes/request × successful/attempt rate × period; retries, fanout and cache misses amplify work. Compute end-to-end budgets including client, queue, dependencies and serialization. Measure tail distributions under representative load; don't add p99s as if they were independent deterministic budgets.

## Design stages

Exploration: validate problem, goals, alternatives, key assumptions and cheapest experiment. Prototype: executable consumer examples, state and failure semantics, baseline, test of highest risk. Pre-release: contract coverage, security/compatibility, operational thresholds, migration, rollback. Production: monitor real use, incidents and drift; minimize disruption. Migration: inventory versions and callers, prove mixed-version operation, reversible steps, deprecation criteria. Defer nonessential work explicitly, with owner and trigger. A high-risk prototype still requires isolation, no real destructive effects, and appropriate privacy.

## Prioritization

Rank by impact × exposure and urgency, not issue count; distinguish measured vs estimated. First fix irreversible unsafe behavior, then high-impact contract gaps, then low-cost high-leverage friction. If evidence is weak but impact high, prioritize a targeted probe. Record what works and what must be preserved. Keep a decision log and update when assumptions fail, SLO breaches recur, consumer cohort shifts, dependencies change, or new evidence overturns a rule.
