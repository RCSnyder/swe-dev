# Complexity Kernels

<!-- toc:start -->
## Contents

- [Core Thesis](#core-thesis)
- [Canonical Source Kernels](#canonical-source-kernels)
- [K1. Verifier vs Solver — P vs NP](#k1-verifier-vs-solver--p-vs-np)
- [K2. Your Instance vs the Worst Case](#k2-your-instance-vs-the-worst-case)
- [K3. Entropy is Observer-Relative — the coin toss](#k3-entropy-is-observer-relative--the-coin-toss)
- [K4. One-Way Functions & Hardness Tiers](#k4-one-way-functions--hardness-tiers)
- [K5. Resource Accounting & Trade-offs](#k5-resource-accounting--trade-offs)
- [K6. Sequential Leverage — non-commutativity (Barrington)](#k6-sequential-leverage--non-commutativity-barrington)
- [K7. Interactive & Zero-Knowledge Proofs](#k7-interactive--zero-knowledge-proofs)
- [K8. Behavioral Verification of Understanding](#k8-behavioral-verification-of-understanding)
- [K9. Modeling > Solving](#k9-modeling--solving)
- [K10. Hardness ↔ Randomness — bootstrapping a verified core](#k10-hardness--randomness--bootstrapping-a-verified-core)
- [K11. Reduction — a partial order of hardness](#k11-reduction--a-partial-order-of-hardness)
- [K12. Locality & Robust Local Checking — SAT, PCP](#k12-locality--robust-local-checking--sat-pcp)
- [K13. Barriers — when your method cannot reach the target (relativization, Natural Proofs)](#k13-barriers--when-your-method-cannot-reach-the-target-relativization-natural-proofs)
- [K14. Completeness — find the keystone that captures the whole](#k14-completeness--find-the-keystone-that-captures-the-whole)
- [Guardrails — Do Not Confuse These](#guardrails--do-not-confuse-these)
<!-- toc:end -->

Read this when a claim needs a sharper attack or verifier than ordinary review gives. Each kernel is a domain-neutral structure from complexity theory, with how it transfers and where it breaks; the workflow cites them as K1–K14.

## Core Thesis

**The verifier is the value.**

Treat every idea, analogy, skill, and claim of understanding as a **computational object** with a generator, a verifier, a resource cost, a hardness, and a break-point.

An idea is worth no more than your ability to (a) cheaply _recognize_ a correct
instance, (b) _regenerate_ it in a novel instance, and (c) state precisely _where it
stops being true_. These three are different abilities and people constantly mistake
the first for the others.

Five complexity-theoretic facts drive everything this skill does:

1. **Find vs verify (P vs NP).** Recognizing a good answer is a different, usually
   cheaper, skill than producing one. Most value lives in the cheaply-checkable
   target, so design the verifier _before_ the search.
2. **Recognition vs regeneration.** Passive exposure installs a _verifier_ (you nod
   when re-shown). Real understanding installs a _solver_ (you produce the move
   unprompted in a new instance). They are observationally identical until a novel
   instance forces generation.
3. **Hardness is the source of value, and not all hardness lasts.** A durable
   advantage is an asymmetry you sit on the easy side of. Computational hardness
   erodes; trap-door hardness is rare; information-theoretic hardness (a genuine
   secret, real trust) cannot be faked.
4. **Resources are finite and tradeable.** Time, space, energy/attention,
   randomness, and communication trade against each other. Optimize the _binding_
   constraint, not the abundant one.
5. **Order is information.** Where operations don't commute, the _sequence_ carries
   depth a bounded memory could never store. Compounding comes from composition,
   not accumulation.

Everything below is in service of turning a fuzzy idea into a structure with a
verifier and a break-point.

## Canonical Source Kernels

These are the reusable relational structures. For each: the **kernel** (domain-neutral
relation), the **transfer** (how it ports), and the **break** (where it fails). Never
invoke one without naming its break.

## K1. Verifier vs Solver — P vs NP

- **Kernel:** recognizing a solution can be exponentially cheaper than finding one.
- **Transfer:** the value/feasibility of any goal is bounded by your ability to
  _verify_ it. With no checkable success criterion, do not start.
- **Break:** the verifier can drift (life goals), or check a _proxy_ instead of the
  target (Goodhart). A fast verifier for the wrong thing is worse than none.

## K2. Your Instance vs the Worst Case

- **Kernel:** NP-hard _in the worst case_, yet routinely solved because real
  instances carry structure (protein folding, simplex, SAT in practice).
- **Transfer:** you solve _your_ structured instance, not the adversarial general
  case. Heuristics and good-enough moves are legitimate.
- **Break:** _some_ instances are genuinely adversarial (negotiation, competition,
  security). There, worst-case robustness is mandatory. Know which regime you're in.

## K3. Entropy is Observer-Relative — the coin toss

- **Kernel:** the same event is full-entropy to a weak observer and zero-entropy to
  one with more sensors/compute. "Quality is in the computational power of the
  beholder."
- **Transfer:** "luck" shrinks as you add models, instruments, networks. Calibrate
  any message/signal to the _receiver's_ compute, not your own (curse of knowledge).
- **Break:** the computational/information-theoretic line. More compute predicts a
  coin; it cannot fake a true secret. Some uncertainty is irreducible.

## K4. One-Way Functions & Hardness Tiers

- **Kernel:** easy forward, hard to reverse — the asymmetry that makes value scarce.
- **Transfer:** durable advantage = the easy side of a costly-to-reverse asymmetry.
  Tier by durability: **computational** (erodible — anything a tool can brute-force),
  **trap-door** (rare — live context others can't cheaply acquire),
  **information-theoretic** (irreducible — genuine trust, taste, judgment).
- **Break:** human hardness erodes (skills commoditize) and can also collapse
  _abruptly_ — a "Shor-moment," when a new method (Shor's algorithm for factoring)
  voids the asymmetry overnight rather than gradually; either way it needs maintenance.
  The information-theoretic tier is _robust_, not _provably_ irreducible — a career has
  no Shannon theorem.

## K5. Resource Accounting & Trade-offs

- **Kernel:** time, space, energy, randomness, communication are distinct, finite,
  and tradeable (space ≤ time; Williams' √t space; logarithmic-space tricks).
- **Transfer:** identify the **binding** constraint and optimize only that.
  Optimizing the abundant resource (usually _time_) when the bottleneck is _energy/
  attention_ is adding CPUs to a memory-bound program — no speedup.
- **Break:** which resource binds is situational and shifts. Re-measure; don't assume.

## K6. Sequential Leverage — non-commutativity (Barrington)

- **Kernel:** where operations don't commute, an unbounded result lives in the
  _order_ of a precisely-engineered sequence while stored state stays bounded.
- **Transfer:** encode depth/identity in **sequence** (habits, an external harness,
  ordered reasoning), not **storage** (stuff). Compounding = composition + ordering.
- **Break:** human composition is _lossy_ (permutations compose perfectly; ideas
  don't), and you lack random access to memory. Random order is the _enemy_ of depth
  — diverge with randomness, converge with engineered order. Don't conflate the two.

## K7. Interactive & Zero-Knowledge Proofs

- **Kernel:** a randomized interactive protocol drives error down exponentially; a
  proof can convince _without transferring_ the underlying knowledge.
- **Transfer:** dialogue with unpredictable probing beats monologue (their random
  "why?" hits joints you'd skip). Reputation is a zero-knowledge protocol — each
  delivery shrinks doubt without exposing internals.
- **Break:** **conviction is not understanding.** Being convinced while learning
  nothing reusable is a feature in crypto and a trap in learning. Decide which protocol
  you are running.

## K8. Behavioral Verification of Understanding

- **Kernel:** understanding is a hidden internal state, observable only through its
  lossy, lagged, noisy projection onto action across _varied_ instances.
- **Transfer:** the only honest verifier of "I understand" is regeneration on a new
  instance with different surface features — and changed downstream behavior.
- **Break:** four confounds — akrasia (understood, didn't act), cargo-cult (acted
  without understanding), latency (surfaces later, or as restraint), tacit knowledge
  (shows only in action). One action is one coin toss; sample many.

## K9. Modeling > Solving

- **Kernel:** in complexity theory the central work is _modeling_ — making
  definitions and asking the right question — more than solving a fixed one.
- **Transfer:** most misery is solving a well-defined _wrong_ problem efficiently.
  Leverage is upstream, in problem selection. Optimize for _important_, not
  _announceable_ (announceability is a corrupted verifier).
- **Break:** endless re-framing is its own failure; modeling must terminate in a
  testable commitment.

## K10. Hardness ↔ Randomness — bootstrapping a verified core

- **Kernel:** a hard instance hides entropy, and once you understand _how_ a process
  uses a resource you can reduce it _and_ reuse it to manufacture more — the
  Nisan–Wigderson move, "the first million is hard; the rest follow."
- **Transfer:** bootstrap from a small core. Compounding is composition (K6) over
  **checked** units (library learning) — each verified result becomes a reusable node,
  so depth grows without re-derivation. The duality supplies the _bootstrapping_; this
  skill adds the demand that the reused unit be _verified_ (K11 is how it becomes
  reusable).
- **Break:** unverified foundations cap depth (you keep re-deriving), and compounding
  on vibe-grade units silently accumulates error. Reuse is lossy (K6) — a verified node
  pulled out of its regime is no longer verified.

## K11. Reduction — a partial order of hardness

- **Kernel:** relate two problems whose _absolute_ difficulty is unknown by
  translating one into the other — building a partial order of hardness instead of
  measuring it. A good reduction maps **witnesses, not just yes/no answers**: a
  solution to the target reconstructs a solution to the source.
- **Transfer:** to judge an unknown, reduce it to something you _can_ check. Acceptance
  criteria are a reduction of fuzzy intent to a checkable target — honest only if they
  preserve the witness (a passing artifact actually satisfies the intent, not a proxy
  of it, K1). Most of the work is _modeling the reduction_ (K9), not solving.
- **Break:** the reduction can blow up the instance or erase the very structure that
  made _your_ instance easy (K2). And one that preserves the _answer_ but not the
  _witness_ proves difficulty-equivalence while handing you nothing constructive —
  check which kind you have.

## K12. Locality & Robust Local Checking — SAT, PCP

- **Kernel:** global correctness decomposes into many _small, local_ consistency
  constraints (why SAT is universal — every computation step is local). With a robust
  enough encoding, checking a **few random** local constraints suffices (PCP) — and for
  some problems even an _approximate_ answer is exactly as hard as a perfect one
  (Håstad: random guessing meets 7/8 of 3-clauses; 7/8 + ε is already NP-hard).
- **Transfer:** verification scales by locality. Read a large agent diff the way a PCP
  verifier reads a proof — spot-check local invariants on the riskiest hunks instead of
  re-deriving the whole thing; decompose intent into local, independently-checkable
  acceptance constraints.
- **Break:** spot-checking is sound only if the encoding is _robust_ — on a fragile
  artifact a passing local check says nothing global (most real code is not a PCP). And
  the approximation-hardness edge cuts against K2: "just handle the common case" is
  **not** always cheaper.

## K13. Barriers — when your method cannot reach the target (relativization, Natural Proofs)

- **Kernel:** when a question resists for decades, complexity theory abstracts the
  _entire class of techniques_ tried and proves they _cannot_ resolve it
  (relativization, Natural Proofs, algebrization). A barrier is a proof _about proofs_,
  not about the problem.
- **Transfer:** when you keep failing to break or verify a claim, stop trying harder
  and ask whether your _whole approach_ has a structural blind spot — every test you
  ran probes only behavior someone already imagined (a Natural-Proofs-shaped hole;
  green CI is exactly this). Name the barrier, then _switch_ techniques.
- **Break:** a barrier becomes an excuse the moment you stop there — it bounds _one_
  toolkit, not the truth, which may still be reachable by a different method. "My
  verifier can't see it" is not "it's unverifiable" (Natural Proofs limits natural
  proofs, not all proofs).

## K14. Completeness — find the keystone that captures the whole

- **Kernel:** a single _complete_ problem can stand in for an entire class — solve it
  and you solve all (SAT for NP); separate it and you separate all. The hardest problem
  is the universal handle.
- **Transfer:** to audit a sprawling argument or system, find its _complete_ claim —
  the one load-bearing assumption every other part reduces to (K11). Verify or break
  _that_; don't spread attention uniformly across the easy parts.
- **Break:** not every argument has a keystone. Some are genuinely _conjunctive_ — many
  independent load-bearing parts, each its own proof obligation. Forcing a single
  complete claim where none exists manufactures a false single-point-of-failure.

## Guardrails — Do Not Confuse These

- **recognition** with **regeneration** (the central error this skill exists to catch)
- **conviction** with **understanding** (zero-knowledge transfers belief, not skill)
- **analogy** with **evidence** (structure mapping suggests; it does not prove)
- a **verifier for a proxy** with a **verifier for the target** (Goodhart)
- a reduction that **preserves the answer** with one that **preserves the witness** (equivalence proven vs solution recovered)
- a **local check passing** with **global correctness** (sound only under a robust encoding)
- a **YES-certificate** with a **NO-certificate** (real understanding certifies the failing instances too — co-NP / "good characterization")
- **worst-case anxiety** with **your actual instance** (adversarial vs structured)
- **computational hardness** (erodible) with **information-theoretic hardness** (irreducible)
- **compounding** (verified, sequential) with **accumulation** (unverified, stored)
- a **single objective function** with a **life or career** (plural, incommensurable)
- **modeling forever** with **modeling to a testable commitment**
