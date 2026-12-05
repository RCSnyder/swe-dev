# Transfer Audit

Use when someone asks whether an analogy or cross-domain transfer is real or just a vibe, or brings a vague intuition connecting two domains to sharpen or break. The audit turns a mapping into a lens with a named break-point and a verifier.

## Phase 1 — Extract the relational kernel

Separate surface from structure. State the kernel in domain-neutral form:

Use the relational-kernel form from step 3 of the workflow in [SKILL.md](../SKILL.md).

Classify the comparison: literal similarity, analogy (shared structure, different
objects), abstraction, metaphor, or weak surface match. Reject surface matches.

## Phase 2 — Map to the target

State the mapped relation explicitly. Never say "X is like Y" without naming the
relation that transfers and the invariant it preserves.

## Phase 3 — Falsify (load-bearing)

This is the phase that earns the answer. State:

- the **break-point**: where the mapping stops holding;
- a concrete **counterexample** or regime boundary;
- the **failure modes** (what goes wrong if someone applies it past the break).

Apply the governing rules in [SKILL.md](../SKILL.md): name the **strongest** break (best-defender
test), not a decoy; and if the idea genuinely survives, report that as a finding
rather than inventing a flaw. If you cannot name a break-point, the transfer is a
slogan — say so.

## Phase 4 — Build the verifier

Produce a **cheap, honest test**:

- What concrete signal confirms a correct instance? (the verifier)
- Does it check the _target_ or a _proxy_? (Goodhart guard)
- Distinguish **recognition** (re-shown, you nod) from **regeneration** (novel
  instance, you produce it) — and give the regeneration test.

## Phase 5 — Resource & hardness audit (when relevant)

- What is the **binding constraint** here (time / space / energy / randomness /
  communication)?
- What **durability tier** is the advantage (computational / trap-door /
  information-theoretic)?
- Which moves are **irreversible** (spend scarce energy there) vs reversible?

## Phase 6 — Guardrails

State plainly that this is a **structure mapping, not a proof**; name what is plural
or incommensurable; keep the humility honest.

## Template

```text
## Relational Kernel
(domain-neutral structure)

## Source -> Target Mapping
(the mapped relation; the invariant preserved)

## What Transfers
(the load-bearing structure that survives)

## Where It Breaks
(break-point + concrete counterexample + regime boundary)

## Failure Modes
(what goes wrong past the break)

## Verifier
(cheap honest test; recognition vs regeneration)

## Guardrail
(this is a lens, not an algorithm)
```

## Before Final Output

Confirm this before sending, and fix any failure in the output itself:

- Did I name what is **plural / incommensurable**, and flag that this is a **lens, not
  an algorithm**?
