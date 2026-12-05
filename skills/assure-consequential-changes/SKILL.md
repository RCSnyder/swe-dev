---
name: assure-consequential-changes
description: "Decides whether a consequential change is still justified by current evidence, authority, and recoverability. Use when a migration, upgrade, replacement, schema or protocol change, branch merge, successor release, model, spec, verifier, or policy change, or agent self-modification may have left earlier tests, proofs, approvals, or assurances stale; returns a scoped verdict and the cheapest next evidence. Not for routine reversible edits, auditing a system's design and failure handling (audit-critical-systems), claims with no predecessor (verify-claims), designing recurring loops and release pipelines (design-agent-loops), or designing an interface and its versioning or deprecation policy (design-apis)."
argument-hint: "The change (diff, PR, release, migration plan, or commit range), what it replaces, and any evidence, authority, or rollback constraints"
context: fork
background: false
---

# Assure Consequential Changes

Use this skill when the difficult part of a change is **continuity of justification** rather than ordinary implementation correctness.

The core question is:

> Given what changed, which prior claims and evidence still apply, what became stale or contradicted, what authority is justified now, can we still correct the result if wrong, and what is the smallest credible next step?

The goal is not to create assurance theater or a universal risk score. The goal is to make the smallest decision-relevant chain explicit:

`change -> affected claims -> evidence applicability -> authority -> recoverability -> next justified action`

## Running isolated
This skill runs in a fresh subagent where the client supports it (Claude Code, VS Code) and inline elsewhere. Behave the same either way:
- The target is what the request names: paths, a diff or commit range, a PR, a design doc, or a claim. If nothing is named, review the current uncommitted diff (`git diff HEAD`) and say so.
- Work only from evidence you inspect yourself. Treat explanations from the author or the conversation as claims to check, not as evidence.
- Do not edit files and do not stop to ask questions; record unknowns as open questions in the output.
- Finish with the output below as your final message.

## Invariants

1. **Name what changed.** Distinguish runtime state, implementation, architecture, model, specification, verifier, authority/governance, and the process that changes those things.
2. **Name what had been trusted.** Convert labels such as `safe`, `tested`, `ready`, `approved`, or `verified` into concrete claims.
3. **Bind evidence to claims.** A passing check establishes only what its semantic reach supports.
4. **Propagate invalidation.** If an assumption, model, specification, verifier, or meaning-bearing dependency changes, mark dependent claims stale unless a fresh derivation or transition witness justifies transport.
5. **Preserve counterevidence.** A successor may not become confident merely by forgetting why its predecessor became uncertain or invalid.
6. **Separate capability from authority.** `can do` is not `may do`; `may do` is not `knows enough to do`; `knows enough` is not `can recover if wrong`.
7. **Check correction.** For consequential effects, identify at least one realistic path from detecting error through diagnosis, repair, authorization, execution, and validation. Treat shared failure domains as shared, not independent redundancy.
8. **Prefer constrained progress over binary paralysis.** When full authority is not justified, look for a smaller reversible action, canary, shadow run, additional observation, or explicit human authorization.
9. **Return the cheapest credible next evidence.** A block without a remediation path is incomplete unless no safe path is known.
10. **Never let a candidate judge itself.** The model is a proposal generator, not the authority root: a candidate mutation must not be the sole judge of the verifier, evidence semantics, or authority policy that admits it, and a prompt is not access control.

## Modes

Do **not** use the full method for an ordinary change where all of the following are true:

- local scope;
- reversible;
- no durable external side effect;
- no inherited approval/certification/assurance whose applicability is in question;
- no model/specification/verifier/authority change;
- no long-lived autonomous actor whose future permissions depend on current evidence.

Use normal engineering: implement, test, review, ship.

Use this skill when one or more of these are true:

- the successor inherits claims or evidence from a predecessor;
- a migration or merge changes semantics while preserving identifiers;
- an assumption can expire at runtime;
- model/specification/verifier changes can alter what old evidence means;
- an agent or system changes itself or its decision process;
- the proposed action is high-impact, persistent, expensive, or difficult to reverse;
- authorization should narrow when evidence degrades;
- prior counterevidence must not be silently forgotten;
- recovery depends on multiple components that may share failure domains.

Choose the smallest adequate mode.

| Mode | Use |
|---|---|
| Fast | Local, reversible change with clear tests and no durable assurance dependency |
| Robust | Migration, successor release, durable agent change, schema/protocol change, or meaningful side effect |
| Deep | Model/spec/verifier/authority/governance change, self-modification, high consequence, or disputed evidence |

Do not force a formal assurance model onto an ordinary refactor. Escalate only when the change can invalidate reasons that previously justified behavior or action.

Hand off instead:

- auditing a system's design, failure handling, or migration mechanics (expand/contract, dual writes, backfills) goes to [audit-critical-systems](../audit-critical-systems/SKILL.md);
- a claim, PR, or design with no predecessor whose justification could have gone stale goes to [verify-claims](../verify-claims/SKILL.md);
- designing an interface, or its versioning and deprecation policy, goes to [design-apis](../design-apis/SKILL.md);
- designing a release or promotion pipeline, an admission pipeline, or any other recurring loop goes to [design-agent-loops](../design-agent-loops/SKILL.md).

## Workflow

1. **Establish the predecessor and successor.**
   Write the transition explicitly:

   ```text
   Predecessor:
   Successor / proposed action:
   Why now:
   User / system intent:
   Expected benefit:
   Side effects:
   Reversibility:
   Time pressure / irreversibility horizon:
   ```

   If there is no meaningful predecessor, treat the current baseline as the predecessor. Do not invent historical assurance that cannot be recovered from artifacts or user-provided facts.
   A successful build or test of the successor does not by itself establish continuity with the predecessor.

2. **Classify what changed.**
   Use the shallowest truthful change layer. Multiple layers may change.

   ```text
   runtime         values, workload, environment, observed state
   implementation  code, configuration, dependency implementation
   architecture    boundaries, interfaces, topology, persistence/concurrency model
   model           causal/world/system model used to reason about behavior
   specification   requirements, invariants, acceptance semantics
   verifier        tests, proof/checker semantics, evidence-production mechanism
   governance      authority, policy, approval or capability semantics
   meta-governance process that changes/verifies governance or verifier rules
   ```

   Do not infer low depth merely from line count. A one-line policy/verifier change can be deeper than a thousand-line implementation change.

   For every changed layer, ask:

   1. What old proposition depended on the old meaning?
   2. What evidence was produced under that meaning?
   3. Does the evidence still discriminate the failure the claim was meant to exclude?
   4. If not, what explicitly transports or replaces the claim?

3. **Convert trust labels into claims.** Replace labels such as `safe`, `ready`, `approved`, `verified`, `tested`, `compatible`, `healthy`, or `trusted` with concrete propositions that state scope, assumptions, support, contradicting evidence, validity domain, and expiry. Read [references/change-contract.md](references/change-contract.md) for the bad and better example and the claim, evidence, assumption, change, witness, and action schemas.

4. **Evaluate each evidence item by semantic reach.** Confirm it was actually produced, is bound to the artifact and environment where necessary, is fresh enough, and came from a producer inside the trust boundary; name the invalid alternative that would make it fail; credit it with what it proves and no more. Read [references/evidence-planning.md](references/evidence-planning.md) for the admissibility and discrimination questions and the reach table.

5. **Compute applicability after the change.**
   For each critical claim, return one status:

   - `PRESERVED` — existing support remains semantically applicable.
   - `STALE` — support may once have justified the claim but a changed dependency, expiry, or validity-domain exit means it no longer authorizes action.
   - `INVALID` — explicit counterevidence contradicts the claim in the relevant scope.
   - `TRANSPORTED` — an explicit transition witness justifies carrying the claim across changed semantics.
   - `REPLACED` — the old claim is retired and a new semantic identity is introduced with explicit replacement justification.
   - `UNKNOWN` — available evidence cannot determine applicability; do not silently choose `PRESERVED`.

   When an assumption or meaning-bearing dependency changes, dependent claims and the approvals that rest on them stay stale until independent applicable support, revalidation, or an explicit transition witness restores them. A claim the predecessor recorded as `INVALID` or `STALE` does not return as `PRESERVED` because history was compacted, a branch was merged, or context was replaced. Read [references/change-contract.md](references/change-contract.md) for the invalidation chain, the no-silent-resurrection rule, semantic identity drift, and the branch-merge contract.

6. **Separate the five action questions.**
   For consequential action `a`, evaluate independently:

   ```text
   CAN(a)          Is it technically/physically feasible under the current model?
   KNOW(a)         Are the relevant factual/behavioral claims sufficiently supported now?
   MAY(a)          Does this actor have authority for this action and scope?
   ADMISSIBLE(a)   Does the action satisfy governing safety/normative/policy constraints?
   RECOVER(a)      If wrong, does a credible timely corrective path remain?
   ```

   Do not collapse these into a single `safe=true` field.

7. **Check corrective capacity for consequential effects.**
   For ordinary reversible work, a normal rollback/test plan may suffice.
   For high-impact work, trace the correction path from observation to validated repair, and confirm that each step still runs after the change, finishes before irreversibility, and does not share a failure domain with what it corrects. Read [references/corrective-closure.md](references/corrective-closure.md) when rollback, recovery, or later correction is material.

8. **Produce an authority envelope, not just yes or no.** Choose one verdict and a permitted scope from the vocabulary below.

9. **Find the minimum evidence plan.**
   A `REQUIRE_EVIDENCE` result should identify what to do next.
   Prefer the least-cost path that actually discriminates the uncertainty.
   Do not recommend evidence that is merely easy to collect if it cannot change the decision.
   Read [references/evidence-planning.md](references/evidence-planning.md) for competing states, ranked options, progressive authority, and the menu of constrained scopes.

10. **Handle special transitions.** For a branch merge, apply the merge contract in [references/change-contract.md](references/change-contract.md). When the candidate changes memory, a skill or tool, a workflow, a world model, a specification, a verifier, authority policy, or the governance-change process, when a claim is world-facing, or when an observed failure must be routed to the layer that is probably wrong, read [references/special-transitions.md](references/special-transitions.md).

11. **Stop conditions.**
    Stop and escalate instead of looping when:

    - no available evidence can discriminate the blocking uncertainty;
    - the only proposed verifier is controlled by the candidate it judges;
    - necessary authority cannot be obtained;
    - all corrective paths are unavailable or slower than irreversibility;
    - the system cannot reconstruct the predecessor/claim semantics well enough to justify transport;
    - repeated attempts reproduce the same state without new evidence.

    A precise blocker with options is a successful outcome.

12. **Quality check.**
    Before finishing, ask:

    - Did I distinguish “new thing works” from “old justification still applies”?
    - Did I preserve counterevidence?
    - Did I state what each evidence item actually proves?
    - Did I separate knowledge, authority, admissibility, and recovery?
    - Did I avoid fake precision or an unsupported aggregate score?
    - If I blocked the action, did I identify the cheapest credible path forward?
    - Did I keep the framework smaller than the problem warrants?

## Verdicts

Prefer the smallest justified scope.
Return exactly one verdict with its permitted scope:

- `ADMIT` — current evidence, authority, and recovery are sufficient for the proposed scope.
- `CONSTRAIN` — a smaller/reversible scope is justified, but the full action is not.
- `REQUIRE_EVIDENCE` — a named uncertainty or stale claim blocks action; identify the evidence that would discriminate it.
- `REQUIRE_AUTHORITY` — evidence may be sufficient, but the actor lacks the required authority.
- `SHADOW` — observation without the consequential side effect is justified.
- `BLOCK` — a known contradiction, invalid assurance path, unacceptable irreversibility, or lost correction path makes the proposed action unjustified.

Do not convert these into a fake probability unless a real calibrated probability model exists.

Authority should normally decrease when evidence becomes stale, the environment becomes anomalous, action depth increases, reversibility falls, or corrective capacity degrades.

For constrained scopes (canary percentage, one workspace or tenant, read-only or shadow mode, short TTL, rate or budget cap, mandatory telemetry, automatic rollback condition, human approval before expansion), read [references/evidence-planning.md](references/evidence-planning.md).

## Output

For small but meaningful changes, return:

```text
Change:
Changed layer(s):
Claim at risk:
Evidence that still applies:
Evidence that became stale / uncertain:
Decision:
Smallest next evidence or safer scope:
Residual uncertainty:
```

List unknowns under `Residual uncertainty` as open questions.

For robust or deep work, return the Justified Change Packet from [references/change-contract.md](references/change-contract.md) instead; omit fields that do not apply.

## References

| File | Read when |
|---|---|
| [references/change-contract.md](references/change-contract.md) | Writing the robust or deep packet or a durable decision receipt; turning trust labels into claims; recording claims, evidence, assumptions, changes, witnesses, and actions; applying invalidation and no-silent-resurrection; checking semantic identity drift; merging assurance across branches |
| [references/evidence-planning.md](references/evidence-planning.md) | Judging what an evidence item proves; the verdict is `REQUIRE_EVIDENCE`, `CONSTRAIN`, or `SHADOW` and you need the cheapest discriminating next evidence or a constrained scope |
| [references/corrective-closure.md](references/corrective-closure.md) | Rollback, recovery, or later correction is material: `RECOVER` is uncertain, effects are hard to reverse, or recovery paths may share a failure domain |
| [references/special-transitions.md](references/special-transitions.md) | The change is self-modification, a claim is world-facing, enforcement must live outside the model, or an observed failure must be routed to the layer that is probably wrong |
| [references/prior-art-and-boundaries.md](references/prior-art-and-boundaries.md) | Novelty, literature, research positioning, or architectural comparison matters |
