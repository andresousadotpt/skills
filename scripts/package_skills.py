#!/usr/bin/env python3
"""Zip each skill into dist/<name>.zip (upload-ready for claude.ai). Standard library only.

Archives are reproducible: sorted entries, fixed timestamps and permissions.
Usage: python3 -I scripts/package_skills.py
"""

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
EPOCH = (1980, 1, 1, 0, 0, 0)


def main() -> None:
    DIST.mkdir(exist_ok=True)
    for skill_md in sorted((ROOT / "skills").glob("*/*/SKILL.md")):
        skill = skill_md.parent
        out = DIST / f"{skill.name}.zip"
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
            for path in sorted(p for p in skill.rglob("*") if p.is_file()):
                info = zipfile.ZipInfo(f"{skill.name}/{path.relative_to(skill).as_posix()}", EPOCH)
                info.external_attr = 0o644 << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                zf.writestr(info, path.read_bytes())
            # MIT requires the notice to travel with every copy.
            info = zipfile.ZipInfo(f"{skill.name}/LICENSE", EPOCH)
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            zf.writestr(info, (ROOT / "LICENSE").read_bytes())
        print(out.relative_to(ROOT))


if __name__ == "__main__":
    main()
