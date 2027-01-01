#!/usr/bin/env python3
"""Validate the YAML frontmatter of every SKILL.md under a root directory.

A skill host parses the frontmatter of SKILL.md to decide whether to load
the skill at all. A frontmatter block that does not parse -- classically an
unquoted ': ' inside a plain-scalar description -- makes the host skip the
skill silently. This script turns that silent skip into a loud CI failure.

Checks per SKILL.md:
  - frontmatter block (--- ... ---) is present
  - the block parses as YAML and is a mapping
  - 'name' and 'description' are present and non-empty
  - 'name' equals the name of the directory containing the SKILL.md

Usage:
  python tools/validate_frontmatter.py [ROOT]   (ROOT defaults to cwd)
  python tools/validate_frontmatter.py --self-test

Exit 0 when everything passes, 1 otherwise. Requires Python 3.11+ and
PyYAML; nothing else.
"""

import sys
import tempfile
from pathlib import Path

import yaml


def extract_frontmatter(text):
    """Return the raw YAML block between the opening and closing --- lines,
    or None when there is no complete frontmatter block."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i])
    return None


def check_file(path):
    """Return a list of problems found in one SKILL.md (empty = valid)."""
    block = extract_frontmatter(path.read_text(encoding="utf-8-sig"))
    if block is None:
        return ["missing YAML frontmatter"]
    try:
        data = yaml.safe_load(block)
    except yaml.YAMLError as exc:
        detail = " ".join(str(exc).split())
        return [f"frontmatter YAML does not parse: {detail}"]
    if not isinstance(data, dict):
        return ["frontmatter is not a YAML mapping"]
    problems = []
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        problems.append("missing or empty 'name'")
        name = None
    description = data.get("description")
    if not isinstance(description, str) or not description.strip():
        problems.append("missing or empty 'description'")
    if name is not None and name.strip() != path.parent.name:
        problems.append(
            f"name '{name.strip()}' does not match directory '{path.parent.name}'"
        )
    return problems


def validate(root):
    """Validate every SKILL.md under root.

    Returns (files, problems) where problems is a list of (path, problem).
    """
    files = sorted(root.rglob("SKILL.md"))
    problems = []
    for path in files:
        for problem in check_file(path):
            problems.append((path, problem))
    return files, problems


def run(root):
    files, problems = validate(root)
    if not files:
        print(f"{root}: no SKILL.md files found")
        return 1
    for path, problem in problems:
        print(f"{path}: {problem}")
    if problems:
        print(f"FAILED: {len(problems)} problem(s) in {len(files)} SKILL.md file(s)")
        return 1
    print(f"OK: {len(files)} SKILL.md file(s) validated, all frontmatter valid")
    return 0


VALID_FIXTURE = """\
---
name: {name}
description: A perfectly ordinary skill description.
---

# Fixture
"""

# The historical failure: an unquoted ': ' inside a plain-scalar description
# makes the YAML parser reject the whole frontmatter block.
BROKEN_FIXTURE = """\
---
name: {name}
description: Use this skill when: the user asks for a demo.
---

# Fixture
"""


def self_test():
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        valid_dir = root / "valid-skill"
        valid_dir.mkdir()
        (valid_dir / "SKILL.md").write_text(
            VALID_FIXTURE.format(name="valid-skill"), encoding="utf-8"
        )
        broken_dir = root / "broken-skill"
        broken_dir.mkdir()
        (broken_dir / "SKILL.md").write_text(
            BROKEN_FIXTURE.format(name="broken-skill"), encoding="utf-8"
        )

        if check_file(valid_dir / "SKILL.md"):
            failures.append("valid fixture was rejected")
        if not check_file(broken_dir / "SKILL.md"):
            failures.append("broken fixture (unquoted ': ') was NOT rejected")

        _, mixed_problems = validate(root)
        if not mixed_problems:
            failures.append("validate() passed a tree containing the broken fixture")
        # validate() searches under a root; the valid skill dir as root
        # contains exactly the one valid SKILL.md.
        clean_files, clean_problems = validate(valid_dir)
        if clean_problems or not clean_files:
            failures.append("validate() failed a tree containing only the valid fixture")

    if failures:
        for failure in failures:
            print(f"self-test FAILED: {failure}")
        return 1
    print("self-test OK: valid fixture passes, broken fixture is rejected")
    return 0


def main(argv):
    if "--self-test" in argv:
        return self_test()
    args = [a for a in argv if not a.startswith("--")]
    root = Path(args[0]) if args else Path.cwd()
    if not root.is_dir():
        print(f"{root}: not a directory")
        return 1
    return run(root)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
