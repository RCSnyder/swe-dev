# Plan Audit and Verifiers

Detail for [solve-stuck-problems](../SKILL.md). The plan audit checks whether a plan is complete (every subgoal and constraint covered) and executable (the next actor can perform each step with the available tools and permissions). It does not prove the claims a plan rests on; for that, use [verify-claims](../../verify-claims/SKILL.md).

## Plan Audit Template

Use when the user already has a plan.

```text
## Plan Summary

## Problem-Space Fit
Initial state:
Goal state:
Operators:
Constraints:
Verifier:

## Plan Quality
| Criterion | Assessment | Repair |
|---|---|---|
| Completeness | | |
| Executability | | |
| Adequacy | | |
| Representation | | |
| Generalization | | |
| Efficiency | | |
| Safety | | |
| Observability | | |

## Step-Level Critique
| Step | Risk | Missing evidence | Suggested change |
|---|---|---|---|

## Verdict
[Ready / ready with repairs / needs redefinition / unsafe to execute]
```

---

## Plan Quality Criteria

Audit plans using these criteria:

| Criterion | Question |
|---|---|
| Completeness | Does the plan cover every required subgoal and constraint? |
| Executability | Can the next actor actually perform the steps with available tools and permissions? |
| Optimality / adequacy | Is it good enough for the stakes, or unnecessarily expensive? |
| Representation | Does the representation expose the important structure? |
| Generalization | Will the result teach something reusable or only patch one case? |
| Efficiency | Is the reasoning and execution budget proportional to the problem? |
| Safety | Does the plan preserve invariants, trust, security, and rollback options? |
| Observability | Will we know whether the action worked? |

---

## Step-Level Critique

For non-trivial problems, critique the process, not just the final answer.

Use this table when rigor is useful:

```text
| Step | Move | Why this move? | Evidence used | Risk | Continue / Branch / Backtrack / Stop |
|---|---|---|---|---|---|
```

Process critique catches errors earlier than outcome-only critique. It is especially useful when the final answer can look plausible despite a wrong intermediate representation, assumption, or search choice.

---

## Verifier Bank

Choose verifiers appropriate to the problem.

| Claim type | Better verifier |
|---|---|
| Bug fixed | Repro fails before, passes after; regression test captures the failing condition. |
| Behavior preserved | Contract tests, golden cases, compatibility checks, edge-case review. |
| Performance improved | Before/after benchmark under comparable load and inputs. |
| Root cause identified | Controlled test distinguishes the proposed cause from plausible alternatives. |
| Design is simpler | Fewer states, paths, concepts, dependencies, or operational modes under defined criteria. |
| Spec is complete | User-visible cases mapped to acceptance criteria and negative cases. |
| Migration is safe | Staged rollout, invariant checks, rollback path, monitoring. |
| Reliability improved | Alert/metric tied to failure mode, fault injection or recovery test where feasible. |
| Security risk reduced | Threat model path closed and regression test or review confirms no equivalent bypass. |
| Team learned | Runbook, checklist, postmortem action, lint, test, or template prevents recurrence. |
| Problem-solving skill improved | The solver can apply the representation and heuristic to a new problem without being handed the answer. |
