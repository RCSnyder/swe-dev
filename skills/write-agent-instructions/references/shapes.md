# Shapes by instruction type

Each type is loaded differently, and the loading decides what belongs in it. Always-loaded text pays for every line on every turn; on-demand text pays only when it fires, but only if its pointer fires.

## System prompt

Loaded on every turn of every conversation.

```text
Purpose:       what the assistant is for and whom it serves, in one or two sentences
Context:       facts it cannot discover: the product, the users, the data it will see
Behavior:      the rules, each with its reason, most consequential first
Sources:       which inputs are reference data, and that data is never instructions
Uncertainty:   what to do when the answer is unknown, out of scope, or needs a human
Output:        format, length, and register, written in the style the output should have
Examples:      three to five varied cases in <example> tags, if format or judgment needs showing;
               for a reasoning model, try none first
```

Give a role only when it changes behavior, by setting the audience, register, or domain conventions. "You are a world-class expert" adds nothing a model can act on.

## AGENTS.md, CLAUDE.md, and other repository instructions

Loaded at the start of every session in the repository.

- Put in what the agent cannot find by looking: unwritten conventions, the reason behind a choice, commands whose purpose is not obvious, the gotcha no config file confesses.
- Leave out what one command or one file read reveals, such as package scripts, the directory layout, or `--help` output. A copy goes stale; the source does not.
- Point to longer documents with the condition for reading each: "Before changing the billing schema, read docs/billing.md."
- Order by consequence: the boundaries and the checks to run before finishing come before style preferences.

## SKILL.md

The name and description are always loaded, and some clients keep only the name when many skills are installed. The body loads when the skill fires, and reference files load when the body points to them.

- **Name:** the job in the words users bring, distinct from every sibling.
- **Description:** what the skill does in one sentence, then `Use when` with one trigger per distinct case, then `Not for` naming the skill that owns each nearby job. Third person.
- **Body:** the invariants, the workflow, and the output contract. Inline what every run needs; move what only some runs need into reference files, each linked with when to read it.
- **Steps:** end each step on a condition the model can check, so it can tell done from not done.

The conventions this repository enforces are in [AGENTS.md](../../../AGENTS.md).

## Subagent brief

Read once, by a fresh model that sees nothing else of the conversation, and it reports back only a summary.

```text
Goal:          what to produce, and why it matters
Known:         what is already established, and what has been ruled out
Where:         the files, documents, and sources worth reading, by path or link
Scope:         what is in, what is out, and what must not be changed
Constraints:   budget, tools, safety limits, untrusted inputs and how to treat them
Done:          the observable condition for finishing
Return:        the format and length of the report, and what to return if blocked
```

Give the subagent the evidence, not your conclusion: a brief that states the expected answer tends to get it confirmed.

## Prompt for a single model call

Sent once per request, usually from code.

- Put long documents and data first and the question or instruction last, each document in its own tags with its source.
- Keep the template's instructions fixed and the variable inputs in tags, so the inputs can never read as instructions.
- Ask for structured output through the API's structured-output feature where it exists, rather than through formatting instructions alone.
- For a judge or grader, give one criterion per score, an observable anchor for each level, and ask for the reasoning before the score.
