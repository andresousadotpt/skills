#!/usr/bin/env python3
"""Validate the skills repo layout and manifests. Standard library only.

Usage: python3 -I scripts/check_skills.py [--tag vX.Y.Z]

--tag also checks the tag matches plugin.json and every changeset was released.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
CHANGESETS = ROOT / ".changeset"
BUMPS = ("patch", "minor", "major")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")

errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def load_json(rel: str) -> dict:
    try:
        return json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        fail(f"{rel}: {e}")
        return {}


def frontmatter(text: str) -> dict[str, str]:
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}
    fields: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fields
        key, sep, value = line.partition(":")
        if sep and not line.startswith((" ", "\t")):
            fields[key.strip()] = value.strip()
    return {}


def pending_changesets() -> list[Path]:
    return sorted(p for p in CHANGESETS.glob("*.md") if p.name != "README.md")


def parse_changeset(path: Path) -> dict[str, str]:
    """Return {'skill', 'bump', 'body'}; missing keys mean an invalid changeset."""
    text = path.read_text(encoding="utf-8")
    fm = frontmatter(text)
    parts = text.split("---", 2)
    body = parts[2].strip() if fm and len(parts) == 3 else ""
    return {"skill": fm.get("skill", ""), "bump": fm.get("bump", ""), "body": body}


def check_changesets(skill_names: set[str]) -> None:
    for path in pending_changesets():
        rel = path.relative_to(ROOT)
        cs = parse_changeset(path)
        if cs["skill"] not in skill_names | {"plugin"}:
            fail(f"{rel}: skill '{cs['skill']}' is not a skill in this repo (or 'plugin')")
        if cs["bump"] not in BUMPS:
            fail(f"{rel}: bump must be one of {', '.join(BUMPS)}")
        if not cs["body"]:
            fail(f"{rel}: describe what changed below the frontmatter")


def check_symlinks() -> None:
    # A symlink in an installed skill can point anywhere on the user's machine.
    for path in ROOT.rglob("*"):
        if ".git" in path.relative_to(ROOT).parts:
            continue
        if path.is_symlink():
            fail(f"{path.relative_to(ROOT)}: symlinks are not allowed")


def check_skills() -> set[str]:
    found: set[str] = set()
    names: dict[str, Path] = {}
    for skill_md in sorted(SKILLS.rglob("SKILL.md")):
        rel = skill_md.relative_to(ROOT)
        if len(rel.parts) != 4:
            fail(f"{rel}: expected skills/<domain>/<name>/SKILL.md")
            continue
        _, domain, folder, _ = rel.parts
        if not NAME_RE.fullmatch(domain):
            fail(f"{rel}: domain folder '{domain}' must be kebab-case")
        found.add(f"./skills/{domain}/{folder}")

        fm = frontmatter(skill_md.read_text(encoding="utf-8"))
        if not fm:
            fail(f"{rel}: missing or unterminated YAML frontmatter")
            continue
        name, desc = fm.get("name", ""), fm.get("description", "")
        if name != folder:
            fail(f"{rel}: name '{name}' must match folder '{folder}'")
        if not NAME_RE.fullmatch(name) or len(name) > 64:
            fail(f"{rel}: name must be kebab-case, max 64 chars")
        if not desc or len(desc) > 1024:
            fail(f"{rel}: description must be 1-1024 chars")
        if "<" in desc or ">" in desc:
            fail(f"{rel}: description must not contain angle brackets")
        if name in names:
            fail(f"{rel}: name '{name}' also used by {names[name]}")
        names[name] = rel

        for md in skill_md.parent.rglob("*.md"):
            for target in LINK_RE.findall(md.read_text(encoding="utf-8")):
                # Skip URLs, anchors, and template placeholders like (URL).
                if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                    continue
                if "." not in target and "/" not in target:
                    continue
                dest = (md.parent / target.split("#")[0]).resolve()
                if not dest.is_relative_to(skill_md.parent.resolve()):
                    fail(f"{md.relative_to(ROOT)}: link '{target}' leaves the skill folder")
                elif not dest.exists():
                    fail(f"{md.relative_to(ROOT)}: broken link '{target}'")
    return found


def check_manifests(found: set[str], tag: str | None) -> None:
    plugin = load_json(".claude-plugin/plugin.json")
    market = load_json(".claude-plugin/marketplace.json")
    if not plugin or not market:
        return

    version = plugin.get("version", "")
    if not SEMVER_RE.fullmatch(version):
        fail(f"plugin.json: version '{version}' must be X.Y.Z")
    if tag is not None and tag != f"v{version}":
        fail(f"tag '{tag}' does not match plugin.json version 'v{version}'")

    listed = plugin.get("skills", [])
    if len(listed) != len(set(listed)):
        fail("plugin.json: duplicate entries in skills")
    for path in sorted(set(listed) - found):
        fail(f"plugin.json: '{path}' has no SKILL.md")
    for path in sorted(found - set(listed)):
        fail(f"plugin.json: '{path}' is missing from skills")

    entries = {p.get("name"): p for p in market.get("plugins", [])}
    entry = entries.get(plugin.get("name"))
    if entry is None:
        fail(f"marketplace.json: no entry for plugin '{plugin.get('name')}'")
    elif entry.get("source") not in (".", "./"):
        fail("marketplace.json: plugin source must be './' (this repo)")

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    if not re.search(rf"^## {re.escape(version)}( |$)", changelog, re.M):
        fail(f"CHANGELOG.md: no '## {version}' section for the current version")
    if tag is not None and pending_changesets():
        fail("unreleased changesets remain; run scripts/release.py before tagging")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for path in sorted(found):
        if f"({path[2:]}/SKILL.md)" not in readme:
            fail(f"README.md: no row linking {path[2:]}/SKILL.md")


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    tag = None
    if len(argv) == 2 and argv[0] == "--tag":
        tag = argv[1]
    elif argv:
        print(__doc__, file=sys.stderr)
        return 2

    check_symlinks()
    found = check_skills()
    check_changesets({p.rsplit("/", 1)[1] for p in found})
    check_manifests(found, tag)
    for e in errors:
        print(f"::error::{e}")
    if errors:
        return 1
    print("skills OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
