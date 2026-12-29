#!/usr/bin/env python3
"""Validate unslop-uiux SKILL.md frontmatter and relative markdown links."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\[[^\]]+\]\((\./[^)#]+)(?:#[^)]+)?\)")


def check_frontmatter(skill_md: Path) -> list[str]:
    errors: list[str] = []
    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return [f"{skill_md.relative_to(ROOT)}: missing YAML frontmatter start"]
    end = text.find("\n---", 4)
    if end == -1:
        return [f"{skill_md.relative_to(ROOT)}: missing YAML frontmatter end"]
    fm = text[4:end]
    for field in ("name:", "description:"):
        if field not in fm:
            errors.append(f"{skill_md.relative_to(ROOT)}: missing '{field}' in frontmatter")
    return errors


def check_links(md_path: Path) -> list[str]:
    errors: list[str] = []
    text = md_path.read_text(encoding="utf-8")
    for match in LINK_RE.finditer(text):
        rel = match.group(1)
        target = (md_path.parent / rel).resolve()
        if not target.exists():
            errors.append(f"{md_path.relative_to(ROOT)}: broken relative link '{rel}'")
    return errors


def main() -> int:
    errors: list[str] = []
    root_skill = ROOT / "SKILL.md"
    if not root_skill.exists():
        print("ERROR: root SKILL.md not found", file=sys.stderr)
        return 1

    errors.extend(check_frontmatter(root_skill))
    errors.extend(check_links(root_skill))
    errors.extend(check_links(ROOT / "README.md"))

    for skill_md in sorted((ROOT / "modules").rglob("SKILL.md")):
        errors.extend(check_frontmatter(skill_md))

    if errors:
        print("Validation FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    skill_count = 1 + len(list((ROOT / "modules").rglob("SKILL.md")))
    ref_count = len(list((ROOT / "references").glob("*.md")))
    print(f"Validation PASSED: {skill_count} SKILL.md files and {ref_count} reference docs checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
