# Getting Unstuck

<!-- toc:start -->
## Contents

- [Heuristic Intervention Template](#heuristic-intervention-template)
- [Heuristic Cards](#heuristic-cards)
- [Block Finder](#block-finder)
- [Failure Taxonomy](#failure-taxonomy)
- [Creative Problem-Solving Cycle](#creative-problem-solving-cycle)
<!-- toc:end -->

Detail for [solve-stuck-problems](../SKILL.md). When progress stops, fill in the intervention template and pick a heuristic card. If no card helps, classify the block or label the failure, then recycle through Define or Explore.

## Heuristic Intervention Template

Use when the user says they are stuck.

```text
## Stuck Point
Where progress stopped:

## Obstacle Type
[definition / representation / missing data / false constraint / too much scope / weak plan / bad verifier / emotional overload / group process]

## Heuristic To Try
Chosen card:
Why this card:

## 10-Minute Move
Exact next action:
Expected information:
Stop condition:

## If It Fails
Next heuristic:
Recycle step:
```

---

## Heuristic Cards

Use these when the user is stuck, the direct plan fails, the problem is ambiguous, or multiple paths are available.

| # | Heuristic card | SWE adaptation | Use when |
|---|---|---|---|
| H1 | Simplify and test limits | Shrink the repro, remove variables, test empty/single/max cases, bound outputs. | The full case is too large. |
| H2 | Check specification level | Decide whether the problem has too little information, too many constraints, or contradictory requirements. | The task feels impossible or underspecified. |
| H3 | Map to a known problem | Find a similar bug, pattern, architecture, algorithm, incident, or migration. | The problem feels new but may not be. |
| H4 | Generalize the local case | Replace details with a broader model: state machine, queueing, caching, consistency, ownership, lifecycle. | The local instance is confusing. |
| H5 | Substitute concrete values | Use example inputs, fake data, toy configs, concrete users, or a single request trace. | Abstractions are hiding behavior. |
| H6 | Use relative quantities | Compare ratios, deltas, orders of magnitude, error rates, latency multipliers, or before/after effects. | Exact values are hard but comparisons are enough. |
| H7 | Verify the problem exists | Confirm the symptom, scope, owner, severity, and evidence before fixing. | The request may be based on assumption or noise. |
| H8 | Change representation | Convert prose into a diagram, table, timeline, call graph, state chart, dependency graph, matrix, or trace. | You cannot see the structure. |
| H9 | Question constraints | Ask whether deadlines, tolerances, API limits, compatibility requirements, or purity goals are real. | A stated constraint makes the solution brittle. |
| H10 | Solve a solvable subpart | Finish the part that can be proven, tested, or clarified; use it to unlock the rest. | The whole problem is blocked. |
| H11 | Improve group process | Slow down, listen, separate roles, capture objections, preserve morale, and avoid premature dominance. | The problem is social or collaborative. |
| H12 | Use plus-minus-interesting | For each option, list benefits, defects, and adaptable ideas before judging. | Options are being dismissed too quickly. |
| H13 | Alternate zoom levels | Move between system overview and deep inspection of one component. | You are lost in details or hand-waving globally. |
| H14 | Work forward and backward | Start from inputs and simulate forward; then start from desired output/failure and trace backward. | Causality or implementation path is unclear. |
| H15 | Incubate deliberately | Pause after writing the current state, next hypothesis, and return trigger. | Continued effort is producing noise. |
| H16 | Expose hidden assumptions | List assumed constraints, unused facts, ignored edge cases, and beliefs smuggled into the plan. | The argument or solution keeps failing mysteriously. |
| H17 | Use metacognitive control | Ask: What am I doing? Why? How will this help? What changed since the last step? | Activity has become motion without progress. |
| H18 | Return to fundamentals | Re-derive from invariants, contracts, types, data flow, protocol semantics, math, or user intent. | Framework details are obscuring first principles. |
| H19 | Guess, then verify | Make a labeled hypothesis or candidate answer, then test it aggressively. | You have a hunch but no proof yet. |
| H20 | Ask for minimal help | Request one hint, missing fact, domain check, or review question; do not outsource the whole solve. | You are blocked by missing context or expertise. |

Heuristics are not guarantees. They are controlled ways to create a new productive path.

---

## Block Finder

If none of the heuristic cards helps, classify the block.

```text
Representation block: The structure is hidden or badly modeled.
Specification block: The goal, constraints, or success criteria are unclear.
Knowledge block: Required domain knowledge is missing or wrong.
Search-control block: The solver is continuing, branching, or stopping at the wrong time.
Verifier block: The check does not test the target behavior.
Constraint block: A false or conflicting constraint is making the problem impossible.
Artifact block: The solution state is too large or unstable to track mentally.
Social block: Ownership, incentives, communication, or group dynamics block progress.
Emotional block: anxiety, frustration, fear, fatigue, sunk cost, or perfectionism is distorting judgment.
Tooling block: permissions, environment, observability, CI, or deploy tooling prevents progress.
```

Then choose the matching repair:

- change representation;
- ask for missing knowledge;
- narrow scope;
- split roles;
- create a toy version;
- run a controlled experiment;
- take a deliberate break;
- redefine the problem;
- improve observability;
- ask for minimal help.

---

## Failure Taxonomy

When a solution attempt fails, label the failure.

```text
Undefined problem
Wrong goal state
Hidden assumption
False constraint
Bad representation
Premature execution
Over-broad search
Under-exploration
Overthinking
Lost artifact state
Unsupported analogy
Local optimum
Verifier checks proxy only
No regression guard
Unbounded blast radius
Unclear owner
No rollback path
External content treated as instruction
```

A named failure is easier to repair than a vague feeling of being stuck.

---

## Creative Problem-Solving Cycle

Use this when the problem is novel, anomalous, or ill-defined.

```text
Formulate: What exactly is the problem class?
Represent: What structure makes the problem tractable?
Manipulate: What operations can transform the current state toward the goal?
Evaluate: What makes a candidate solution valid, useful, safe, or elegant?
```

Add divergence only when the problem needs it. Generate multiple options before judging, then converge using explicit criteria.
