#!/usr/bin/env python3
"""Lint this skill: frontmatter, version consistency, relative links, template/script presence.
Usage: validate_skill.py [--root DIR]  (default: parent of scripts/)
"""
import argparse
import re
import sys
from pathlib import Path

LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    root = Path(ap.parse_args().root).resolve()
    errors = []
    skill = root / "SKILL.md"
    text = skill.read_text(encoding="utf-8") if skill.exists() else ""
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append("SKILL.md frontmatter missing")
    else:
        fm = dict(re.findall(r"^([a-z_-]+):\s*(.*)$", m.group(1), re.M))
        if fm.get("name") != root.name:
            errors.append(f"frontmatter name '{fm.get('name')}' != directory '{root.name}'")
        if not fm.get("description"):
            errors.append("frontmatter description missing")
        elif len(fm["description"]) > 1024:
            errors.append(f"description too long ({len(fm['description'])} > 1024)")
        extra = set(fm) - {"name", "description"}
        if extra:
            errors.append(f"non-standard frontmatter fields: {sorted(extra)}")
    ver = (root / "VERSION").read_text(encoding="utf-8").strip() if (root / "VERSION").exists() else ""
    if not re.match(r"^\d+\.\d+\.\d+$", ver):
        errors.append("VERSION missing or not SemVer")
    ch = (root / "CHANGELOG.md").read_text(encoding="utf-8") if (root / "CHANGELOG.md").exists() else ""
    first = re.search(r"^##\s*\[([^\]]+)\]", ch, re.M)
    if not first or first.group(1) != ver:
        errors.append(f"CHANGELOG top entry {first.group(1) if first else None} != VERSION {ver}")
    rd = (root / "README.md").read_text(encoding="utf-8") if (root / "README.md").exists() else ""
    if ver and f"`{ver}`" not in rd:
        errors.append("README does not mention the current version in backticks")
    for md in sorted(root.rglob("*.md")):
        for target in LINK.findall(md.read_text(encoding="utf-8")):
            if re.match(r"^[a-z]+:", target):
                continue
            if not (md.parent / target).resolve().exists():
                errors.append(f"{md.relative_to(root)}: broken link {target}")
    for need in ["references/delivery-workflow.md", "references/non-stop-development.md",
                 "templates/AGENTS.md", "scripts/check_traceability.py",
                 "scripts/check_state.py", "LICENSE"]:
        if not (root / need).exists():
            errors.append(f"missing {need}")
    ns_path = root / "references" / "non-stop-development.md"
    if ns_path.exists():
        ns = ns_path.read_text(encoding="utf-8").lower()
        for needle in ("off by default", "explicit", "execution.non_stop",
                       "automation/background wake-up", "do not use `/loop`", "next_action"):
            if needle not in ns:
                errors.append(f"non-stop-development.md missing guard: {needle}")
    state_tpl = root / "templates" / "state.json"
    if state_tpl.exists() and '"non_stop"' not in state_tpl.read_text(encoding="utf-8"):
        errors.append("templates/state.json missing execution.non_stop option")
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(f"skill OK (v{ver})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
