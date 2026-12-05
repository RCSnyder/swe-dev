# Worked Examples

Two passes over the same kind of claim, that passing tests prove a change correct: first as a PR argument audit, then as a claim audit that adds the best-defender objection and separates confidence from severity. Use them as patterns to regenerate, not shapes to copy. CN labels are the skill's inference rules; K labels are defined in [complexity-kernels.md](complexity-kernels.md).

## Stepwise Proof

Example:

```text
P1. The current implementation permits status combination X. [Evidence]
P2. Status combination X violates invariant Y. [Definition]
P3. The proposed state machine excludes X by construction. [CN10]
Therefore, the proposed design removes one invalid state. [CN3]
```

## Worked Micro-Example

Input:

```text
This refactor is safe because all tests pass.
```

Output pattern:

```text
Running: PR or Code-Review Argument Audit. Assuming a non-trivial refactor with user-visible behavior risk.

## Claim Made By The PR
All tests pass, therefore the refactor preserves required behavior.

## Definitions
Safe means no intended user-visible behavior changes, no relevant invariant violations, and no unacceptable operational regression.

## Step Audit
| Step | Justified? | Missing Evidence | Rule |
|---|---|---|---|
| Tests pass. | Yes, if CI result is real. | CI link / run details. | Evidence |
| Passing tests imply behavior preserved. | Not yet. | Test scope and public contract. | CN2, CN4 |
| Behavior preserved implies safe. | Incomplete. | Operational and API risk check. | CN6 |

## Strongest Counterexample
A refactor can preserve all tested examples while changing an untested public edge case, error shape, serialization order, timeout behavior, or retry invariant.

## Required Verification Before Merge
Name the public contract, inspect or add regression tests for the highest-risk edge case, compare error behavior/serialization, and identify the invariant the refactor preserves.

## Verdict
The original proof is invalid as stated. A bounded claim is supported: the refactor preserves the behaviors currently covered by the passing test suite.
```

## Worked Example: Claim / Strategy Audit

One end-to-end pass, so the templates in [audit-templates.md](audit-templates.md) are a solver to regenerate from — not just
a shape to recognize (the skill must pass its own K8). Input: _"This AI-generated PR is
correct — all the tests pass."_

`Running: Claim Audit. Assuming a non-trivial PR and a suite that predates it.`

- **The Claim, Precisely.** Green CI is _sufficient_ evidence the PR is correct on the
  inputs that matter.
- **Proof Obligation.** The suite must cover the _failure modes_ the change can break —
  not merely the lines it happens to execute.
- **Strongest Evidence For.** On a small change inside a mature, mutation-tested module,
  green is real evidence: the instance is structured, not adversarial (K2).
- **What Would Make It False (the real break).** The agent wrote the code _and_ the
  tests, so both can encode the same misreading of the spec. CI then verifies a _proxy_
  (self-consistency) not the _target_ (intent) — K1 Goodhart. This is the best-defender
  objection, not the soft "tests can have bugs."
- **Hidden Assumptions / Proxy Risk.** "Tests pass" is _recognition_ (re-running cases
  someone imagined); correctness needs _regeneration_ on a novel input nobody encoded
  (K8). Line coverage is not failure-mode coverage.
- **Binding Constraint It Ignores.** Reviewer attention, not CI time (K5). The verifier
  you actually trust: name one edge case the agent never tested, check it by hand.
- **Verdict + Confidence.** **False as stated** — green CI is necessary, not sufficient;
  high confidence. _Severity_ is separate: low for a reversible internal change, high
  for an irreversible or external-facing one. Don't collapse the two.
