# Contributing to swe-dev

This repo is one plugin that must behave the same in Claude Code, Codex, VS Code, and Copilot CLI. To keep that true:

- **One job per skill:** `skills/<name>/SKILL.md`. Do not add root `agents/`, `commands/`, or client-specific folders. Not every client loads them, so behavior would diverge.
- **Names:** an imperative verb from the [verb table](#verbs), then its object, equal to the directory name, such as `verify-claims` (lowercase, hyphens, at most 64 chars). The object names what the skill works on in the words users bring, such as `claims`, `stuck-problems`, or `critical-systems`. No `swe-dev-` prefix: clients already namespace plugin skills, for example `/swe-dev:verify-claims` in Claude Code.
- **Descriptions** (third person, at most 1024 chars): one sentence on what the skill does, then `Use when ...` with its triggers, then `Not for ...` naming the skill that owns each nearby job. Agents choose skills from the name and description alone, and some clients drop descriptions when many skills are installed, so overlapping names or triggers send requests to the wrong skill. If a new skill overlaps an existing one, sharpen or merge instead. A description may open with its own verb ("Verifies ...") but never with another skill's.
- **Isolation:** give `context: fork` (with `background: false` and a quoted `argument-hint`) only to task-shaped review or research skills that should judge evidence in a fresh context, and include the "Running isolated" section from an existing isolated skill. Codex runs every skill inline, and that section keeps its behavior the same. Keep interactive skills inline.
- **Explicit-only skills:** set `disable-model-invocation: true` and mirror it for Codex in `agents/openai.yaml` with `policy: allow_implicit_invocation: false`.
- **Size:** `SKILL.md` holds the invariants, workflow, and output contract, under 500 lines. Long material goes in `references/`, one level deep, linked from `SKILL.md` with when to read it. Link other skills as `../<name>/SKILL.md`.
- **Skill text:** a `SKILL.md` and its references are instructions a model reads, so rewording them changes behavior. Write them with [write-agent-instructions](skills/write-agent-instructions/SKILL.md), change text that works only to fix an observed failure, and test the change on the models your clients use. Pages for people, such as the README, follow [write-clear-prose](skills/write-clear-prose/SKILL.md). The evidence is in [REFERENCES.md](REFERENCES.md#skill-text).
- **Manifests:** `plugin.json` (Agent Plugins 1.0) is read by Codex, VS Code, and Copilot CLI; `.claude-plugin/plugin.json` by Claude Code; `.claude-plugin/marketplace.json` by every client. Keep name, version, and description identical across the three. Release Please bumps versions.
- **Generated content:** the README skill table and the tables of contents in long reference files are generated. Never list or count skills by hand.
- **Sources:** cite the evidence for a repo-wide rule in [REFERENCES.md](REFERENCES.md), and for one skill's method in that skill's `references/`. Commit messages say what changed, not where the idea came from.
- **Commits:** Conventional Commits, for example `feat(swe-dev): add <skill>`.

## Verbs

A skill's verb says what kind of work it does, so people and agents can tell skills apart before reading a description. Each verb has one meaning. Two skills may share a verb when their objects differ. Add a verb only when none of these fits, give it a meaning no other row covers, and avoid vague verbs such as `check`, `handle`, `manage`, or `process`. The evidence for these rules is in [REFERENCES.md](REFERENCES.md#names).

| Verb | Means |
|---|---|
| `assure` | Decide whether a change, made or proposed, is still justified by current evidence |
| `audit` | Inspect an existing system or design against its invariants and failure modes |
| `build` | Create concepts, analogies, or models that carry understanding to new problems |
| `coach` | Help a person improve their own reasoning without doing the work for them |
| `construct` | Assemble a problem statement or argument from definitions, premises, and proofs |
| `design` | Decide the shape of something before it is built, such as a loop or an interface |
| `evaluate` | Judge whether an opportunity or option is worth a bet |
| `examine` | Question a person to find what they understand and can regenerate |
| `make` | Carry out a code change, from diagnosis to a tested, reviewable diff |
| `optimize` | Reduce a measured cost such as latency, throughput, or memory |
| `persuade` | Move an audience, honestly, to understand, decide, or act |
| `solve` | Find a checked way forward on a problem that is stuck |
| `verify` | Decide whether a claim someone made is demonstrated, bounded to the evidence |
| `write` | Produce or revise a text so its reader, a person or a model, can understand and use it |

## Check

After adding or changing a skill, run:

```bash
pip install pyyaml
python scripts/validate.py --fix
```

`--fix` regenerates the derived content, then checks manifests, frontmatter, names against the verb table, links, and old names, and runs every skill's tests. CI runs the same check without `--fix`.
