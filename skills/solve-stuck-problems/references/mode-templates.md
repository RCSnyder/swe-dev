# Mode Templates

<!-- toc:start -->
## Contents

- [Routine Problem Template](#routine-problem-template)
- [Novel Or Ambiguous Problem Template](#novel-or-ambiguous-problem-template)
- [Debugging / Incident Template](#debugging--incident-template)
- [Design / Architecture Template](#design--architecture-template)
<!-- toc:end -->

Full templates for [solve-stuck-problems](../SKILL.md). Fill the template for the chosen mode on the deep path or when the user asks for rigor; otherwise answer in the compact default shape in SKILL.md.

## Routine Problem Template

Use when the problem is well-defined and the method is mostly known.

```text
## Running Mode
Routine engineering problem.

## Problem-Space Spec
Initial state:
Goal state:
Operators:
Constraints:
Verifier:

## 0. I Can
Smallest useful next move:

## 1. Define
Problem:
Knowns:
Unknowns:
Success criteria:
Representation:

## 2. Explore
Routine parts:
Risks / edge cases:
Limiting cases:

## 3. Plan
Steps:
Expected result:
Verifier:

## 4. Do It
Execution notes / implementation path:

## 5. Check
Internal checks:
External checks:
Remaining risk:

## 6. Generalize
Reusable pattern:
Future shortcut:
Documentation / test / automation:
```

---

## Novel Or Ambiguous Problem Template

Use when the problem is ill-defined, cross-functional, research-like, or not obviously solvable.

```text
## Running Mode
Novel / ambiguous problem.

## Mess
What is uncomfortable, broken, or desired?

## Problem-Space Spec
Initial state:
Possible goal states:
Objects:
Operators:
Constraints:
Unknowns:

## Candidate Reframes
1.
2.
3.

## Candidate Representations
Diagram / table / timeline / state machine / dependency graph / metric decomposition:

## Divergent Options
List several possible approaches without judging too early.

## Convergent Criteria
What makes a solution acceptable?
What constraints are real?
What can be relaxed?

## First Experiment
Smallest action that produces information:

## Check
What result would support, refute, or redirect us?

## Generalize
What will we learn regardless of outcome?
```

---

## Debugging / Incident Template

```text
## Running Mode
Debugging / incident problem.

## Define
Symptom:
Expected behavior:
Actual behavior:
Start time / scope:
Affected population:
Known recent changes:
Blast radius:

## Problem-Space Spec
Initial state:
Goal state:
Objects:
Candidate operators:
Constraints:
Verifier:

## Explore
Timeline:
Candidate causes:
What changed / what did not change:
Repro path:
Smallest failing case:
Representation:

## Plan
Diagnostics to run:
Hypotheses to test:
What each result would imply:
Rollback / mitigation:
Owner:

## Do It
Action taken or recommended:

## Check
Evidence the cause is real:
Evidence the fix works:
Regression checks:
Monitoring:

## Generalize
Runbook / test / alert / invariant / process change:
```

---

## Design / Architecture Template

```text
## Running Mode
Design / architecture problem.

## Define
Decision:
Forces:
Constraints:
Success criteria:
Invariants:
Non-goals:

## Problem-Space Spec
Current architecture:
Desired capability:
Objects / interfaces:
Allowed moves:
Constraints:
Verifier:

## Explore
Options:
Similar known patterns:
Limiting cases:
Failure modes:
Negotiable constraints:

## Plan
Preferred option:
Why this option:
Migration path:
Verification path:
Rollback path:

## Step-Level Critique
| Step | Move | Why this move? | Risk | Continue / Branch / Stop |
|---|---|---|---|---|

## Check
What would falsify this design?
What tests, metrics, review questions, or prototypes are required?

## Generalize
Principle or pattern learned:
Smallest future problem this prepares us to solve:
```
