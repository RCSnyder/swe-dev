# Templates

<!-- toc:start -->
## Contents

- [Scope](#scope)
- [Engineering Proof](#engineering-proof)
- [Design Decision Proof](#design-decision-proof)
- [Acceptance Criteria](#acceptance-criteria)
- [Argument Chain](#argument-chain)
- [Disagreement Map](#disagreement-map)
<!-- toc:end -->

Templates for each mode of [construct-euclidean-arguments](../SKILL.md). Return only the sections that carry weight for the request; keep every open question.

## Scope

For a ticket, feature request, email, or vague goal.

```text
## Enunciation
Problem (to do): ...
Theorem (to show), if the request also carries a guarantee: ...

## Definitions
| Term | Operational definition | Source (requester / proposed / standard) |
|---|---|---|

## Postulates
| # | Statement | Kind (explicit / implied: confirm / constraint / assumption) | Status | Risk if false |
|---|---|---|---|---|

## Givens
## Sought
What exactly must be true when this is done, for these givens:
Conditions under which it can be done:
Out of scope:

## Construction
Work the request does not name but its success depends on (measurement, fixtures, flags, migrations):

## Acceptance Criteria
| Criterion | Verifier | Failure it catches |
|---|---|---|

## Open Questions
Questions for the owner, highest consequence first:
```

## Engineering Proof

For a claim you want to make and defend.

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
Worked backward from the theorem, then rebuilt forward from the smallest verified propositions.
## Stepwise Proof
| Step | Claim | Justification / Evidence | Rule | Status |
|---|---|---|---|---|
## Attack Pass
## Verifiers
| Verifier | Claim verified | Failure caught | Required before |
|---|---|---|---|
## Conclusion
Demonstrated:
Assumed:
Plausible but unproven:
No longer claimed:
```

## Design Decision Proof

For a design choice argued from definitions of success.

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
## Bounded Conclusion
```

## Acceptance Criteria

For work about to go to an agent or a team. Each criterion is a proposition the finished work must satisfy, so a passing artifact really satisfies the intent rather than a proxy for it.

```text
## Intent
One sentence in the requester's words, then the bounded enunciation.

## Definitions
Terms the implementer could read two ways, defined.

## Postulates The Work May Assume
## Postulates The Work Must Not Assume
Things that look true but are not (for example "all rows are UTF-8").

## Criteria
| # | Criterion (proposition) | Verifier | Failure it catches | Can it be gamed? How the check prevents it |
|---|---|---|---|---|

## Out Of Scope
## Review Plan
What to check first in the finished work, in order of consequence.
```

Include at least one criterion that a solution could fail while still passing the obvious tests, such as a novel input with different surface features, a malformed case, or a check on behavior the tests do not exercise.

## Argument Chain

For notes, a draft, or a proposal to restructure.

```text
## Conclusion As Stated
## Conclusion As Supportable
## Premises
| # | Premise | Kind (definition / postulate / evidence / earlier step) | Status |
|---|---|---|---|
## Chain
| Step | From | Claim | Rule | Follows? | Failure label |
|---|---|---|---|---|---|
## Gaps
Missing premises the conclusion needs, each marked as an assumption to confirm or evidence to find.
## Repaired Chain
```

## Disagreement Map

For people talking past each other.

```text
## The Question As Each Side States It
## Definitional Disagreements
| Term | Side A means | Side B means | Proposed resolution |
|---|---|---|---|
## Postulate Disagreements
| Assumption or value | Side A grants | Side B grants | Who owns the choice |
|---|---|---|---|
## Inferential Disagreements
| Step | Rule at issue | Does it follow? |
|---|---|---|
## Evidential Disagreements
| Fact in dispute | Evidence or experiment that would settle it |
|---|---|
## What Remains
The one or two questions left once the others are settled.
```
