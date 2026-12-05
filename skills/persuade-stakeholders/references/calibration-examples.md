# Calibration Examples

## Weak claim -> evidence-aware RFC opening

```text
Weak: We need to replace the permissions system. The old one is confusing and bad.

Better:
Our current permissions layer has grown through one-off checks and team-specific exceptions. That makes authorization behavior hard to reason about during review and risky to change. This RFC proposes a phased migration to an attribute-based authorization model so policy logic can be expressed consistently, tested centrally, and extended without adding more scattered checks. The decision requested here is approval for a compatibility-preserving pilot on [scope].

Missing proof: exception count, recent bugs/incidents, migration cost, compatibility risk, benchmark or complexity evidence.
```

## Style request that should not become overconfident

```text
User asks: Make this sound more confident: Our refactor is obviously right because the old code is ugly.

Response pattern:
I would not make that more confident as written. The claim rests on taste, not evidence. A stronger version should name maintainability criteria.

Rewrite:
This refactor is worth reviewing because it reduces the number of places where request validation is implemented, gives the validation path a single testable entry point, and removes duplicated branches that have diverged over time. The main risk is regression in edge-case behavior, so reviewers should focus on compatibility tests and migration notes.
```
