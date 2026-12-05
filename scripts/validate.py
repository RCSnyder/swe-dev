#!/usr/bin/env python3
"""Validate that swe-dev loads identically in Claude Code, Codex, and VS Code/Copilot.

Checks the portable contract every client shares:
  - plugin.json follows Agent Plugins 1.0 (Codex, VS Code, Copilot CLI).
  - .claude-plugin/plugin.json and marketplace.json follow Claude Code rules
    (the marketplace is also read by Codex, VS Code, and Copilot CLI).
  - Every capability is an Agent Skill in skills/<name>/SKILL.md; no
    client-specific components (agents/, commands/) that some clients skip.
  - Versions and descriptions agree across manifests.
  - Relative Markdown links resolve and the README lists every skill.

Usage: python scripts/validate.py   (exit 0 = pass)
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
PORTABLE_KEYS = {"$schema", "name", "version", "description", "author", "homepage",
                 "repository", "license", "keywords", "extensions"}
PLUGIN_NAME = re.compile(r"^[a-z0-9](?:[a-z0-9]|[.-](?=[a-z0-9]))*$")
SKILL_NAME = re.compile(r"^[a-z0-9](?:[a-z0-9]|-(?=[a-z0-9]))*$")
# Agent Skills spec fields plus extensions honored by Claude Code / VS Code and ignored elsewhere.
SKILL_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools",
              "argument-hint", "user-invocable", "disable-model-invocation"}
NON_PORTABLE_DIRS = ("agents", "commands", ".codex-plugin", "com.github.copilot")
LINK = re.compile(r"\]\(([^)\s#]+)(?:#[^)]*)?\)")

errors: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        errors.append(msg)


def load_json(rel: str) -> dict:
    try:
        return json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        errors.append(f"{rel}: {exc}")
        return {}


def check_manifests() -> tuple[str, str]:
    portable = load_json("plugin.json")
    claude = load_json(".claude-plugin/plugin.json")
    market = load_json(".claude-plugin/marketplace.json")
    release = load_json(".release-please-manifest.json")

    check(portable.get("$schema") == SCHEMA, f"plugin.json: $schema must be {SCHEMA}")
    check(not set(portable) - PORTABLE_KEYS,
          f"plugin.json: unknown keys {sorted(set(portable) - PORTABLE_KEYS)}")
    name = portable.get("name", "")
    check(bool(PLUGIN_NAME.match(name)) and len(name) <= 64, f"plugin.json: invalid name {name!r}")

    check(claude.get("name") == name, ".claude-plugin/plugin.json: name differs from plugin.json")
    for key in ("agents", "commands", "skills"):
        check(key not in claude, f".claude-plugin/plugin.json: drop '{key}'; default discovery is portable")

    entries = [p for p in market.get("plugins", []) if p.get("name") == name]
    check(len(entries) == 1, f"marketplace.json: needs exactly one '{name}' entry")
    check(isinstance(market.get("owner"), dict) and bool(market["owner"].get("name")),
          "marketplace.json: owner.name required")
    if entries:
        src = entries[0].get("source")
        check(isinstance(src, str) and src.startswith("./") and (ROOT / src / "plugin.json").is_file(),
              f"marketplace.json: source {src!r} must be './'-relative and point at this plugin")

    versions = {
        "plugin.json": portable.get("version"),
        ".claude-plugin/plugin.json": claude.get("version"),
        "marketplace.json metadata": market.get("metadata", {}).get("version"),
        "marketplace.json entry": entries[0].get("version") if entries else None,
        ".release-please-manifest.json": release.get("."),
    }
    check(len(set(versions.values())) == 1, f"version mismatch: {versions}")
    descs = {portable.get("description"), claude.get("description"),
             entries[0].get("description") if entries else None}
    check(len(descs) == 1, "description differs between plugin.json, .claude-plugin/plugin.json, marketplace entry")
    return name, portable.get("description", "")


def check_skills() -> list[str]:
    for d in NON_PORTABLE_DIRS:
        check(not (ROOT / d).exists(), f"{d}/: client-specific; ship the capability as a skill instead")
    names = []
    for skill_dir in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir()):
        rel = f"skills/{skill_dir.name}/SKILL.md"
        path = skill_dir / "SKILL.md"
        if not path.is_file():
            errors.append(f"{rel}: missing")
            continue
        text = path.read_text(encoding="utf-8")
        parts = text.split("---\n", 2)
        if not text.startswith("---\n") or len(parts) < 3:
            errors.append(f"{rel}: frontmatter must open on line 1 and close with ---")
            continue
        try:
            fm = yaml.safe_load(parts[1])
        except yaml.YAMLError as exc:
            errors.append(f"{rel}: frontmatter is not valid YAML: {exc}")
            continue
        if not isinstance(fm, dict):
            errors.append(f"{rel}: frontmatter must be a mapping")
            continue
        name, desc = fm.get("name"), fm.get("description")
        check(name == skill_dir.name, f"{rel}: name {name!r} must equal directory name")
        check(isinstance(name, str) and 0 < len(name) <= 64 and bool(SKILL_NAME.match(name)),
              f"{rel}: name must be 1-64 lowercase letters, digits, single hyphens")
        check(isinstance(desc, str) and 0 < len(desc) <= 1024, f"{rel}: description must be a 1-1024 char string")
        check(not set(fm) - SKILL_KEYS, f"{rel}: unknown frontmatter keys {sorted(set(fm) - SKILL_KEYS)}")
        hint = fm.get("argument-hint")
        check(hint is None or isinstance(hint, str), f"{rel}: argument-hint must be a quoted string")
        for flag in ("user-invocable", "disable-model-invocation"):
            check(fm.get(flag) is None or isinstance(fm[flag], bool), f"{rel}: {flag} must be boolean")
        names.append(skill_dir.name)
    check(bool(names), "skills/: no skills found")
    return names


def check_links(skill_names: list[str]) -> None:
    docs = [ROOT / "README.md", ROOT / "AGENTS.md", *sorted((ROOT / "skills").rglob("*.md"))]
    for doc in docs:
        text = doc.read_text(encoding="utf-8")
        for target in LINK.findall(text):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target):
                continue
            check((doc.parent / target).exists(), f"{doc.relative_to(ROOT).as_posix()}: broken link {target}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for name in skill_names:
        check(f"skills/{name}/SKILL.md" in readme, f"README.md: skill {name} not listed")


def main() -> int:
    name, _ = check_manifests()
    skills = check_skills()
    check_links(skills)
    if errors:
        print("\n".join(f"FAIL {e}" for e in errors))
        return 1
    print(f"OK {name}: {len(skills)} portable skills, manifests consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
