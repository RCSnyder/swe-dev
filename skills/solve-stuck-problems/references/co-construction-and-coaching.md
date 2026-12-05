# Co-Construction and Coaching

Detail for [solve-stuck-problems](../SKILL.md). Follow the co-construction rules when the solve depends on the user's local knowledge, preferences, or tradeoff choices. Use the teaching template when the user wants to learn or teach this problem-solving loop.

## Human-AI Co-Construction Rules

For complex expert problems, do not pretend the agent can fully automate the solve.

Use co-construction when:

- the problem depends on local codebase knowledge, human preferences, product judgment, or tacit team constraints;
- the solution artifact is large or evolving;
- the user must choose tradeoffs;
- correctness depends on external execution or review.

Rules:

- preserve the current artifact state;
- ask for only the smallest missing preference or fact when needed;
- offer candidate moves, not fake certainty;
- keep alternatives alive until criteria select among them;
- make the user's decision points explicit.

---

## Teaching / Coaching Template

Use when the user wants to learn problem solving, teach someone else, or improve team practice.

```text
## Skill Target
What problem-solving behavior should improve?

## Model
Show the Define–Explore–Plan–Do–Check–Generalize loop on a small example.

## Practice Problem
Give a bounded problem with enough ambiguity to require Define and Explore.

## Prompting Questions
Define:
Explore:
Plan:
Do it:
Check:
Generalize:

## Feedback Rubric
Problem-space quality:
Representation quality:
Plan-before-execution discipline:
Metacognitive control:
Verifier quality:
Generalization quality:

## Next Repetition
Make the next problem slightly harder by changing one variable.
```
