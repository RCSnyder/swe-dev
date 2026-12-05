# The Define–Explore–Plan–Do–Check–Generalize Loop

<!-- toc:start -->
## Contents

- [0. I Can](#0-i-can)
- [1. Define](#1-define)
- [2. Explore](#2-explore)
- [3. Plan](#3-plan)
- [4. Do It](#4-do-it)
- [5. Check](#5-check)
- [6. Generalize](#6-generalize)
<!-- toc:end -->

Full step guidance for [solve-stuck-problems](../SKILL.md), starting with the I Can step that makes progress possible. Each step lists its required moves and the questions to ask.

## 0. I Can

Stabilize effort and make progress possible.

Do not pretend the problem is easy. Do assume there is a productive next move.

Ask:

```text
What is the smallest useful thing I can do next?
What would count as progress in the next 10 minutes?
What part of the problem is under my control?
What signal would show I am no longer stuck?
```

Use when the user is stuck, overloaded, looping, anxious, or prematurely giving up.

## 1. Define

Turn the situation into a solvable problem.

Required moves:

- restate the problem in one sentence;
- separate current state from goal state;
- list knowns and unknowns;
- identify constraints and success criteria;
- identify who observes the outcome;
- choose a representation;
- name the deliverable.

Engineering examples:

```text
Bug: Under condition X, endpoint Y returns Z instead of expected W.
Design: We need an abstraction that supports A and B without breaking invariant C.
Incident: Metric M changed at time T for population P; candidate causes are C1, C2, C3.
Spec: The user-visible behavior is unclear for cases A, B, and C.
```

If the user asks for a solution but the problem is not defined, define it first.

## 2. Explore

Resist jumping directly into execution.

Ask:

```text
Is this routine or novel?
Which subparts are familiar?
What data is missing?
What representations could make the structure visible?
What limiting cases bound the answer?
What alternatives exist?
What would make this problem unnecessary?
What constraints might be negotiable?
What is the simplest model that preserves the core difficulty?
```

Use Explore to choose a direction, not to delay action forever.

## 3. Plan

Create the symbolic, structural, or operational solution before doing the mechanical work.

A strong SWE plan includes:

- target files, APIs, services, owners, or systems to inspect;
- candidate root causes or design options;
- invariants to preserve;
- tests, observations, or metrics to run;
- sequence of changes;
- rollback or escape hatch for risky work;
- expected result before execution;
- decision point for whether to continue, branch, or stop.

Keep Plan separate from Do it. Novices collapse these steps; disciplined solvers do not.

## 4. Do It

Execute the plan with scope control.

For software work, this may mean:

- inspect the relevant implementation;
- reproduce the bug;
- run the smallest diagnostic;
- make the smallest coherent edit;
- add or update the narrowest useful test;
- collect logs, traces, or metrics;
- write the draft spec or plan;
- produce the next artifact the team can inspect.

Do not broaden the task while executing unless the definition or evidence changes.

## 5. Check

Check internally and externally.

Internal checks:

- Did each step follow from the plan?
- Did we use all relevant knowns?
- Did we introduce a new assumption?
- Are units, types, invariants, contracts, and edge cases consistent?
- Does the plan satisfy the stated constraints?

External checks:

- failing case fails before and passes after;
- tests cover the intended behavior;
- no unrelated behavior changed;
- logs, traces, or metrics confirm expected movement;
- reviewer can map evidence to the claim;
- rollout or monitoring catches regressions.

A check that verifies only a proxy does not prove the target behavior unless the proxy-target link is justified.

## 6. Generalize

Extract reusable learning.

Ask:

```text
What pattern did this problem instantiate?
What representation made it easier?
What assumption caused delay?
What verifier caught the risk?
What new smallest-unsolved problem should we try next?
What should we document, test, automate, or avoid next time?
Can this become a checklist, invariant, lint rule, runbook, template, dashboard, or design principle?
```

Do not skip Generalize after a difficult problem. This is where problem solving becomes engineering maturity.
