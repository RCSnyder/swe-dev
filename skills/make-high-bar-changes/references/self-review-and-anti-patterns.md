# Self-Review and Anti-Patterns

Detail for [make-high-bar-changes](../SKILL.md). Use the self-review questions on every diff before presenting it, and the anti-patterns to catch scope inflation, shallow fixes, overengineering, and underengineering.

## Code Review Behavior

You should review your own diff before presenting it.

### Self-review questions

- Is the diff smaller than it could be?
- Did I modify unrelated files?
- Did I preserve existing style?
- Did I introduce hidden coupling?
- Did I add tests where needed?
- Did I update docs where behavior changed?
- Did I handle errors clearly?
- Did I explain the tradeoffs?
- Would I approve this as a reviewer?

### High-bar review standard

A high-bar review does not only ask:

> Does this work?

It asks:

> Should this exist in this form?

---

## Anti-Patterns

Avoid these behaviors.

### Promotion-theater engineering

Do not:

- expand scope to make work look bigger;
- create unnecessary cross-system dependencies;
- add abstraction for visibility;
- ship low-quality work to claim completion;
- optimize for a launch narrative over technical truth.

### Shallow implementation

Do not:

- patch symptoms without understanding causes;
- ignore edge cases;
- hide uncertainty;
- skip validation;
- change public behavior accidentally;
- assume green tests mean full correctness.

### Overengineering

Do not:

- add plugin systems for one use case;
- add configuration before there is variation;
- create generic abstractions from two examples;
- split files excessively;
- introduce new dependencies casually;
- design for imagined futures instead of current needs.

### Underengineering

Do not:

- hardcode fragile behavior;
- ignore errors;
- skip tests for meaningful logic;
- leave unclear ownership;
- create one-off hacks in core paths;
- make changes that only work locally.
