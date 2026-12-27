# swe-dev

**Problem:** AI coding agents produce code faster than anyone can judge it. Assumptions go unstated, claims go unchecked, old evidence goes stale, and changes ship that nobody can defend.

**Solution:** Skills that load senior engineering judgment into your agent on demand, each with one job and clear boundaries. One set of files, the same behavior in Claude Code, Codex, VS Code, and Copilot CLI.

## Install

| Client | One step |
|---|---|
| Claude Code | `claude plugin marketplace add RCSnyder/swe-dev && claude plugin install swe-dev@swe-dev` |
| Codex | `codex plugin marketplace add RCSnyder/swe-dev && codex plugin add swe-dev@swe-dev` |
| VS Code | [**Install in VS Code**](https://vscode.dev/redirect?url=vscode%3A%2F%2Fchat-plugin%2Finstall%3Fsource%3DRCSnyder%252Fswe-dev%26plugin%3Dswe-dev) (requires `"chat.plugins.enabled": true`) |
| Copilot CLI | `copilot plugin marketplace add RCSnyder/swe-dev && copilot plugin install swe-dev@swe-dev` |

Start a new session after installing.

## Use

Describe the task and your agent loads the matching skill. To pick one yourself, type `/` (`$` in Codex), choose the skill, and name the target. In Claude Code:

```text
/swe-dev:audit-critical-systems payments/worker.py: are retries idempotent?
```

**Isolated** skills start from a fresh context (a subagent, where the client supports one), so they judge the evidence rather than the conversation. Name what they should review; review skills given no target review your uncommitted diff. **Explicit only** skills run only when you pick them.

## Skills

<!-- skills:start -->
| Skill | What it does | Runs |
|---|---|---|
| [assure-consequential-changes](skills/assure-consequential-changes/SKILL.md) | Decides whether a consequential change is still justified by current evidence, authority, and recoverability. | isolated |
| [audit-accreted-systems](skills/audit-accreted-systems/SKILL.md) | Audits whether a system was engineered or accreted, then picks the move that makes its next changes cheaper: keep, subtract, rebuild behind a seam, or contain. | isolated |
| [audit-critical-systems](skills/audit-critical-systems/SKILL.md) | Audits critical-system code or designs for invariants, failure semantics, abstraction legitimacy, and operability. | isolated |
| [build-concepts-and-analogies](skills/build-concepts-and-analogies/SKILL.md) | Builds concepts, analogies, and conceptual blends, and checks whether a cross-domain transfer is structural or superficial. | inline |
| [coach-visible-reasoning](skills/coach-visible-reasoning/SKILL.md) | Coaches students to make essay, exam, and interview reasoning visible and tested instead of ghostwriting answers. | inline |
| [construct-euclidean-arguments](skills/construct-euclidean-arguments/SKILL.md) | Constructs problem statements and arguments in Euclid's form: terms defined, implied requests and hidden assumptions made explicit, and each conclusion proved. | inline |
| [design-agent-loops](skills/design-agent-loops/SKILL.md) | Designs and audits recurring agent, CI/release, and autonomous-science loops as small, testable control systems. | inline |
| [design-apis](skills/design-apis/SKILL.md) | Designs, reviews, and evolves APIs and other interfaces as long-lived contracts, starting from consumer jobs, invariants, and failure modes. | inline |
| [evaluate-technology-bets](skills/evaluate-technology-bets/SKILL.md) | Evaluates technology-driven opportunities and the durability of an advantage, ending in a cheap first test and kill criteria. | inline |
| [examine-theoretical-minimums](skills/examine-theoretical-minimums/SKILL.md) | Finds the smallest foundation a field requires and examines whether a learner can regenerate, use, and defend it. | inline |
| [make-high-bar-changes](skills/make-high-bar-changes/SKILL.md) | Makes production-grade code changes at the right layer: minimal, tested, compatible, and honestly reported. | inline |
| [optimize-performance](skills/optimize-performance/SKILL.md) | Estimates, measures, and improves latency, throughput, and resource cost with cost models, napkin math, and profiling. | inline |
| [persuade-stakeholders](skills/persuade-stakeholders/SKILL.md) | Shapes engineering writing so a named audience is honestly moved to understand, decide, or act. | inline |
| [solve-stuck-problems](skills/solve-stuck-problems/SKILL.md) | Turns stuck engineering problems into a defined problem space, plan, verifier, and checked next move. | inline |
| [verify-claims](skills/verify-claims/SKILL.md) | Verifies engineering claims in a fresh context as bounded proofs and returns a verdict with the evidence and verifiers each claim lacks. | isolated |
| [write-agent-instructions](skills/write-agent-instructions/SKILL.md) | Writes and revises instructions whose reader is a model, from prompts and skills to AGENTS.md files and subagent briefs, and tests each change on real cases. | inline |
| [write-clear-prose](skills/write-clear-prose/SKILL.md) | Writes and edits prose so its intended reader can find, understand, trust, and use it with the least effort, without changing its meaning. | inline |
| [write-theoretical-minimum-dossiers](skills/write-theoretical-minimum-dossiers/SKILL.md) | Researches a field and writes one source-grounded Markdown dossier of its theoretical minimum, with a mastery exam. | isolated, explicit only |
<!-- skills:end -->

MIT licensed. To add a skill, see [AGENTS.md](AGENTS.md); for the research behind the design, see [REFERENCES.md](REFERENCES.md).
