# Contributing to swe-dev

This repo is one plugin that must behave identically in Claude Code, Codex, VS Code, and Copilot CLI. To keep that true:

- **Ship every capability as an Agent Skill:** `skills/swe-dev-<name>/SKILL.md`. Do not add `agents/`, `commands/`, or client-namespaced folders. Not every client loads those, so their behavior would diverge.
- **Frontmatter:** `name` equals the directory name (lowercase, hyphens, at most 64 chars). `description` (at most 1024 chars) says what the skill does and when to use it. Make each description distinct from the others, because overlapping descriptions make agents pick the wrong skill. Quote `argument-hint`.
- **Long material** goes in `references/` next to the `SKILL.md`, linked by a relative path. Cross-skill links use `../swe-dev-<other>/SKILL.md`.
- **Manifests:**
  - `plugin.json` (Agent Plugins 1.0) is read by Codex, VS Code, and Copilot CLI. `.claude-plugin/plugin.json` is read by Claude Code. `.claude-plugin/marketplace.json` is the marketplace every client reads.
  - Keep the name, version, and description identical across all three. Release Please bumps the versions.
- **README:** list every skill in the README table.
- **Commits:** use Conventional Commits, for example `feat(swe-dev): add <skill>`.

Before pushing, run:

```bash
pip install pyyaml
python scripts/validate.py
python -m unittest discover -s skills/swe-dev-theoretical-minimum-finder/scripts
```
