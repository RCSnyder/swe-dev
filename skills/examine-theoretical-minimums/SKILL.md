---
name: examine-theoretical-minimums
description: "Finds the smallest foundation a field requires and examines whether a learner can regenerate, use, and defend it. Use when someone wants to know what they must really learn for a target capability, have a learning plan or curriculum cut for gaps and excess, plan deliberate practice, work problems with a hint ladder, test whether they actually understand something, or defend their understanding under questioning. Not for a durable written dossier (write-theoretical-minimum-dossiers, invoked explicitly), verifying an engineering claim or PR (verify-claims), or student essays (coach-visible-reasoning)."
argument-hint: "A field, target capability, learning plan, or claimed understanding to examine"
---

# Examine Theoretical Minimums

Find the smallest set of load-bearing knowledge a person must own to do serious work in a defined scope. Then test whether that knowledge can be regenerated, used, and defended rather than merely recognized.

Use this skill when the user wants to inspect the proposed minimum interactively, expose prerequisite gaps, reduce an overgrown curriculum, attempt mastery tests, or defend an understanding under questioning.
When the user wants a complete durable dossier, tell them to run [write-theoretical-minimum-dossiers](../write-theoretical-minimum-dossiers/SKILL.md) explicitly by name, for example `/swe-dev:write-theoretical-minimum-dossiers <topic>` in Claude Code (other clients list it in their `/` or `$` skill menu); that skill is explicit-only, so never invoke it yourself or produce a competing dossier here.

## Invariants

These rules translate the Landau-inspired brief behind this skill (https://www.youtube.com/watch?v=KDI2xaLDMIo) into domain-general practice. Treat that brief as inspiration, not as verified historical evidence.

1. **Define the minimum.** Find the few load-bearing units without which the target capability repeatedly fails. Do not confuse "minimum" with elementary.
2. **Require ownership.** A learner owns a unit only when they can rebuild its central argument, model, procedure, or evidence chain without notes.
3. **Grade the process.** Inspect assumptions, decomposition, representations, intermediate checks, recovery from dead ends, and boundary awareness before grading the final answer.
4. **Use productive struggle.** Let the learner attempt a problem before revealing help. Time-box the attempt and use a graduated hint ladder; difficulty is evidence, not a virtue by itself.
5. **Require defense.** Ask the learner to explain and defend a source or solution as if responsible for it, including assumptions, errors, and limitations.
6. **Label every important statement** as sourced observation, result under explicit assumptions, inference, synthesis, contested interpretation, or unknown. Never let the last four masquerade as the first two.
7. **Keep smallness and adequacy together.** A minimum is not an easy introduction, a popularity-ranked reading list, or everything worth knowing; record exclusions as carefully as inclusions.
8. **The model is never a source.** AI synthesis is Tier 5. Open a source before relying on it, say when one is inaccessible, and never reconstruct citations from memory.
9. **Verify before strong claims.** Stop at every hallucination tripwire ("the canonical text is…", "studies show…", an exact date, statistic, or quotation); if you cannot verify, narrow the wording or mark the uncertainty.
10. **Keep rigor humane.** Do not mistake endurance, speed, confidence, or conformity to an expected route for mastery, and preserve rigor without humiliation or exclusion theater.

## Workflow

1. **Pin the target capability.**
   State what serious work the learner should be able to do, at what level, in which context, and what is out of scope. A minimum without a target is just a preference list.
2. **Route by request.**
   - **Find or inspect a minimum interactively.**
     Use this compact loop:

     `target -> map -> ground -> compress -> examine -> defend -> revise`

     Return only what the current question requires.

     Read [references/minimum-method.md](references/minimum-method.md) for the minimum-finding method, the deletion questions, source discipline, and deep-structure kernels.
   - **Audit an existing curriculum or minimum** before extending it. Read [references/minimum-method.md](references/minimum-method.md) for the audit steps; do not reward length or formatting as evidence of rigor.
   - **"Do I actually understand X?" or "did I really get this PR or system?"** Read [references/understanding-test.md](references/understanding-test.md) and run its regeneration test on a novel instance instead of accepting recognition.
   - **Build expertise over time.** Read [references/deliberate-practice-plan.md](references/deliberate-practice-plan.md) and fill in the plan for the pinned target.
   - **Attempt problems, sit a mastery exam, or defend an understanding.** Read [references/examination-and-defense.md](references/examination-and-defense.md).
   - **A complete durable dossier.** Tell the user to invoke the dossier skill by name, as above. Do not reproduce a second competing dossier format.
3. **Compress by deletion.** For every candidate unit, ask what target performance becomes impossible, unreliable, or opaque without it and whether retained units can derive it cheaply. Remove a unit when no material failure can be demonstrated; add a missing unit when representative work repeatedly assumes it. Read [references/minimum-method.md](references/minimum-method.md) for the full deletion test and the preferred deep-structure units.
4. **Ground load-bearing claims.** Use the source tiers in [references/minimum-method.md](references/minimum-method.md). When current claims matter, browse current primary or official sources; a search result is a pointer, not evidence.
5. **Examine through regeneration, not recognition.** Let the learner make a real attempt before revealing help, time-box it, and climb the hint ladder in order: orienting question, relevant principle, partial structure, then worked solution. For assessment, declare allowed resources and intervention rules in advance, and grade the process before the answer. Read [references/examination-and-defense.md](references/examination-and-defense.md) for the mastery standard and the process rubric.
6. **Require a defense.** Ask the learner to rebuild the central argument without notes, answer "why is that true?" and "what would change your conclusion?", own errors in the presented material, and survive a strong counterexample or revise the claim precisely. Read [references/examination-and-defense.md](references/examination-and-defense.md) for the defense standard.
7. **Attack and revise.** For every strong synthesis, state the best competing organization and the boundary where it fails, then revise the minimum from what the examination and defense exposed. If an idea survives the strongest attack, say that it survives; do not manufacture a weakness. Read the falsification standard in [references/minimum-method.md](references/minimum-method.md).

## Output

Keep the response proportional to the question. When useful, use:

```text
Target capability:
Proposed minimum:
Why each unit survives:
Excluded / deferred:
Evidence and uncertainty:
Blank-page test:
Process rubric:
Defense prompt:
Next move:
```

Do not generate a full dossier here. When the user wants one, tell them to invoke the dossier skill by name.

The result is good when another expert can tell:

- what target capability defines the minimum;
- why each load-bearing claim is believed;
- why every retained unit survives deletion;
- what was deliberately excluded;
- where the evidence stops;
- what the organizing synthesis contributes beyond the sources;
- how to falsify the synthesis;
- how the learner approached an unseen problem;
- and what defense would prove that the reader can actually use the knowledge.

## References

| File | Read when |
|---|---|
| [references/minimum-method.md](references/minimum-method.md) | Finding, compressing, or auditing a minimum or curriculum; applying source tiers, hallucination tripwires, deep-structure kernels, or the falsification standard |
| [references/examination-and-defense.md](references/examination-and-defense.md) | Designing or running mastery tests, a hint ladder, a process rubric, or an oral defense |
| [references/understanding-test.md](references/understanding-test.md) | Someone asks whether they, or a teammate, actually understand a concept, system, PR, or work they did not author |
| [references/deliberate-practice-plan.md](references/deliberate-practice-plan.md) | The user wants a practice plan to build expertise over time |
