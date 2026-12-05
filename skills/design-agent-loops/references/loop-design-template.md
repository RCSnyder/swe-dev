# Loop Design Template

<!-- toc:start -->
## Contents

- [Definition Of Done](#definition-of-done)
- [Loop Model](#loop-model)
- [Convert Lifecycle Labels Into Claims](#convert-lifecycle-labels-into-claims)
- [Build A Named State Machine](#build-a-named-state-machine)
<!-- toc:end -->

Use this template for a durable, consequential, scientific, or self-improving
loop. Omit sections that do not apply; do not fill them with generic prose.

```markdown
# Loop Design

## Classification
class / autonomy horizon / side-effect level

## Invariants
MUST NEVER:
MUST EVENTUALLY:

## Loop Contract
trigger / goal / state / capabilities / budget / terminal states

## State Machine
...

## Evidence Gates
| Claim | Evidence | Discriminates | Freshness | Trust |
|---|---|---|---|---|

## Traceability
IDs, typed edges, invalidation rules

## Failure Routing
| Failure | Route |
|---|---|

## Authority
effect boundary and delegated capabilities

## Self-Improvement
only if applicable

## Residual Risk
what the evidence still does not establish

## Minimal Implementation
smallest code/data structures needed
```

## Definition Of Done

Before returning, answer:

1. What is the authoritative state?
2. What exact evidence promotes each consequential state?
3. What source/configuration state does that evidence cover?
4. What makes it stale?
5. Which failure routes to which upstream artifact?
6. How does the system resume after interruption?
7. What are its hard budgets and terminal states?
8. Which external effects require stronger authority?
9. If it self-improves, what remains outside the candidate's control?
10. What important claim is still only a proxy for real-world intent?

Put unanswered questions under `Residual Risk` rather than silently assuming
them away.

## Loop Model

A useful loop model is:

```text
L = trigger
  + goal
  + durable state
  + capabilities
  + verifier policy
  + recovery policy
  + budget
  + terminal states
  + authority policy
```

If one is consequential and implicit, the design is incomplete.

## Convert Lifecycle Labels Into Claims

Replace vague labels:

```text
implemented
tested
reviewed
safe
ready
done
```

with claims that can be checked.

Example:

```text
AC-17:
"Malformed requests are rejected before persistence."
```

For each claim define an evidence contract:

```yaml
claim: AC-17
required_evidence:
  - kind: bug-contrast-test
  - kind: regression-suite
source_binding:
  commit: <hash>
  environment: <digest>
invalid_alternative:
  known_bad_state: <hash>
invalidation:
  - relevant_source_change
  - test_change
  - verifier_change
trust:
  verifier: <tool/version>
```

The exact schema can differ. Preserve the semantics.

## Build A Named State Machine

Example:

```text
INTAKE
→ SPECIFIED
→ EXECUTING
→ CANDIDATE
→ VERIFIED
→ RELEASE_READY
→ DEPLOYED
→ OBSERVED
→ CLOSED
```

Add explicit non-success states:

```text
BLOCKED
NEEDS_HUMAN
REJECTED
BUDGET_EXHAUSTED
QUARANTINED
ROLLED_BACK
SUPERSEDED
```

For each consequential transition specify:

```yaml
from:
to:
requires:
  evidence: []
  authority: []
freshness:
side_effect:
rollback:
on_failure:
```

The state store owns lifecycle truth. Agent text does not.
