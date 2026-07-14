#!/usr/bin/env python3
"""Validate the minimal portable Skill contract without external dependencies."""
from pathlib import Path
import re
import sys

ALLOWED = {"name", "description"}


def parse_frontmatter(text: str):
    match = re.match(r"^---\n(.*?)\n---(?:\n|$)", text, re.DOTALL)
    if not match:
        raise ValueError("missing or invalid YAML frontmatter")
    data = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value.startswith(('"', "'")) and value.endswith(('"', "'")):
            value = value[1:-1]
        data[key] = value
    return data


def validate(path: Path):
    errors = []
    if not path.is_dir():
        return ["skill path is not a directory"]
    skill_md = path / "SKILL.md"
    if not skill_md.is_file():
        return ["SKILL.md is missing"]
    try:
        data = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    except Exception as exc:
        return [str(exc)]
    extra = set(data) - ALLOWED
    if extra:
        errors.append("unexpected frontmatter keys: " + ", ".join(sorted(extra)))
    if data.get("name") != path.name:
        errors.append("frontmatter name must match directory name")
    name = data.get("name", "")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        errors.append("name must be lower-case hyphen-case")
    desc = data.get("description", "")
    if not desc:
        errors.append("description is required")
    elif desc != desc.lower():
        errors.append("description must be lowercase")
    if len(desc) > 1024:
        errors.append("description exceeds 1024 characters")
    if not (path / "agents" / "openai.yaml").is_file():
        errors.append("agents/openai.yaml is missing")
    return errors


def main():
    if len(sys.argv) != 2:
        print("usage: validate_skill.py <skill-directory>")
        return 2
    errors = validate(Path(sys.argv[1]))
    for error in errors:
        print(f"ERROR: {error}")
    print(f"SUMMARY: {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
