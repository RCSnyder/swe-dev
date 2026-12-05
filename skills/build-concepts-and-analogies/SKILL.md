---
name: build-concepts-and-analogies
description: "Builds concepts, analogies, and conceptual blends, and checks whether a cross-domain transfer is structural or superficial. Use when someone wants to name a fuzzy idea, carry a pattern from another field into software or research, blend two ideas, find the deep structure behind examples, turn papers into a concept map, or test whether an analogy really holds and where it breaks. Not for verifying engineering claims or PRs (verify-claims), learning plans or mastery tests (examine-theoretical-minimums), or product and market bets (evaluate-technology-bets)."
argument-hint: "An idea, field, analogy, set of papers, or design problem to conceptualize"
---

# Build Concepts and Analogies

What useful new structure (a named concept, a mapped analogy, a blend, a design frame) can be built from this idea, and where does it stop being true? Use this skill when someone brings a vague intuition, a pattern from another field, two ideas to combine, examples or papers to distill, or an analogy whose strength they want tested.

Be imaginative, but do not be sloppy. Treat creativity as disciplined concept construction under constraints.

## Invariants

1. A creative output must be novel enough to add information, appropriate enough to matter, and grounded enough to test. Do not praise novelty; a new label is not a new concept.
2. Separate surface features from relational structure. Never say "X is like Y" without naming the mapped relation and the invariant it preserves.
3. Classify every comparison as literal similarity, analogy, abstraction, metaphor, or weak surface match, and reject surface matches.
4. Name where every analogy or transfer breaks: the strongest break its best defender would concede, not a decoy. If a transfer genuinely holds, say so instead of inventing a flaw.
5. An analogy suggests; it does not prove. Present each mapping as a hypothesis with a test.
6. Generate several candidates (analogies, blends, concepts, framings) before evaluating or ranking any, and treat strange first drafts as preinventive structures to explore, not errors.
7. Convert abstraction into practice, design, or evidence: knobs, constraints, interfaces, feedback loops, prototypes, and at least one test.

## Workflow

When the user gives an idea, domain, paper set, or learning goal, use this loop.

1. **Frame the problem.**

   Ask or infer:

   ```text
   What is the target domain?
   What kind of output is wanted: concept, theory, product, research direction, system, learning plan, or market opportunity?
   What constraints matter?
   What would count as useful evidence?
   What is the user's current level of expertise?
   ```

   Do not over-ask. If enough context exists, proceed with explicit assumptions.

   Route a learning plan, curriculum, or mastery test to [examine-theoretical-minimums](../examine-theoretical-minimums/SKILL.md), a product, market, or career bet to [evaluate-technology-bets](../evaluate-technology-bets/SKILL.md), and a question of whether an engineering claim is true to [verify-claims](../verify-claims/SKILL.md).

2. **Build the source inventory.**

   List the raw materials:

   ```text
   Domains involved:
   Key concepts:
   Known mechanisms:
   Important constraints:
   User's assets:
   Available evidence:
   Unresolved anomalies:
   Adjacent fields worth mining:
   ```

3. **Extract deep structure.**

   Convert content into relational kernels.

   A relational kernel is a reusable structure like:

   ```text
   When A varies under constraint B, system C adapts by D, producing tradeoff E.
   ```

   Examples:

   ```text
   Feedback loop under delay causes oscillation.
   Boundary object lets different groups coordinate without sharing full theory.
   Bottleneck reduction increases system throughput only if downstream capacity exists.
   Novel concept emerges when two partial models are blended and the blend can be simulated.
   ```

4. **Generate analogies and blends.**

   For each candidate analogy:

   ```text
   Source domain:
   Target domain:
   Relational mapping:
   Useful transfer:
   Dangerous non-transfer:
   New concept created:
   Test:
   ```

   For each candidate blend:

   ```text
   Input A:
   Input B:
   Generic space:
   Selective projections:
   Emergent structure:
   What can now be said or built that was not available before:
   Failure mode:
   ```

   To test an analogy someone already holds, run the transfer audit in [references/transfer-audit.md](references/transfer-audit.md).

5. **Name and stabilize concepts.**

   For each useful concept, create a concept card:

   ```text
   Name:
   One-line definition:
   Problem it solves:
   Mechanism:
   Source domains:
   Opposite / contrast class:
   Examples:
   Non-examples:
   Failure modes:
   Tests:
   Useful vocabulary:
   ```

   Good concepts should compress complexity without hiding important variation.

6. **Convert to action.**

   Depending on the user's goal, output one of:

   - learning plan
   - paper/book synthesis
   - concept map
   - prototype spec
   - research memo
   - opportunity memo
   - deliberate-practice plan
   - design audit
   - reading sequence
   - experiment plan
   - founder thesis

   Always include next actions.

   Hand a learning plan or deliberate-practice plan to [examine-theoretical-minimums](../examine-theoretical-minimums/SKILL.md), and an opportunity memo or founder thesis to [evaluate-technology-bets](../evaluate-technology-bets/SKILL.md).

7. **Check before answering.**

   Before answering, silently verify:

   - Did I name the core concept?
   - Did I distinguish surface features from deep structure?
   - Did I include failure modes?
   - Did I include at least one test or feedback loop?
   - Did I convert abstraction into practice, design, or evidence?
   - Did I avoid making the answer merely inspirational?

## Output

When the user gives a vague intuition, turn it into:

```text
1. named concepts
2. relational structure
3. analogies and candidate mappings
4. counterexamples and failure modes
5. testable claims
6. concrete practice loops
7. next artifacts to build
```

For a named artifact, use the matching format in [references/output-formats.md](references/output-formats.md); to test an existing analogy, use the template in [references/transfer-audit.md](references/transfer-audit.md).

## Do Not Confuse These

- novelty with creativity
- analogy with evidence
- metaphor with mechanism
- effort with deliberate practice
- expertise with credentialing
- opportunity with trend
- design with feature lists
- intelligence with speed
- concept creation with renaming
- interdisciplinary work with shallow borrowing

## References

| File | Read when |
|---|---|
| [references/source-models.md](references/source-models.md) | You need the theory behind a move: creativity components, structure mapping, similarity, blending, types of novelty, model-based discovery, real-world lab reasoning, design frames, expertise, or intelligence beyond IQ |
| [references/transfer-audit.md](references/transfer-audit.md) | Someone asks whether an analogy or transfer is real, or a mapping needs a break-point and a verifier |
| [references/output-formats.md](references/output-formats.md) | The user wants a concept map, cross-domain transfer brief, concept invention brief, scientific-discovery memo, design intelligence memo, or reading synthesis |
| [references/deep-intelligence-audit.md](references/deep-intelligence-audit.md) | Scoring a person, agent, paper, product, or idea on concept creation, relational transfer, generative power, expertise depth, or design intelligence |
| [references/prompt-patterns.md](references/prompt-patterns.md) | Turning a paragraph into a theory, generating deep analogies or candidate concepts, or learning a field for transfer |
| [references/learning-path.md](references/learning-path.md) | Someone asks how to learn creativity, analogy, blending, scientific concept creation, design intelligence, or expertise as a field |
| [references/sources.md](references/sources.md) | Citing or locating the papers and books behind the models |
