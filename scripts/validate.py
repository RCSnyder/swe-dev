#!/usr/bin/env python3
"""Check that swe-dev loads and behaves the same in Claude Code, Codex, VS Code, and Copilot CLI.

    python scripts/validate.py          check everything and run every test (scripts/ and skills/*/scripts/)
    python scripts/validate.py --fix    regenerate derived content first, then check

Derived content (the README skill table, tables of contents in long reference files) is
generated from the skills themselves, so adding a skill means adding one folder under
skills/ and running --fix. Nothing else counts or lists skills by hand.

Rules and where they come from:
  - Manifest and frontmatter shape: Agent Plugins 1.0 and the Agent Skills specification.
  - Third-person "what + when" descriptions, SKILL.md under 500 lines, reference files linked
    directly from SKILL.md, a table of contents on references over 100 lines: Anthropic skill
    authoring best practices.
  - Names are an approved verb plus its object (verify-claims), and no description opens with
    another skill's verb: the verb table in AGENTS.md is a controlled vocabulary, so a name says
    what kind of work its skill does. Sources: REFERENCES.md, "Names".
  - Every description names its triggers ("Use when") and its boundaries ("Not for"), and
    every skill a boundary names must exist: overlapping and catch-all skills are the main
    cause of wrong-skill routing.
  - Clients namespace plugin skills (/swe-dev:<skill>), so names never repeat the plugin name.
  - Explicit-only means explicit-only everywhere: Claude Code and VS Code read
    disable-model-invocation; Codex reads agents/openai.yaml policy.allow_implicit_invocation.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
README = ROOT / "README.md"
AGENTS = ROOT / "AGENTS.md"
REFERENCES = ROOT / "REFERENCES.md"
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
PORTABLE_KEYS = {"$schema", "name", "version", "description", "author", "homepage",
                 "repository", "license", "keywords", "extensions"}
PLUGIN_NAME = re.compile(r"^[a-z0-9](?:[a-z0-9]|[.-](?=[a-z0-9]))*$")
SKILL_NAME = re.compile(r"^[a-z0-9](?:[a-z0-9]|-(?=[a-z0-9]))*$")
SKILL_KEYS = {
    "name", "description", "license", "compatibility", "metadata", "allowed-tools",  # spec
    "argument-hint", "user-invocable", "disable-model-invocation", "context", "background",
}
NON_PORTABLE_DIRS = ("agents", "commands", ".codex-plugin", "com.github.copilot")
MAX_SKILL_LINES = 500
MAX_SUMMARY_CHARS = 160
TOC_MIN_LINES = 100
LINK = re.compile(r"\]\(([^)\s#]+)(?:#[^)]*)?\)")
HARDCODED_COUNT = re.compile(r"\b\d+\s+(?:[a-z-]+\s+)?(?:skills|agents)\b", re.IGNORECASE)
VERB_ROW = re.compile(r"^\|\s*`([a-z]+)`\s*\|", re.MULTILINE)  # "| `verify` | Decide whether ... |"
SKILLS_START, SKILLS_END = "<!-- skills:start -->", "<!-- skills:end -->"
TOC_START, TOC_END = "<!-- toc:start -->", "<!-- toc:end -->"
FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^(#{1,2})\s+(.+?)\s*#*\s*$")

errors: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        errors.append(msg)


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def approved_verbs(text: str) -> list[str]:
    """The controlled vocabulary for skill names: the first column of the verb table in AGENTS.md."""
    return VERB_ROW.findall(text)


def third_person(verb: str) -> str:
    """How a description opens with a verb: verify -> verifies, coach -> coaches, audit -> audits."""
    if verb.endswith("y") and verb[-2:-1] not in ("a", "e", "i", "o", "u"):
        return verb[:-1] + "ies"
    return verb + ("es" if verb.endswith(("s", "sh", "ch", "x", "z")) else "s")


def named_skills(text: str, verbs: list[str]) -> list[str]:
    """Skills a description names as boundaries, written "(verify-claims)" or "(verify-claims, ...)"."""
    if not verbs:
        return []
    return re.findall(rf"\(((?:{'|'.join(map(re.escape, verbs))})(?:-[a-z0-9]+)+)\b", text)


def load_json(path: str) -> dict:
    try:
        return json.loads((ROOT / path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        errors.append(f"{path}: {exc}")
        return {}


# --- manifests ---------------------------------------------------------------------------

def check_manifests() -> str:
    portable = load_json("plugin.json")
    claude = load_json(".claude-plugin/plugin.json")
    market = load_json(".claude-plugin/marketplace.json")
    release = load_json(".release-please-manifest.json")

    check(portable.get("$schema") == SCHEMA, f"plugin.json: $schema must be {SCHEMA}")
    unknown = set(portable) - PORTABLE_KEYS
    check(not unknown, f"plugin.json: unknown keys {sorted(unknown)}")
    name = portable.get("name", "")
    check(bool(PLUGIN_NAME.match(name)) and len(name) <= 64, f"plugin.json: invalid name {name!r}")

    check(claude.get("name") == name, ".claude-plugin/plugin.json: name differs from plugin.json")
    for key in ("agents", "commands", "skills"):
        check(key not in claude, f".claude-plugin/plugin.json: drop '{key}'; default discovery is portable")

    entries = [p for p in market.get("plugins", []) if p.get("name") == name]
    check(len(entries) == 1, f"marketplace.json: needs exactly one '{name}' entry")
    check(isinstance(market.get("owner"), dict) and bool(market["owner"].get("name")),
          "marketplace.json: owner.name required")
    entry = entries[0] if entries else {}
    src = entry.get("source")
    check(isinstance(src, str) and src.startswith("./") and (ROOT / str(src) / "plugin.json").is_file(),
          f"marketplace.json: source {src!r} must be './'-relative and point at this plugin")

    versions = {
        "plugin.json": portable.get("version"),
        ".claude-plugin/plugin.json": claude.get("version"),
        "marketplace.json metadata": market.get("metadata", {}).get("version"),
        "marketplace.json entry": entry.get("version"),
        ".release-please-manifest.json": release.get("."),
    }
    check(len(set(versions.values())) == 1, f"version mismatch: {versions}")
    descriptions = [portable.get("description"), claude.get("description"), entry.get("description")]
    check(len(set(descriptions)) == 1, "description differs across plugin.json, .claude-plugin/plugin.json, marketplace entry")
    for text in descriptions + [market.get("description")]:
        check(not HARDCODED_COUNT.search(text or ""), f"manifest description hardcodes a count: {text!r}")
    return name


# --- skills ------------------------------------------------------------------------------

def read_frontmatter(path: Path) -> dict | None:
    text = path.read_text(encoding="utf-8")
    parts = text.split("---\n", 2)
    if not text.startswith("---\n") or len(parts) < 3:
        errors.append(f"{rel(path)}: frontmatter must open on line 1 and close with ---")
        return None
    try:
        fm = yaml.safe_load(parts[1])
    except yaml.YAMLError as exc:
        errors.append(f"{rel(path)}: frontmatter is not valid YAML: {exc}")
        return None
    if not isinstance(fm, dict):
        errors.append(f"{rel(path)}: frontmatter must be a mapping")
        return None
    return fm


def check_skill(skill_dir: Path, plugin: str, verbs: list[str]) -> dict | None:
    path = skill_dir / "SKILL.md"
    where = rel(path)
    if not path.is_file():
        errors.append(f"{where}: missing")
        return None
    fm = read_frontmatter(path)
    if fm is None:
        return None

    name, desc = fm.get("name"), fm.get("description")
    check(name == skill_dir.name, f"{where}: name {name!r} must equal the directory name")
    if not isinstance(name, str) or not (0 < len(name) <= 64 and SKILL_NAME.match(name)):
        errors.append(f"{where}: name must be 1-64 lowercase letters, digits, and single hyphens")
        return None
    verb = name.split("-")[0]
    check(verb in verbs and "-" in name,
          f"{where}: name must be a verb from the AGENTS.md verb table, then its object (e.g. verify-claims)")
    check(not name.startswith(f"{plugin}-"), f"{where}: clients already namespace skills as {plugin}:<name>; drop the prefix")
    check("anthropic" not in name and "claude" not in name, f"{where}: name uses a reserved word")

    if not isinstance(desc, str) or not 0 < len(desc) <= 1024:
        errors.append(f"{where}: description must be a 1-1024 character string")
        return None
    summary, found, _ = desc.partition(" Use when ")
    check(bool(found), f"{where}: description must name its triggers with 'Use when ...'")
    check(" Not for " in desc, f"{where}: description must name its boundaries with 'Not for ...'")
    check(summary.endswith(".") and len(summary) <= MAX_SUMMARY_CHARS,
          f"{where}: description must open with one sentence of at most {MAX_SUMMARY_CHARS} chars")
    opener = desc.split(maxsplit=1)[0].lower()
    owner = next((v for v in verbs if third_person(v) == opener), verb)
    check(owner == verb, f"{where}: description opens with {opener!r}, another skill's verb; say what this skill does")

    unknown = set(fm) - SKILL_KEYS
    check(not unknown, f"{where}: unknown frontmatter keys {sorted(unknown)}")
    hint = fm.get("argument-hint")
    check(hint is None or isinstance(hint, str), f"{where}: argument-hint must be a quoted string")
    for flag in ("user-invocable", "disable-model-invocation", "background"):
        check(fm.get(flag) is None or isinstance(fm[flag], bool), f"{where}: {flag} must be true or false")
    forked = fm.get("context") == "fork"
    check(fm.get("context") in (None, "fork"), f"{where}: context may only be 'fork'")
    check(not forked or isinstance(hint, str), f"{where}: forked skills run without the conversation; add an argument-hint for the target")
    check(forked or "background" not in fm, f"{where}: background only applies with context: fork")

    explicit_only = fm.get("disable-model-invocation") is True
    implicit = True
    codex = skill_dir / "agents" / "openai.yaml"
    if codex.is_file():
        try:
            policy = (yaml.safe_load(codex.read_text(encoding="utf-8")) or {}).get("policy") or {}
            implicit = policy.get("allow_implicit_invocation", True)
        except (yaml.YAMLError, AttributeError) as exc:
            errors.append(f"{rel(codex)}: {exc}")
    check(explicit_only == (implicit is False),
          f"{where}: disable-model-invocation must match agents/openai.yaml policy.allow_implicit_invocation (Codex)")

    text = path.read_text(encoding="utf-8")
    lines = text.count("\n") + 1
    check(lines <= MAX_SKILL_LINES, f"{where}: {lines} lines; keep SKILL.md under {MAX_SKILL_LINES} and move detail to references/")
    linked = {(skill_dir / target).resolve() for target in LINK.findall(text)}
    for doc in sorted(skill_dir.rglob("*.md")):
        check(doc == path or doc.resolve() in linked,
              f"{rel(doc)}: not linked from SKILL.md; agents reach reference files only through SKILL.md")
    return {"name": name, "description": desc, "summary": summary, "forked": forked, "explicit": explicit_only}


def check_skills(plugin: str, verbs: list[str]) -> list[dict]:
    for d in NON_PORTABLE_DIRS:
        check(not (ROOT / d).exists(), f"{d}/: client-specific; ship the capability as a skill instead")
    check(bool(verbs), "AGENTS.md: the verb table (| `verb` | meaning |) is missing; skill names are checked against it")
    skills = [s for d in sorted(p for p in SKILLS.iterdir() if p.is_dir()) if (s := check_skill(d, plugin, verbs))]
    check(bool(skills), "skills/: no skills found")
    return skills


# --- derived content ---------------------------------------------------------------------

def replace_block(text: str, start: str, end: str, body: str) -> str | None:
    i, j = text.find(start), text.find(end)
    if i < 0 or j < i:
        return None
    return f"{text[:i]}{start}\n{body}\n{text[j:]}"


def skills_table(skills: list[dict]) -> str:
    rows = ["| Skill | What it does | Runs |", "|---|---|---|"]
    for s in skills:
        runs = "isolated" if s["forked"] else "inline"
        if s["explicit"]:
            runs += ", explicit only"
        summary = s["summary"].replace("|", "\\|")
        rows.append(f"| [{s['name']}](skills/{s['name']}/SKILL.md) | {summary} | {runs} |")
    return "\n".join(rows)


def slug(title: str) -> str:
    return re.sub(r"[^\w\- ]", "", title.strip().lower()).replace(" ", "-")


def headings(text: str) -> list[tuple[int, str]]:
    found, fenced, in_toc = [], False, False
    for line in text.splitlines():
        if line.strip() in (TOC_START, TOC_END):
            in_toc = line.strip() == TOC_START
            continue
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced and not in_toc and (m := HEADING.match(line)):
            found.append((len(m.group(1)), m.group(2)))
    return found


def toc(text: str) -> str:
    heads = headings(text)
    top_level = sum(1 for level, _ in heads if level == 1)
    seen: dict[str, int] = {"contents": 1}
    out = ["## Contents", ""]
    for level, title in heads:
        anchor = slug(title)
        n = seen.get(anchor, 0)
        seen[anchor] = n + 1
        if level == 1 and top_level == 1:
            continue
        indent = "  " if level == 2 and top_level > 1 else ""
        label = title.replace("[", "").replace("]", "")
        out.append(f"{indent}- [{label}](#{anchor if n == 0 else f'{anchor}-{n}'})")
    return "\n".join(out)


def with_toc(text: str) -> str:
    """Return text with exactly one table of contents, right after the title (or at the top)."""
    i, j = text.find(TOC_START), text.find(TOC_END)
    if 0 <= i < j:
        text = (text[:i].rstrip("\n") + "\n\n" + text[j + len(TOC_END):].lstrip("\n")).lstrip("\n")
    lines, fenced, at = text.split("\n"), False, 0
    for k, line in enumerate(lines):
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced and line.startswith("# "):
            at = k + 1
            break
    head, rest = "\n".join(lines[:at]), "\n".join(lines[at:]).lstrip("\n")
    block = f"{TOC_START}\n{toc(text)}\n{TOC_END}"
    parts = [part for part in (head, block, rest) if part]
    return "\n\n".join(parts) if rest else "\n\n".join(parts) + "\n"


def sync_derived(skills: list[dict], fix: bool) -> None:
    targets: dict[Path, str] = {}
    readme = README.read_text(encoding="utf-8")
    new_readme = replace_block(readme, SKILLS_START, SKILLS_END, skills_table(skills))
    if new_readme is None:
        errors.append(f"README.md: add {SKILLS_START} and {SKILLS_END} around the skill table")
    else:
        targets[README] = new_readme
    for doc in sorted(SKILLS.rglob("*.md")):
        if doc.name == "SKILL.md":
            continue
        text = doc.read_text(encoding="utf-8")
        if text.count("\n") + 1 > TOC_MIN_LINES or TOC_START in text:
            targets[doc] = with_toc(text)
    for path, expected in targets.items():
        current = path.read_text(encoding="utf-8")
        if current == expected:
            continue
        if fix:
            path.write_text(expected, encoding="utf-8", newline="\n")
        else:
            errors.append(f"{rel(path)}: derived content is stale; run python scripts/validate.py --fix")


# --- references --------------------------------------------------------------------------

def check_references(plugin: str, skills: list[dict], verbs: list[str]) -> None:
    names = {s["name"] for s in skills}
    for s in skills:
        for other in named_skills(s["description"], verbs):
            check(other in names, f"skills/{s['name']}/SKILL.md: description names {other!r}, which is not a skill")
    docs = [README, AGENTS, *([REFERENCES] if REFERENCES.is_file() else []), *sorted(SKILLS.rglob("*.md"))]
    stale = re.compile(rf"\b{re.escape(plugin)}-[a-z]")
    invoked = re.compile(rf"\b{re.escape(plugin)}:([a-z0-9-]+)")
    for doc in docs:
        text = doc.read_text(encoding="utf-8")
        where = rel(doc)
        for target in LINK.findall(text):
            if not re.match(r"^[a-z][a-z0-9+.-]*:", target):
                check((doc.parent / target).exists(), f"{where}: broken link {target}")
        for m in stale.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            errors.append(f"{where}:{line}: '{plugin}-...' names a skill by an old prefixed name")
        for skill in invoked.findall(text):
            check(skill in names, f"{where}: {plugin}:{skill} is not a skill")
    for doc in (README, AGENTS):
        check(not HARDCODED_COUNT.search(doc.read_text(encoding="utf-8")), f"{rel(doc)}: hardcodes a count of skills")


# --- tests -------------------------------------------------------------------------------

def run_tests() -> int:
    ran = 0
    for scripts in [ROOT / "scripts", *sorted(SKILLS.glob("*/scripts"))]:
        if not any(scripts.glob("test_*.py")):
            continue
        result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", str(scripts), "-p", "test_*.py"],
                                capture_output=True, text=True)
        tail = result.stderr.strip().splitlines()
        ran += int(m.group(1)) if (m := re.search(r"Ran (\d+) test", result.stderr)) else 0
        check(result.returncode == 0, f"{rel(scripts)}: tests failed\n" + "\n".join(tail[-15:]))
    return ran


def main(argv: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    fix = "--fix" in argv
    plugin = check_manifests()
    verbs = approved_verbs(AGENTS.read_text(encoding="utf-8")) if AGENTS.is_file() else []
    skills = check_skills(plugin, verbs)
    sync_derived(skills, fix)
    check_references(plugin, skills, verbs)
    tests = run_tests()
    if errors:
        print("\n".join(f"FAIL {e}" for e in errors))
        return 1
    forked = sum(s["forked"] for s in skills)
    print(f"OK {plugin}: {len(skills)} skills ({forked} isolated), manifests consistent, {tests} tests passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
