#!/usr/bin/env python3
"""Structural check: validates the project tree shape.

Run: python tests/structural.py [project_root]
Exit 0 if all checks pass, 1 otherwise.
"""
import sys
from pathlib import Path

def check_structure(root: Path) -> list[str]:
    errors = []

    required_files = [
        "README.md",
        "interface.md",
        "core/SKILL.md",
        "core/GRAMMAR.md",
        "core/ARCHITECTURE.md",
        "core/DEFINITIONS.md",
        "trace/CONTINUATION.md",
        "mcp/config.yaml",
        "mcp/delegation.yaml",
        "skills/README.md",
        "meta/SOURCE",
        "meta/PROVENANCE.md",
        "meta/FEEDBACK.md",
    ]
    for f in required_files:
        if not (root / f).exists():
            errors.append(f"MISSING: {f}")

    profiles = ["analyst", "renderer", "performer", "navigator", "critic"]
    for p in profiles:
        skill = root / p / "SKILL.md"
        if not skill.exists():
            errors.append(f"MISSING: {p}/SKILL.md")
        else:
            content = skill.read_text()
            if not content.startswith("---"):
                errors.append(f"BAD FRONTMATTER: {p}/SKILL.md (must start with ---)")
            if "name:" not in content:
                errors.append(f"BAD FRONTMATTER: {p}/SKILL.md (missing name)")
            if "description:" not in content:
                errors.append(f"BAD FRONTMATTER: {p}/SKILL.md (missing description)")

    core_refs = [
        "core/references/macro-micro.md",
        "core/references/crystallisation.md",
        "core/references/kaid.md",
    ]
    for f in core_refs:
        if not (root / f).exists():
            errors.append(f"MISSING: {f}")

    recipes = ["recipes/manual-poc.md", "recipes/live-set.md"]
    for f in recipes:
        if not (root / f).exists():
            errors.append(f"MISSING: {f}")

    state_dirs = [
        "state/population",
        "state/cold_storage",
        "state/rejected_permanent",
    ]
    for d in state_dirs:
        if not (root / d).is_dir():
            errors.append(f"MISSING DIR: {d}/")

    if not (root / "state" / "cold_storage" / "README.md").exists():
        errors.append("MISSING: state/cold_storage/README.md")

    log_dir = root / "trace" / "log"
    if not log_dir.exists():
        errors.append("MISSING: trace/log/ directory")
    elif not any(log_dir.glob("*.md")):
        errors.append("EMPTY: trace/log/ (no entries)")

    return errors

def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    errors = check_structure(root)
    if errors:
        print(f"FAIL: {len(errors)} structural errors:")
        for e in errors:
            print(f"  {e}")
        sys.exit(1)
    else:
        print("PASS: structural check")
        sys.exit(0)

if __name__ == "__main__":
    main()
