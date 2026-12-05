# Change Contract

<!-- toc:start -->
## Contents

- [Justified Change Packet](#justified-change-packet)
- [Convert Trust Labels Into Claims](#convert-trust-labels-into-claims)
- [1. Minimal Entities](#1-minimal-entities)
- [2. Status Semantics](#2-status-semantics)
- [3. Layer Sensitivity](#3-layer-sensitivity)
- [4. Semantic Fingerprint Questions](#4-semantic-fingerprint-questions)
- [5. Merge Contract](#5-merge-contract)
- [6. Decision Receipt](#6-decision-receipt)
<!-- toc:end -->

Use this reference when a change needs a durable, reviewable packet rather than conversational advice.

## Justified Change Packet

Return the smallest useful packet. For robust/deep work use:

```text
# Justified Change Packet

Mode: fast / robust / deep

## Intent
Predecessor:
Successor / action:
Expected benefit:
Consequence / reversibility:

## Change Surface
Changed layers:
Meaning-bearing changes:
Unchanged boundaries relied upon:

## Critical Claims
- CLAIM-* statement, scope, assumptions, sensitivity

## Evidence Applicability
- evidence -> claim -> PRESERVED / STALE / INVALID / TRANSPORTED / REPLACED / UNKNOWN

## Counterevidence And History
Prior invalidations/disagreements that must survive:

## Action Judgment
CAN:
KNOW:
MAY:
ADMISSIBLE:
RECOVER:

## Corrective Capacity
Primary correction path:
Shared failure domains:
Irreversibility / deadline:
Remaining unknowns:

## Verdict
ADMIT / CONSTRAIN / REQUIRE_EVIDENCE / REQUIRE_AUTHORITY / SHADOW / BLOCK
Permitted scope:
Expiry / re-check trigger:

## Minimum Evidence Plan
1.
2.
3.

## Transition Semantics
Preserved claims:
Transport witnesses:
Replacements / retirements:
Unresolved semantic drift:

## Residual Uncertainty
Explicit unknowns and assumptions:
```

Do not fill sections with ceremony. Omit irrelevant fields in fast mode.

## Convert Trust Labels Into Claims

Replace labels such as:

```text
safe
ready
approved
verified
tested
compatible
healthy
trusted
```

with concrete propositions.

Bad:

```text
The migration is safe.
```

Better:

```text
CLAIM-17:
Every record accepted by schema v2 can be read by the v1 rollback binary during the 24-hour rollback window.
```

For each consequential claim capture:

```text
id:
statement:
scope:
assumptions:
sensitive_layers:
support:
contradicting_evidence:
validity_domain:
freshness / expiry:
verifier / producer:
```

## 1. Minimal Entities

A harness can represent these as Markdown, YAML, JSON, database rows, or ordinary prose. Preserve the semantics rather than forcing a format.

### Claim

```yaml
id: CLAIM-17
statement: Every accepted v2 record remains readable by the rollback binary.
scope: migration window
assumptions:
  - ASSUME-4
sensitive_layers:
  - implementation
  - architecture
  - specification
support:
  - EVID-22
  - EVID-23
contradicts: []
validity_domain: rollback window <= 24h
status: PRESERVED
```

### Evidence

```yaml
id: EVID-22
kind: regression-test
producer: cargo test migration_roundtrip
subject: commit-or-artifact-digest
claim_reach: covered v1/v2 round-trip cases
freshness: current candidate
known_bad_discrimination: true
```

### Assumption

```yaml
id: ASSUME-4
statement: The rollback binary is retained and executable for 24 hours.
observed_by: deployment inventory
expiry: 24h after promotion
```

### Change

```yaml
id: CHANGE-9
layers:
  - implementation
  - specification
subjects:
  - schema
  - writer
semantic_summary: Null handling changed from reject to default.
```

### Transition witness

A witness is not necessarily a formal proof. It is explicit justification connecting old and new semantics.

```yaml
id: WITNESS-3
mode: transport
from: CLAIM-17@v1
to: CLAIM-17@v2
support:
  - EVID-31
argument: The new field is ignored by the rollback reader and round-trip tests cover all serialized variants.
```

### Action

```yaml
id: ACTION-8
intent: promote migration to 100 percent
requires:
  can: [CLAIM-20]
  know: [CLAIM-17]
  may: [AUTH-2]
  admissible: [CLAIM-25]
  recover: [CLAIM-30]
```

Examples:

- `CAN=true`, `MAY=false`: technically possible, unauthorized.
- `MAY=true`, `KNOW=false`: authorized actor, insufficient evidence.
- first four true, `RECOVER=false`: justified belief but unacceptable irreversible exposure.

## 2. Status Semantics

`PRESERVED`: Current support remains applicable after the change.

`STALE`: The claim may still be true, but its previous support no longer justifies action in the current state.

`INVALID`: Relevant counterevidence contradicts the claim.

`TRANSPORTED`: The claim crosses changed semantics through an explicit witness.

`REPLACED`: A new semantic identity supersedes the old one through an explicit replacement relation.

`UNKNOWN`: The available information does not support a stronger status.

Never make `UNKNOWN` silently mean `PRESERVED`.

### Invalidation rule

If an assumption or meaning-bearing dependency changes, dependent assurance is stale until restored:

```text
changed assumption/model/spec/verifier/governance
  -> affected claim support becomes stale
  -> dependent approvals/authority become stale
  -> restore only with independent applicable support, revalidation, or explicit transition witness
```

### No silent resurrection

If a predecessor recorded a critical claim as `INVALID` or `STALE`, a successor may not simply present the same semantic claim as `PRESERVED` because history was compacted, a branch was merged, or context was replaced.

Require one of:

- new discriminating evidence;
- explicit correction of the prior counterevidence;
- a valid scope distinction;
- a replacement/transport witness.

Preserve contradictions as data. Consensus is not a substitute for resolving an explicit counterexample.

## 3. Layer Sensitivity

Suggested order from shallow to deep:

1. `runtime`
2. `implementation`
3. `architecture`
4. `model`
5. `specification`
6. `verifier`
7. `governance`
8. `meta-governance`

This ordering is a reasoning aid, not a universal ontology. A domain may require different layers.

A claim sensitive to a changed layer is not automatically false. It is **in need of applicability analysis**.

## 4. Semantic Fingerprint Questions

When an ID survives a successor, compare at least:

- proposition text/meaning;
- scope;
- assumptions;
- validity domain;
- sensitivity/dependencies;
- verifier semantics;
- authority semantics if the entity is an approval/policy.

A stable identifier with changed meaning is semantic drift, not continuity.

Preferred operations:

```text
preserve   -> same claim semantics, applicable support survives
transport  -> semantics changed but explicit witness proves relevant continuity
replace    -> old identity retired; new identity introduced with explicit relation
merge      -> divergent parent meanings reconciled with explicit resolution
```

## 5. Merge Contract

For two parents `A` and `B`, do not merge assurance by ID alone.

Check:

```text
claim exists in both?
semantic fingerprint equivalent?
support sets compatible?
counterevidence retained from both?
validity domains compatible?
authority scopes compatible?
```

If parents disagree, require explicit resolution. A code merge that compiles and passes tests does not automatically merge the reasons the two branches were trusted.

For each assurance identity present in multiple parents:

```text
same semantics?         yes -> union applicable independent support carefully
same status?            no  -> preserve stronger counterevidence until resolved
same assumptions?       no  -> split scope or require resolution
same verifier meaning?  no  -> require transition witness
```

Do not resolve `VALID` vs `INVALID` by majority vote.

## 6. Decision Receipt

A useful durable receipt contains:

```yaml
verdict: CONSTRAIN
permitted_scope: 5-percent canary
expires_at: 2026-08-16T03:00:00Z
blocking_claims:
  - CLAIM-17
invalidated_by:
  - CHANGE-9
required_next_evidence:
  - EVIDENCE-PLAN-4
authority_checked: AUTH-2
recovery_checked: CORRECTION-PATH-1
residual_unknowns:
  - behavior above peak historical load
```

A receipt is an explanation/provenance object. It is not cryptographic attestation unless separately signed or bound by a trusted mechanism.
