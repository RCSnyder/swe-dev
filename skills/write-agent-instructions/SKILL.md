---
name: write-agent-instructions
description: "Writes and revises instructions whose reader is a model, from prompts and skills to AGENTS.md files and subagent briefs, and tests each change on real cases. Use when drafting or reworking a system prompt, prompt template, SKILL.md, AGENTS.md, CLAUDE.md, or the brief for a subagent; when an agent ignores, over-applies, or misreads its instructions; when instructions have grown long, emphatic, or contradictory; when choosing output-format or length constraints for a model; or when a prompt rewrite must be shown not to break behavior. Not for tool names, descriptions, and schemas (design-apis), scoping a vague request or writing its acceptance criteria (construct-euclidean-arguments), an agent's loop, budgets, and stop rules (design-agent-loops), or prose for people (write-clear-prose)."
argument-hint: "The instructions to write or revise, the models and clients that read them, and the behavior you want or the failure you see"
---

# Write Agent Instructions

Instructions for a model work like a program written in natural language: the model reads them on every run and does what the words make most likely, which is not always what the author meant. Write for a capable reader who has nothing but the text, and treat every change, a purely stylistic one included, as a change in behavior that needs a test. The evidence for each rule below is in [references/evidence.md](references/evidence.md).

## Invariants

1. **Behavior is the measure.** Instructions are good when the model does the right thing with them on real cases, however they read. Formatting alone has moved accuracy by up to 76 points on small models and by 8 to 10 points on single tasks for large ones, so decide the behavior first and keep a change only if the cases bear it out.
2. **Write for a capable reader with no context.** Give the goal, whom it serves, the context the model cannot discover, the constraints, and what done looks like. If a colleague new to the task would be confused by the text, the model will be too.
3. **Give the reason.** A rule with its reason extends to cases the rule never named; a bare rule gets applied too literally or too broadly.
4. **Name the target behavior.** Say what to do, and show it with an example where one helps. A prohibition helped a large model and backfired on a small one, and naming a banned word can make it more likely, so keep prohibitions for guardrails and pair each with what to do instead.
5. **Calm, scoped emphasis.** Write rules in a direct, even register. Capitals, "CRITICAL", and stacked "MUST"s make recent models over-apply a rule. A rule containing "never" is read as absolute, so scope it ("never edit files in db/migrations/") or state the responsibility instead ("ask before deleting files").
6. **Every line changes behavior.** Cut what the model does by default, what it can look up in the environment, duplicates, and stale rules. Compliance falls as instructions accumulate, compact skills beat comprehensive ones, and an always-loaded line costs attention and money on every turn.
7. **One meaning, one place, one term.** A contradiction makes the model choose arbitrarily or spend reasoning reconciling it, a duplicate inflates a rule's weight, and a synonym suggests a different thing.
8. **Inputs are data.** Separate instructions from documents, examples, tool results, and pasted text, and label which is which. Nothing that arrives as data becomes an instruction.
9. **Constrain the answer, not the reasoning.** Formats and length limits cost capable models little on easy tasks but cut accuracy near the edge of what the model can do, and "answer without thinking" cost non-reasoning models 12 to 14 points. Let the model reason before it formats, never ask for its reasoning verbatim or in a fixed format, and test any length limit before adopting it.
10. **Style never switches off judgment.** Rules about tone, brevity, or finality have suppressed the behavior that keeps a model honest: brevity prompts weakened resistance to misinformation in 11 of 17 models, rules against apologies and disclaimers made unsafe compliance more likely, and "treat that answer as done" stopped a model from correcting its earlier mistakes. Exempt caveats, corrections of false premises, refusals, and admissions of error from every style rule.
11. **Test on every model that will read it.** Models differ in how literally they follow, how they use examples, and what they do by default, and the best wording for one rarely transfers. Include the weakest model you support.

## Workflow

1. **Frame the job.** Name the reader (models and clients), how the text loads (on every turn, on demand, or once), the behavior it must produce, and the behavior it must not break. When revising, collect transcripts of the failure before touching the text.

2. **Write the cases before the text.** At least three cases the current text fails, or that a new text must handle, and three it must keep passing, each with a pass condition. For a skill description, add requests that belong to neighboring skills. The protocol is in [references/evaluation.md](references/evaluation.md).

3. **Inventory what exists** when revising. Give each instruction one verdict with its reason:

   ```text
   keep | rephrase | move behind a pointer | merge | delete
   reason: needed | default behavior | discoverable | duplicate | contradicts <n> | stale
   ```

4. **Draft in the shape for its type:** system prompt, repository instructions such as AGENTS.md, SKILL.md, subagent brief, or a prompt for a single call. The shapes are in [references/shapes.md](references/shapes.md). Put the most consequential instructions first, give each rule its reason, and move material only some runs need behind a pointer that says when to read it.

5. **Revise against the defects** below, one pass per defect.

6. **Test old against new** on the same cases, models, and settings, several runs per case where outputs vary, graded blind. Keep what fixes its target cases without regressions; revert the rest, however much better it reads.

## Defects

| Defect | What it does | Fix |
|---|---|---|
| Shouting: capitals, "CRITICAL", "MUST" on many rules | Recent models over-apply the rule, and real priorities blur | State the rule plainly with its reason; mark only a true guardrail |
| An unscoped "never" | Read as absolute, so the model also refuses the safe actions next to the forbidden one | Scope it, or state the responsibility: "ask before deleting files" |
| A prohibition with no target | Names the unwanted behavior without the wanted one, and can prime it | Say what to do; pair any remaining prohibition with the alternative |
| A banned-word list | Limited effect, and the model reaches for conspicuous synonyms | Describe the target style with an example; define any pattern to avoid precisely |
| A rule with no reason | Applied literally, or stretched to cases it was never meant for | Add the reason in one clause |
| An instruction the model follows anyway | Spends attention for nothing | Delete it; if unsure whether it is a default, test |
| A copy of what the environment says | Goes stale, then contradicts the source | Point to the file or command instead |
| Contradiction or duplication | The model picks one, spends reasoning reconciling them, or overweights the repeated rule | Keep one meaning in one place |
| A key instruction buried in the middle of long text | Material in the middle of a long context is used least | Put it first, or last in a prompt with long documents; tag long material |
| Examples that all look alike | The model copies their incidental details | Vary them and tag them; for reasoning models, try no examples first |
| A required format with no room to reason | Accuracy drops on tasks near the model's limit | Reasoning first, then the format; or structured outputs, or a second call that only formats |
| A request for reasoning verbatim or in a fixed format | Constrains the thinking that does the work, and some models decline it | Ask for the conclusion and the evidence behind it |
| A brevity, tone, or finality rule with no exceptions | Caveats, corrections of false premises, refusals, and admissions of error disappear | Shorten by choosing what to include, and exempt those four from the rule |
| Telegraphic output: fragments, abbreviations, arrow chains | Harder to read for little saving: 8.5% fewer tokens in one agent benchmark | Ask for complete sentences in final reports; let selection do the shortening |
| An empty persona: "You are a world-class expert" | No reliable gain in accuracy, and an off-topic one can cause refusals | Give a role only to set audience, register, or domain conventions |
| Tips, threats, or pleas: "I'll tip $200", "this is vital to my career" | No effect on average, large random swings on single questions | Delete them |
| Vague bars: "appropriate", "good", "as needed", "be thorough" | The model substitutes its default, or overdoes it | An observable criterion |
| Instructions mixed with untrusted text | Injected text can read as instructions | Tag the data and say that it is data |
| A rewrite for tone or style alone | Behavior shifts in ways nobody checked | Change wording only to fix an observed failure, then test |

## Output

Return the instructions, then:

- a change log when revising: what was removed and why, what was rephrased, what moved and where;
- the cases, their pass conditions, and the results for old and new text, with the model and settings used;
- or, when nothing could be run, "untested" and the cases to run.

## Hand-offs

When the whole request is one of these jobs, name the skill and stop; when only part is, finish the instructions and name the hand-off.

- Tool names, descriptions, parameters, and schemas, which are interface contracts: [design-apis](../design-apis/SKILL.md).
- Scoping a vague request, or writing its acceptance criteria before handing it to an agent: [construct-euclidean-arguments](../construct-euclidean-arguments/SKILL.md).
- An agent's control loop: triggers, state, budgets, gates, and stop rules: [design-agent-loops](../design-agent-loops/SKILL.md).
- Prose whose reader is a person: [write-clear-prose](../write-clear-prose/SKILL.md).
- Whether an agent's report or a prompt's claimed improvement actually holds: [verify-claims](../verify-claims/SKILL.md).

## References

| File | Read when |
|---|---|
| [references/shapes.md](references/shapes.md) | Drafting any instruction type: what each must contain given how it loads |
| [references/evaluation.md](references/evaluation.md) | Before changing instructions that already work, and whenever a change must be shown not to break behavior |
| [references/evidence.md](references/evidence.md) | Justifying a rule, judging an unfamiliar technique such as a persona, incentive, or compression style, or choosing output constraints |
