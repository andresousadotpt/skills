#!/usr/bin/env python3
"""Turn pending changesets into a release. Standard library plus git and gh.

Usage:
  python3 -I scripts/release.py version         Bump plugin.json, write CHANGELOG.md, delete changesets
  python3 -I scripts/release.py notes vX.Y.Z    Print that version's CHANGELOG section (release notes)

Run `version` on an up-to-date main that is pushed, so each changeset's commit
and pull request can be looked up on GitHub to thank its author.
"""

import datetime
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "andresousadotpt/skills"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
CHANGELOG = ROOT / "CHANGELOG.md"

# Load the checker by path: -I keeps the script directory off sys.path.
_spec = importlib.util.spec_from_file_location("check_skills", ROOT / "scripts" / "check_skills.py")
check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check)


def run(*cmd: str) -> str:
    return subprocess.run(cmd, cwd=ROOT, check=True, capture_output=True, text=True).stdout.strip()


def gh_json(path: str):
    try:
        return json.loads(run("gh", "api", path))
    except (subprocess.CalledProcessError, json.JSONDecodeError):
        return None


def credit(changeset: Path) -> str:
    """Links to the PR and commit that added the changeset, and thanks their author."""
    sha = run("git", "log", "--diff-filter=A", "--format=%H", "-1", "--", str(changeset.relative_to(ROOT)))
    if not sha:
        sys.exit(f"{changeset.name}: not committed yet")
    links = []
    pulls = gh_json(f"repos/{REPO}/commits/{sha}/pulls") or []
    if pulls:
        links.append(f"[#{pulls[0]['number']}]({pulls[0]['html_url']})")
    links.append(f"[`{sha[:7]}`](https://github.com/{REPO}/commit/{sha})")

    login = (pulls[0].get("user") or {}).get("login") if pulls else None
    if not login:
        login = ((gh_json(f"repos/{REPO}/commits/{sha}") or {}).get("author") or {}).get("login")
    who = f"[@{login}](https://github.com/{login})" if login else run("git", "log", "-1", "--format=%an", sha)
    return f"{' '.join(links)} Thanks {who}!"


def bumped(version: str, bump: str) -> str:
    major, minor, patch = map(int, version.split("."))
    if bump == "major":
        return f"{major + 1}.0.0"
    if bump == "minor":
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def cmd_version() -> None:
    if run("git", "status", "--porcelain"):
        sys.exit("Working tree is dirty; commit or stash first.")
    run("git", "fetch", "--quiet", "origin", "main")
    if run("git", "rev-parse", "HEAD") != run("git", "rev-parse", "origin/main"):
        sys.exit("HEAD is not origin/main; pull or push first.")
    if check.main([]) != 0:
        sys.exit("Fix the checks above first.")

    changesets = check.pending_changesets()
    if not changesets:
        sys.exit("No changesets to release.")

    by_skill: dict[str, list[str]] = {}
    bump = "patch"
    for path in changesets:
        cs = check.parse_changeset(path)
        bump = max(bump, cs["bump"], key=check.BUMPS.index)
        body = cs["body"].replace("\n", "\n  ")
        by_skill.setdefault(cs["skill"], []).append(f"- {credit(path)} - {body}")

    plugin = json.loads(PLUGIN.read_text(encoding="utf-8"))
    old, new = plugin["version"], bumped(plugin["version"], bump)
    plugin["version"] = new
    PLUGIN.write_text(json.dumps(plugin, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    today = datetime.date.today().isoformat()
    section = [f"## {new} ({today})", ""]
    for skill in sorted(by_skill, key=lambda s: (s == "plugin", s)):
        section += [f"### `{skill}`" if skill != "plugin" else "### Plugin", "", *by_skill[skill], ""]
    head, _, rest = CHANGELOG.read_text(encoding="utf-8").partition("\n## ")
    CHANGELOG.write_text(f"{head.rstrip()}\n\n" + "\n".join(section) + ("\n## " + rest if rest else ""), encoding="utf-8")

    for path in changesets:
        path.unlink()

    print(f"{old} -> {new}. Review CHANGELOG.md, then:")
    print(f'  git commit -am "chore(release): v{new}" && git push && git tag v{new} && git push origin v{new}')


def cmd_notes(tag: str) -> None:
    version = tag.removeprefix("v")
    text = CHANGELOG.read_text(encoding="utf-8")
    match = re.search(rf"^## {re.escape(version)}\b.*?\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not match:
        sys.exit(f"CHANGELOG.md has no section for {version}")
    print(match.group(1).strip())


def main() -> None:
    if sys.argv[1:] == ["version"]:
        cmd_version()
    elif len(sys.argv) == 3 and sys.argv[1] == "notes":
        cmd_notes(sys.argv[2])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
