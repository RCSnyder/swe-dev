# Traceability And Verification

<!-- toc:start -->
## Contents

- [Test Evidence Quality](#test-evidence-quality)
- [Create Stable Semantic Traceability](#create-stable-semantic-traceability)
- [Make Invalidation A First-Class Operation](#make-invalidation-a-first-class-operation)
- [Use A Verification Portfolio](#use-a-verification-portfolio)
- [Separate Repository Truth From World Truth](#separate-repository-truth-from-world-truth)
- [Certify Relationships, Not Just Files](#certify-relationships-not-just-files)
<!-- toc:end -->

Read this reference when a loop's gates need evidence-quality rules, stable semantic traceability, invalidation, a verification portfolio, field evidence beyond the repository, or relational certification of a multi-artifact release.

## Test Evidence Quality

Every evidence item should answer three questions.

### Admissibility
Is it fresh, reproducible, source-bound, and produced under the stated trust model?

### Discrimination
Would it reject the failure the claim is meant to exclude?

For repair work, a useful check is:

```text
known-bad state → should fail
candidate state → should pass
known-good/gold state → should pass, when available
```

A test that passes everywhere is not strong evidence of the repair.

### Semantic Reach
What does it actually prove?

Examples:

```text
compile success             → structural validity
test                        → covered behavior
property/fuzz/mutation      → broader behavioral evidence
SMT/model check             → stated formal property in its model
kernel-checked proof        → proposition under assumptions
field experiment/telemetry  → external outcome evidence
```

Never upgrade evidence beyond its semantic reach.

## Create Stable Semantic Traceability

Use stable IDs only where the value survives lifecycle change:

```text
INTENT-*  high-level purpose
REQ-*     requirement
AC-*      acceptance criterion
SPEC-*    executable/formal specification
MODULE-*  implementation unit
TEST-*    empirical verifier
MODEL-*   formal model
PROOF-*   proof artifact
EVID-*    evidence receipt
DEPLOY-*  release/deployment
FIELD-*   observed-world hypothesis/evidence
```

Example:

```text
INTENT-2
  refined_by → REQ-12

REQ-12
  satisfied_by → AC-17

AC-17
  formalized_by → SPEC-9
  implemented_by → MODULE-8
  tested_by → TEST-91
  proved_by → PROOF-12
  observed_by → FIELD-6
```

The graph is operational when it supports:

- impact analysis;
- stale-evidence invalidation;
- selective re-verification;
- failure routing;
- release reconstruction.

Where practical, compare declared links against dependencies recovered from the artifacts.

## Make Invalidation A First-Class Operation

Evidence is valid for a state, not forever.

Examples:

```text
Δ requirement
→ invalidate dependent specs
→ invalidate affected tests/proofs
→ block dependent release claims
```

```text
Δ implementation
→ invalidate affected behavioral/formal evidence
→ preserve unrelated evidence
```

```text
Δ verifier
→ invalidate evidence whose trust semantics changed
```

Keep old receipts for audit. Mark them stale; do not rewrite history.

## Use A Verification Portfolio

Match verifier strength to risk.

```text
0 compile/type/lint
1 unit/integration/regression
2 property/fuzz/mutation/adversarial
3 executable contracts / SMT
4 model checking / temporal logic
5 kernel-checked proof
```

For proof-grounded work:

```text
requirement       → proposition/contract
architecture      → decomposition/interfaces/invariants
implementation    → witness/program
verification      → proof obligations
integration       → composition
release           → proof + empirical evidence bundle
```

Remember:

```text
code ⊨ spec
```

does not imply:

```text
spec = intended behavior
```

Challenge the intent-to-spec edge with examples, independent formalizations, counterexamples, metamorphic properties, or field evidence.

## Separate Repository Truth From World Truth

Repository evidence can establish:

- implementation conformance;
- proof validity;
- package consistency.

It cannot establish by itself:

- customer value;
- scientific truth;
- policy legitimacy;
- acceptable distribution of harms/benefits.

Where the loop is product- or world-facing, attach a falsifiable field hypothesis.

Example:

```text
AC-42:
  invariant:
    no accepted transaction is silently lost

  repository evidence:
    property tests + replay tests + proof

  field hypothesis:
    reconciliation incidents remain below threshold X

  invalidation:
    recurring real-world losses or contradictory support evidence
```

## Certify Relationships, Not Just Files

For multi-artifact releases, local validity is insufficient.

A professional release should be able to show:

```text
requirement version
→ interpretation/specification
→ implementation boundary
→ tests/proofs
→ exact source/toolchain receipts
→ release claim
→ built/deployed bytes
```

Treat contradictions among individually green artifacts as a release failure.
