#!/usr/bin/env python3
"""Audit product branding while preserving external integration contracts."""

import json
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
EXCEPTIONS = ROOT / "branding-exceptions.json"
TOKEN = re.compile("gpu" + "stack|" + "oper" + "ator", re.IGNORECASE)
SKIP_DIRS = {
    ".git",
    ".venv",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    ".cache",
    ".umi",
    ".umi-production",
    "dist",
    "build",
    ".mypy_cache",
}
LEGAL_FILES = {"LICENSE", "NOTICE"}


def violations(text, patterns):
    """Return lines containing a product reference outside documented exceptions."""
    for number, line in enumerate(text.splitlines(), 1):
        if "copyright" in line.lower():
            continue
        remaining = line
        for pattern in patterns:
            remaining = pattern.sub("", remaining)
        if TOKEN.search(remaining):
            yield number, line.strip()


def main():
    rules = json.loads(EXCEPTIONS.read_text())
    patterns = [re.compile(rule["pattern"]) for rule in rules]
    failures = []
    checked = 0
    for directory, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            path = Path(directory) / name
            if path == EXCEPTIONS or name in LEGAL_FILES:
                continue
            relative = path.relative_to(ROOT)
            if list(violations(str(relative), patterns)):
                failures.append(f"{relative}: product reference in filename")
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeError:
                continue
            checked += 1
            failures.extend(
                f"{relative}:{number}: {line}"
                for number, line in violations(text, patterns)
            )
    if failures:
        print("\n".join(failures), file=sys.stderr)
        print(f"Branding audit failed: {len(failures)} line(s).", file=sys.stderr)
        return 1
    print(f"L2M Manage branding audit passed ({checked} text files).")
    print(
        "Retained dependency and protocol names are listed in branding-exceptions.json."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
