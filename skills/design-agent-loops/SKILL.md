---
name: design-agent-loops
description: "Designs and audits recurring agent, CI/release, and autonomous-science loops as small, testable control systems. Use when work repeats, persists across sessions, or acts on the world and needs a loop contract, safety and liveness invariants, a named state machine, promotion gates (staging, canary, approval) or other source-bound evidence gates, requirement-to-code traceability and invalidation, failure routing and rollback, budgets and stop rules, effect-boundary authority, or admission gates for self-improvement. Not for one-shot coding, auditing a codebase a loop already produced (audit-accreted-systems), getting unstuck on one problem (solve-stuck-problems), judging whether one specific change is justified (assure-consequential-changes), designing the tools and APIs an agent calls (design-apis), or writing the prompts and instructions it reads (write-agent-instructions)."
argument-hint: "The workflow or loop to design, audit, or harden, and what it is allowed to do"
---

# Design Agent Loops

Use this skill to turn an autonomous-agent idea into a **small, explicit control design that can be tested**.

Use this skill when the engineering problem includes a recurring process:

> What should happen next, what evidence is enough to continue, what state must
> survive, and when should the system stop or ask a human?

The goal is not maximum autonomy. It is the smallest amount of autonomy that is
justified by trustworthy evidence.

## Invariants

1. **The model proposes; it does not own lifecycle truth.** A statement such as "done", "safe", or "verified" is a claim, not evidence, and the state store, not agent text, owns lifecycle state.
2. **Write the contract before the agents.** Trigger, goal, authoritative state, allowed actions, budget, terminal states, escalation, and the MUST NEVER and MUST EVENTUALLY invariants come first; a consequential element left implicit makes the design incomplete.
3. **Gate every transition on evidence** that is fresh, source-bound, relevant to the claim, and explicit about the invalid alternative it rules out.
4. **Never upgrade evidence beyond its semantic reach.** A proof that code satisfies a spec does not show that the spec is the intended behavior; challenge the intent-to-spec edge separately.
5. **Evidence is valid for a state, not forever.** Invalidate dependent evidence when what it covered changes; keep old receipts for audit, mark them stale, and never rewrite history.
6. **Route failures instead of retrying blindly.** Send each failure to the layer that is probably wrong and recover from the earliest invalidated checkpoint.
7. **Retry only when something material changed** (evidence, hypothesis, decomposition, tool, skill, context, or authorization) and within hard budgets; otherwise stop or escalate.
8. **Prompts are not access control.** High-impact or irreversible effects pass an external authority boundary that lives outside the agent's editable reasoning path.
9. **Admit self-improvement transactionally.** The candidate never controls the authority root, audit root, evidence schema, or verifier-change process that judges it.
10. **Repository truth is not world truth.** Internal success is not proof of customer value, scientific truth, or policy legitimacy, and a completed run does not show that a research loop reasoned scientifically.

## Loop classes

Choose the smallest class that fits:

| Class | Use |
|---|---|
| 0 | One-shot/local/reversible: normal engineering, no loop framework |
| 1 | Repeated bounded task: goal + verifier + retry budget + stop |
| 2 | Long-running autonomy: durable state + gates + recovery + audit |
| 3 | Self-improving/high-impact: protected kernel + candidate admission + lineage |

Reject autonomy theater. If a deterministic script or CI job solves the problem, prefer it.

Use class 2 or 3 when any of these are true:

- work persists across sessions or agents;
- completed obligations must remain valid after later changes;
- the system changes requirements, specifications, proofs, tools, or workflows;
- failures may route backward into design or intent;
- external effects need authorization, rollback, or replay;
- a scientific claim must be supported by a reproducible epistemic trace;
- a candidate may change the process that evaluates it.

Do not produce a seven-layer architecture, a semantic graph, or a research
survey when a test, reproduction, design decision, or short checklist is enough.

One-shot work, including getting unstuck on a single problem, belongs to [solve-stuck-problems](../solve-stuck-problems/SKILL.md). Judging whether one specific change is still justified belongs to [assure-consequential-changes](../assure-consequential-changes/SKILL.md). Designing the tools, APIs, or MCP surface an agent calls belongs to [design-apis](../design-apis/SKILL.md), and writing the prompts and instructions it reads belongs to [write-agent-instructions](../write-agent-instructions/SKILL.md).

## Workflow

1. **Classify the loop** with the table above and design only what that class needs.
2. **Write the contract before the agents.**
   Capture:

   ```text
   Trigger:
   Goal:
   Authoritative state:
   Allowed actions:
   Budget:
   Terminal states:
   Escalation:
   ```

   Then define:

   ```text
   MUST NEVER:
   MUST EVENTUALLY:
   ```

   These are the first safety/liveness invariants.
   Check the contract against the full loop model in [references/loop-design-template.md](references/loop-design-template.md); if any element is consequential and implicit, the design is incomplete.
3. **Convert lifecycle labels into claims with evidence contracts.** Replace `implemented`, `tested`, `reviewed`, `safe`, `ready`, and `done` with claims that can be checked, and give each claim an evidence contract: required evidence, source binding, the invalid alternative it rules out, invalidation triggers, and verifier trust. Read [references/loop-design-template.md](references/loop-design-template.md) for the example and the schema.
4. **Test evidence quality.** Every gate's evidence must be admissible, discriminating, and credited only with its semantic reach.
   For repair work, a useful check is:

   ```text
   known-bad state → should fail
   candidate state → should pass
   known-good/gold state → should pass, when available
   ```

   A test that passes everywhere is not strong evidence of the repair.
   Read [references/traceability-and-verification.md](references/traceability-and-verification.md) for the full questions and the semantic-reach table.
5. **Build a named state machine** with explicit non-success states such as `BLOCKED`, `NEEDS_HUMAN`, `REJECTED`, `BUDGET_EXHAUSTED`, `QUARANTINED`, `ROLLED_BACK`, and `SUPERSEDED`, and give each consequential transition its evidence, authority, freshness, side effect, rollback, and failure handling.
   The state store owns lifecycle truth. Agent text does not.
   Read [references/loop-design-template.md](references/loop-design-template.md) for the example lifecycle and the transition schema.
6. **Make traceability and invalidation operational.** Use stable IDs only where the value survives lifecycle change, and state what each kind of change invalidates. Read [references/traceability-and-verification.md](references/traceability-and-verification.md) when the loop needs impact analysis, stale-evidence invalidation, selective re-verification, or release reconstruction.
7. **Route failures to the responsible layer.**
   Use failure-directed recovery instead of generic retry.

   | Observation | Route |
   |---|---|
   | build/type error | implementation |
   | local regression | implementation/design |
   | architecture cannot preserve invariant | design |
   | proof exposes false/inadequate invariant | specification/design |
   | formalization contradicts accepted examples | intent/specification |
   | validation passes on known-bad state | verifier/test design |
   | model/code behavior disagree | model/instrumentation |
   | field behavior contradicts value hypothesis | discovery/intent |
   | action lacks authority or rollback | authorization |
   | retry repeats same state/strategy | stop/escalate/reframe |

   Checkpoint at semantically meaningful boundaries. Recover from the earliest invalidated checkpoint.
8. **Match verifier strength to risk.**
   Use the least expensive verifier that reaches the claim. Add stronger evidence
   only when consequence, uncertainty, or reversibility justifies it.
   Read [references/traceability-and-verification.md](references/traceability-and-verification.md) for the verification portfolio and the proof-grounded mapping.
9. **Control authority at the effect boundary.**
   Prompts are not access control.

   Prefer:

   ```text
   agent proposal
   → structured intent
   → policy + current-state check
   → capability/effect gate
   → external action
   → durable receipt
   ```

   Use:

   - least privilege;
   - expiring/revocable capabilities;
   - idempotency;
   - replay protection;
   - cancellation semantics;
   - isolation;
   - explicit irreversible-action policy.

   For critical effects, enforcement must live outside the agent's editable reasoning path.
10. **Budget and stop.**
    Track at least:

    - wall time;
    - model/tool cost;
    - attempts;
    - branches;
    - external effects.

    A retry is justified only if something material changed:

    ```text
    new evidence
    new hypothesis
    new decomposition
    new tool
    new skill
    new context
    new authorization
    ```

    Otherwise stop or escalate.
11. **Add self-improvement only when needed.** Read [references/self-improvement.md](references/self-improvement.md) before the loop may change its own memory, skills, tools, workflow, verifier, or model.
12. **Separate repository truth from world truth.** Where the loop is product- or world-facing, attach a falsifiable field hypothesis, and for a multi-artifact release certify relationships, not just files; read [references/traceability-and-verification.md](references/traceability-and-verification.md). For autonomous research, experiment-as-code, laboratory, or simulation loops, read [references/scientific-loop-template.md](references/scientific-loop-template.md).
13. **Check the Definition of Done** in [references/loop-design-template.md](references/loop-design-template.md) before returning. When auditing an existing loop, answer those questions for the loop as built and report each gap.

## Output

For a concrete design, read the [Loop Design Template](./references/loop-design-template.md)
and return only the sections that apply. Keep unanswered questions under
`Residual Risk`; do not silently assume them away.

```text
Classification: class / autonomy horizon / side-effect level
Invariants: MUST NEVER / MUST EVENTUALLY
Loop Contract: trigger / goal / state / capabilities / budget / terminal states
State Machine:
Evidence Gates: claim / evidence / discriminates / freshness / trust
Traceability: IDs, typed edges, invalidation rules
Failure Routing: failure -> route
Authority: effect boundary and delegated capabilities
Self-Improvement: only if applicable
Residual Risk: what the evidence still does not establish
Minimal Implementation: smallest code/data structures needed
```

For a class 1 loop, the contract, the verifier, the retry budget, and the stop condition are enough.

## References

| File | Read when |
|---|---|
| [references/loop-design-template.md](references/loop-design-template.md) | Writing the design document; recording the full loop model, claim evidence contracts, the example lifecycle, or transition schemas; checking the Definition of Done |
| [references/traceability-and-verification.md](references/traceability-and-verification.md) | Setting evidence-quality rules, traceability IDs, invalidation, the verification portfolio, field hypotheses, or relational release certification |
| [references/self-improvement.md](references/self-improvement.md) | The loop may change its own memory, skills, tools, workflow, verifier, or model |
| [references/scientific-loop-template.md](references/scientific-loop-template.md) | The loop does autonomous research, experiment-as-code, laboratory, or simulation work |
| [references/prior-art.md](references/prior-art.md) | Novelty, literature, or architectural rationale: why the rules exist and how an architecture compares with prior work |

For novelty, literature, or architectural rationale, read [prior-art.md](./references/prior-art.md). Do not load that reference merely to complete an ordinary design.
