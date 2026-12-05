# Worked Micro-Example

A debugging and incident problem for [solve-stuck-problems](../SKILL.md). Incidents take the deep path, so this answer fills the full mode template rather than the compact default shape.

Input:

```text
The API is flaky and I don't know where to start.
```

Output pattern:

```text
Running: Debugging / incident problem.
Topology: hypothesis tree + evidence table.

## 0. I Can
The smallest useful move is to make "flaky" observable.

## 1. Define
Problem: Some API requests fail intermittently, but the failure mode, scope, and trigger are not yet known.
Knowns: API failures exist by report.
Unknowns: endpoint, error code, time window, affected users, deploy correlation, dependency correlation.
Success criteria: identify a reproducible symptom or isolate a likely cause with evidence.
Representation: timeline + endpoint/error table.

## Problem-Space Spec
Initial state: vague intermittent failure report.
Goal state: clustered symptom or tested cause.
Objects: requests, endpoints, status codes, deploys, dependencies, regions, versions.
Operators: group logs, compare timelines, trace one failed request, test candidate dependency.
Constraints: avoid broad code changes until a cause is distinguished.
Verifier: a diagnostic that separates at least two plausible causes.

## 2. Explore
Use H7 — verify the problem exists, H8 — change representation, and H14 — trace forward/backward.

## 3. Plan
Collect the last 24h of failed requests grouped by endpoint, status, region, version, and dependency error. Compare against deploy and dependency timelines.

## 4. Do It
Run the grouping query or inspect logs/traces for the smallest failing cluster.

## 5. Check
A useful result distinguishes random noise from a concentrated failure pattern. If failures cluster after deploy D or dependency E, test that hypothesis next.

## 6. Generalize
If resolved, add a dashboard panel or runbook query that makes future "flaky" reports immediately concrete.
```
