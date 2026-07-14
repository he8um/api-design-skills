#!/usr/bin/env python3
"""Validate and package one Skill as skill.zip."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import importlib.util
import sys

MAX_BYTES = 25 * 1024 * 1024


def load_validator():
    path = Path(__file__).with_name("validate_skill.py")
    spec = importlib.util.spec_from_file_location("portable_skill_validator", path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


def main():
    if len(sys.argv) not in {2, 3}:
        print("usage: package_skill.py <skill-directory> [output-directory]")
        return 2
    skill = Path(sys.argv[1]).resolve()
    output = Path(sys.argv[2]).resolve() if len(sys.argv) == 3 else Path.cwd()
    validator = load_validator()
    errors = validator.validate(skill)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    output.mkdir(parents=True, exist_ok=True)
    target = output / "skill.zip"
    with ZipFile(target, "w", ZIP_DEFLATED) as archive:
        for path in sorted(skill.rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                archive.write(path, path.relative_to(skill.parent))
    size = target.stat().st_size
    if size > MAX_BYTES:
        target.unlink(missing_ok=True)
        print(f"ERROR: archive exceeds {MAX_BYTES} bytes")
        return 1
    with ZipFile(target) as archive:
        entry = f"{skill.name}/SKILL.md"
        if archive.namelist().count(entry) != 1:
            target.unlink(missing_ok=True)
            print("ERROR: archive must contain exactly one Skill entrypoint")
            return 1
    print(target)
    print(f"SIZE: {size} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
