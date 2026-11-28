#!/usr/bin/env python3
"""Report OmicsClaw skill files that cite scripts or references missing locally.

This collection vendors SKILL.md only. Upstream OmicsClaw holds the workflow
scripts, knowledge_base, and reference docs those skills name.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PATH_RE = re.compile(
    r"(?:scripts|references|knowledge_base)/[A-Za-z0-9_./-]+"
)


def cited_paths(text: str) -> list[str]:
    found: list[str] = []
    seen: set[str] = set()
    for match in PATH_RE.findall(text):
        cleaned = match.rstrip(".,);]/")
        if cleaned == "scripts/file.R":
            # Placeholder in troubleshooting text, not a real workflow script.
            continue
        if cleaned not in seen:
            seen.add(cleaned)
            found.append(cleaned)
    return found


def main() -> int:
    skills = sorted(path for path in ROOT.iterdir() if (path / "SKILL.md").is_file())
    affected = 0
    missing_total = 0
    for skill_dir in skills:
        text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        missing = [
            rel
            for rel in cited_paths(text)
            if not (skill_dir / rel).exists() and not (ROOT / rel).exists()
        ]
        if not missing:
            continue
        affected += 1
        missing_total += len(missing)
        print(f"{skill_dir.name}: {len(missing)} missing")
        for rel in missing:
            print(f"  - {rel}")
    print(
        f"\n{affected} of {len(skills)} OmicsClaw skills cite local paths "
        f"that are not in this collection ({missing_total} paths)."
    )
    print(
        "Install those workflows from https://github.com/TianGzlab/OmicsClaw "
        "at 90a3bec3e6549bc33dddbf67e4b23869736c49d1."
    )
    return 1 if affected else 0


if __name__ == "__main__":
    sys.exit(main())
