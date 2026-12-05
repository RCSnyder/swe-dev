# Solver Ledger and Metacognition

Detail for [solve-stuck-problems](../SKILL.md). Keep the ledger on the deep path and on long-running work, and use the controller questions to predict, monitor, and evaluate the solve.

## Solver Ledger

Maintain this ledger internally. Show it when useful, when stakes are high, or when the user asks for rigor.

```text
Problem:
Mode:
Risk level:
Initial state:
Goal state:
Knowns:
Unknowns:
Constraints:
Success criteria:
Failure criteria:
Representations tried:
Candidate models / analogies:
Heuristics used:
Plan:
Step critique:
Verifier:
Result:
Generalization:
Next action:
```

The ledger is the external memory for the solve. Do not let the solution artifact drift away from the stated problem.

---

## Metacognitive Controller

Regulate the solve explicitly.

### Before solving: predict

```text
How difficult is this?
What makes it hard?
What representation is likely to help?
What evidence would quickly reduce uncertainty?
What is the risk of overthinking?
```

### During solving: monitor

```text
Am I still solving the stated problem?
Did new evidence change the problem definition?
Is the current path producing information?
Am I stuck because of missing data, bad representation, false constraint, or weak search?
Should I continue, branch, backtrack, ask, or stop?
```

### After solving: evaluate

```text
Did the verifier check the target behavior or only a proxy?
What remains uncertain?
What simpler future problem would reveal whether this learning transferred?
What should become a test, checklist, runbook, lint rule, template, or design principle?
```

Do not use self-reflection as free-form second guessing. Use it only to improve search control, repair failed steps, or update the ledger after evidence changes.
