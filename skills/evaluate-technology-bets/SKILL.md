---
name: evaluate-technology-bets
description: "Evaluates technology-driven opportunities and the durability of an advantage, ending in a cheap first test and kill criteria. Use when a new capability, cost drop, or market shift suggests a product, research, or career bet; when ranking candidate markets for one technology; or when asking which skills or advantages will survive as AI agents commoditize coding. Not for engineering change decisions (assure-consequential-changes), auditing claims (verify-claims), or inventing concepts (build-concepts-and-analogies)."
argument-hint: "The capability, market shift, product idea, or advantage to evaluate, and your available means"
---

# Evaluate Technology Bets

Is this technology-driven opportunity worth a first test, and will the advantage behind it last? Use this skill when a new capability, cost drop, or market shift suggests a product, research direction, market, or career move, or when someone asks which skills or advantages will survive as agents commoditize coding. It ends in a cheap first test with kill criteria, not a forecast.

## Invariants

1. Do not treat an idea as an opportunity until it has a change driver, user pain, path to action, and evidence plan.
2. An opportunity is not a trend: name what changed and who now has a painful unmet need.
3. For a new technology, always generate multiple market applications before ranking them.
4. When uncertainty is high, favor controllable next steps, small commitments, partnerships, and learning loops over elaborate forecasts.
5. Size the first move by affordable loss: what can be risked without ruin.
6. Set kill criteria before the first test runs.
7. Tier every advantage the bet relies on: computational advantages erode, trap-door advantages are rare, and only genuine trust, taste, and judgment come close to irreducible.
8. Do not over-ask. State the person's means and constraints as explicit assumptions and proceed.

## Modes

- **Opportunity evaluation:** a capability or market shift and a candidate product, research direction, or market. Run the workflow and return the Opportunity Memo.
- **Advantage durability:** a skill, position, or moat someone wants to keep. Read [references/durability-audit.md](references/durability-audit.md), fill its template, and return it.

## Workflow

1. **Frame the bet.** Name the capability or shift, the candidate users or markets, and the person's available means. If the question is only whether an advantage will last, switch to advantage durability. Route engineering change decisions to [assure-consequential-changes](../assure-consequential-changes/SKILL.md), claim audits to [verify-claims](../verify-claims/SKILL.md), and concept or analogy work to [build-concepts-and-analogies](../build-concepts-and-analogies/SKILL.md).

2. **Run the opportunity lens** (Shane and Venkataraman).

   Entrepreneurship is centrally about discovering, evaluating, and exploiting opportunities.

   Use an opportunity lens:

   - What changed?
   - What is now possible that was not possible before?
   - Who has a painful unmet need?
   - What resources or knowledge make this user unusually able to act?
   - What uncertainty remains?
   - What cheap test can reduce uncertainty?

3. **Start from available means** (Sarasvathy, effectuation).

   Under uncertainty, expert entrepreneurs often do not start with a fixed goal and prediction-heavy plan. They start with available means and act to shape the future.

   Use effectual prompts:

   - Bird in hand: Who are you, what do you know, and whom do you know?
   - Affordable loss: What can you risk without ruin?
   - Crazy quilt: Who can commit resources or co-create?
   - Lemonade: What surprises can be converted into advantage?
   - Pilot in the plane: What future can be shaped rather than predicted?

4. **Build and rank the market choice set** (Gruber, MacMillan, and Thompson).

   Emerging technologies often support multiple possible markets. Strong founders generate and compare a choice set before committing to one.

   Rank each market by:

   - pain severity
   - urgency
   - buyer clarity
   - reachable first customer
   - strategic fit
   - adoption friction
   - technical feasibility
   - proof path
   - expected learning rate

5. **Check durability.** If the bet depends on an advantage (a skill, data, relationships, or position), tier it with [references/durability-audit.md](references/durability-audit.md) and record the result under Available Means.

6. **Design the first proof.** Choose the cheapest affordable-loss test that would move confidence most, name partners who could commit resources, and write the kill criteria. To score or compare opportunities, or to prompt a choice set from a technology, read [references/opportunity-extras.md](references/opportunity-extras.md).

## Output

For opportunity evaluation, return the memo below. For advantage durability, return the template from [references/durability-audit.md](references/durability-audit.md).

```text
# Opportunity Memo

## Change Driver

## User Pain

## Why Now

## Available Means

## Market Choice Set

## Ranking

## Affordable-Loss Test

## Partners / Crazy Quilt

## First Proof

## Kill Criteria
```

## References

| File | Read when |
|---|---|
| [references/durability-audit.md](references/durability-audit.md) | The question is whether a skill, position, or advantage will last, or an opportunity rests on one |
| [references/opportunity-extras.md](references/opportunity-extras.md) | Scoring opportunity strength from 0 to 5, prompting a market choice set from a technology, finding reading on opportunity research, or citing sources |
