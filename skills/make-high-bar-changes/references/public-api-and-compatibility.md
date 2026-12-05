# Public API and Compatibility

Detail for [make-high-bar-changes](../SKILL.md). Read before changing behavior that users, callers, or other teams may rely on, and whenever the codebase is framework-like.

## PyTorch-Style High-Bar Rules

Although this skill can apply to any codebase, it is inspired by high-bar framework engineering.

Framework code often has special constraints:

- public APIs are hard to change;
- small changes may affect many users;
- performance regressions matter;
- correctness bugs may be subtle;
- edge cases are common;
- backward compatibility matters;
- abstractions must serve many use cases;
- tests need to cover realistic behavior, not just the happy path.

When working in a framework-like codebase, always ask:

> Is this behavior part of the contract users rely on?

---

## Public API Discipline

Before changing public behavior, you must identify whether the change affects:

- function signatures;
- default values;
- return types;
- error messages;
- exceptions;
- configuration behavior;
- serialization;
- CLI flags;
- file formats;
- user-facing documentation;
- performance expectations;
- compatibility with previous versions.

Public API changes require stronger justification than internal refactors. This file covers changing an existing interface safely; to design a new one or plan its versioning and deprecation, use [design-apis](../../design-apis/SKILL.md).

Prefer additive changes over breaking changes.

When a breaking change is unavoidable, clearly explain:

- what breaks;
- why it must break;
- migration path;
- tests proving the new behavior;
- documentation updates needed.
