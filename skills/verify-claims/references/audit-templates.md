# Output Templates

<!-- toc:start -->
## Contents

- [Engineering Proof](#engineering-proof)
- [Design Decision Proof](#design-decision-proof)
- [PR Or Code-Review Argument Audit](#pr-or-code-review-argument-audit)
- [Reductio](#reductio)
- [Proof Repair](#proof-repair)
- [Claim / Strategy Audit](#claim--strategy-audit)
- [Decision Under Uncertainty](#decision-under-uncertainty)
- [Source Distillation](#source-distillation)
<!-- toc:end -->

Fill the template for the mode named in the Running line, then append the verdict block from the Output section of [SKILL.md](../SKILL.md).

## Engineering Proof

```text
## Theorem
## Definitions
## Postulates / Assumptions
| Assumption | Status | Risk if false |
|---|---|---|
## Proof Obligations
## Evidence Ledger
| Evidence | Supports | Strength | Gap |
|---|---|---|---|
## Dependency Chain
## Stepwise Proof
| Step | Claim | Justification / Evidence | Rule | Status |
|---|---|---|---|---|
## Attack Pass
## Verifiers
| Verifier | Claim verified | Failure caught | Required before |
|---|---|---|---|
## Verdict
```

## Design Decision Proof

```text
## Decision To Prove
## Definitions Of Success
## Competing Designs
## Constraints And Postulates
## Invariants
## Case Analysis
| Design | Preserves | Breaks / Risks | Hidden Cost | Verifier | Verdict |
|---|---|---|---|---|---|
## Constructive Argument
## Strongest Objection
## Bounded Verdict
```

## PR Or Code-Review Argument Audit

```text
## Claim Made By The PR
## What The Evidence Shows
## Hidden Assumptions
## Invariants At Stake
## Step Audit
| Step | Justified? | Missing Evidence | Rule |
|---|---|---|---|
## Strongest Counterexample
## Required Verification Before Merge
## Verdict
```

## Reductio

```text
## Claim
## Negation
Assume the claim is false: ...
## Consequence Chain
1. If negation, then...
2. If that, then...
3. If that, then...
## Contradiction Or Survival
## Result
## Revised Theorem If Needed
```

## Proof Repair

```text
## Original Claim
## Failure Mode
## Where The Proof Fails
## Minimal Repair
## Stronger Repair
## Revised Proof
## What The Repair No Longer Claims
```

## Claim / Strategy Audit

```text
## The Claim, Stated Precisely

## Proof Obligation
(what would have to be true for this to hold)

## Strongest Evidence For

## What Would Make It False
(the falsifier — required)

## Hidden Assumptions / Proxy Risks

## Binding Constraint It Ignores or Depends On

## Verdict + Confidence (stated separately from severity)
```

## Decision Under Uncertainty

```text
## Decision + What's Actually Uncertain

## Reducible vs Irreducible Uncertainty
(what more sensors/compute would resolve; what they can't)

## Binding Constraint

## Reversibility
(affordable-loss framing; spend energy only on irreversible moves)

## Cheapest Test That Moves Confidence Most

## Kill Criteria
```

## Source Distillation

For a transcript, paper, or doc: extract its load-bearing claims and make each
checkable. Do not summarize narratively.

```text
## What This Source Claims (load-bearing only)
(numbered claims/analogies — skip color and throat-clearing)

## Per-Claim Audit
(each: one-line claim -> strongest evidence -> what would falsify it -> break-point)

## What Survives
(claims worth compounding on — verified, reusable units)

## What to Discard or Flag
(unsupported, vibe-grade, or already-falsified claims)

## Verifier
(a test the user can run to confirm a retained claim transfers to their case)
```
