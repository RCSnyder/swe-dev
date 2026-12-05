# Special Transitions

Read this reference when the candidate changes its own memory, skills, tools, workflow, world model, specification, verifier, authority policy, or governance-change process; when enforcement for a consequential effect must live outside the model; when a claim faces the world beyond the repository; or when an observed failure must be routed to the layer that is probably wrong.

## Handle Self-Modification Carefully

If the candidate changes:

```text
memory
skill/tool
workflow/scaffold
world model
specification
verifier
authority policy
governance-change process
```

increase scrutiny with depth.

Rules:

- preserve the incumbent until candidate admission succeeds;
- a candidate may propose changes to its evaluator, but must not be the sole authority approving those changes;
- preserve evidence and counterevidence across the mutation;
- require held-out or independent evaluation where feasible;
- use a canary or constrained authority before broad promotion;
- treat verifier or governance mutation as a different class from ordinary code mutation.

## Safety Boundary

The model is a proposal generator, not the authority root.

For consequential effects, enforcement should live outside editable model instructions. A prompt saying “only do this when safe” is not access control. Prefer structured intent, policy/current-state checks, scoped capabilities, replay protection, durable receipts, and external approval for irreversible action.

Never let a candidate mutation be the sole judge of the verifier, evidence semantics, or authority policy that admits that mutation.

## Distinguish Repository Truth From World Truth

Repository evidence can establish things like:

- source/build integrity;
- implementation behavior under tests;
- proof validity under its assumptions;
- package consistency.

It does not by itself establish:

- customer value;
- scientific truth;
- business legitimacy;
- external policy legitimacy;
- absence of real-world harm outside modeled scope.

When a claim is world-facing, attach field evidence or an explicit falsifiable assumption.

## Failure Routing

Route the failure to the layer that is probably wrong.

| Observation | Likely route |
|---|---|
| New code fails old behavioral tests | Implementation |
| Tests pass but property/model check fails | Model, specification, or implementation/model correspondence |
| Old proof remains valid but its environment assumption no longer holds | Assumption / runtime validity domain |
| New model changes meaning of an old claim | Semantic transport / model layer |
| New specification makes old proof irrelevant | Specification |
| Verifier changes what `pass` means | Verifier / trust semantics |
| Same claim ID now expresses a different proposition | Semantic identity / replacement witness |
| Previous counterexample disappears only because history was dropped | Epistemic resurrection / lineage |
| Actor can perform action but lacks effect authority | Governance / capability boundary |
| Rollback exists but depends on the same failed service/tool/person | Corrective closure / common cause |
| Full action is unjustified but a canary is recoverable | Constrain authority rather than binary block |
| No available evidence can discriminate the uncertainty | Escalate, redesign, or explicitly accept unknown risk; do not invent confidence |
