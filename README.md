# swe-dev

**Problem:** AI coding agents produce code faster than anyone can judge it. Assumptions go unstated, claims go unchecked, old evidence goes stale, and changes ship that nobody can defend.

**Solution:** 15 skills that load senior engineering judgment into your agent on demand. One set of files, the same behavior in Claude Code, Codex, VS Code, and Copilot CLI.

## Install

| Client | One step |
|---|---|
| Claude Code | `claude plugin marketplace add RCSnyder/swe-dev && claude plugin install swe-dev@swe-dev` |
| Codex | `codex plugin marketplace add RCSnyder/swe-dev && codex plugin add swe-dev@swe-dev` |
| VS Code | [**Install in VS Code**](https://vscode.dev/redirect?url=vscode%3A%2F%2Fchat-plugin%2Finstall%3Fsource%3DRCSnyder%252Fswe-dev%26plugin%3Dswe-dev) (requires `"chat.plugins.enabled": true`) |
| Copilot CLI | `copilot plugin marketplace add RCSnyder/swe-dev && copilot plugin install swe-dev@swe-dev` |

Start a new session after installing.

## Use

Describe your task and the agent loads the matching skill. For reliable results, name the skill yourself: type `/` (`$` in Codex), pick a `swe-dev-` skill, and add your request.

```text
/swe-dev-critical-systems-engineer audit the retry logic in payments/worker.py
```

## Skills

| Skill | Use it to |
|---|---|
| [high-bar-engineering](skills/swe-dev-high-bar-engineering/SKILL.md) | Make scoped, maintainable code changes with plans, tests, and self-review |
| [critical-systems-engineer](skills/swe-dev-critical-systems-engineer/SKILL.md) | Audit long-lived systems for invariants, failure modes, and operability |
| [performance-aware-engineering](skills/swe-dev-performance-aware-engineering/SKILL.md) | Design, profile, and optimize for latency, throughput, and resources |
| [verifier-first-thinking](skills/swe-dev-verifier-first-thinking/SKILL.md) | Pressure-test claims and AI-written code you didn't author |
| [change-assurance-engineer](skills/swe-dev-change-assurance-engineer/SKILL.md) | Review migrations and successor releases: what evidence still holds? |
| [justified-change](skills/swe-dev-justified-change/SKILL.md) | Decide whether a consequential change is justified by current evidence |
| [loop-systems-architect](skills/swe-dev-loop-systems-architect/SKILL.md) | Design bounded agent, CI, and release loops with recovery and escalation |
| [evidence-gated-loop-design](skills/swe-dev-evidence-gated-loop-design/SKILL.md) | Specify lifecycle gates, evidence, and authority for long-running loops |
| [structured-problem-solver](skills/swe-dev-structured-problem-solver/SKILL.md) | Get unstuck: define, explore, plan, execute, check, generalize |
| [euclidean-argument-constructor](skills/swe-dev-euclidean-argument-constructor/SKILL.md) | Turn design rationales into proofs with explicit assumptions |
| [rhetorical-engineering](skills/swe-dev-rhetorical-engineering/SKILL.md) | Write RFCs, PR descriptions, and incident reports that persuade honestly |
| [conceptual-intelligence-architect](skills/swe-dev-conceptual-intelligence-architect/SKILL.md) | Turn vague ideas into concepts, analogies, and testable next steps |
| [visible-thinking-coach](skills/swe-dev-visible-thinking-coach/SKILL.md) | Structure and stress-test reasoning before writing the answer |
| [theoretical-minimum-coach](skills/swe-dev-theoretical-minimum-coach/SKILL.md) | Find and test the smallest foundation for a field, interactively |
| [theoretical-minimum-finder](skills/swe-dev-theoretical-minimum-finder/SKILL.md) | Write a one-shot, source-grounded theoretical-minimum dossier (explicit invoke only) |

MIT licensed. Contributing: see [AGENTS.md](AGENTS.md).
