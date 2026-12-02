#!/usr/bin/env python3
"""Static checks and example reproduction for this repository.

Not a model evaluation. It checks structure, sanitization, link integrity and that the
examples reproduce their expected outcomes.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCAN = {".md", ".py", ".sh", ".json", ".txt", ".yml", ".yaml"}
# Generic sanitization patterns only. Project-specific terms are supplied with
# --terms-file so this public repository does not ship the identifiers it screens for.
BANNED = [
    "/home/",
    "/Users/",
    "@gmail.com",
    "ghp_",
    "gho_",
    "AKIA",
    "BEGIN PRIVATE KEY",
]


def frontmatter(text):
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end < 0:
        return {}
    data = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip().strip('"')
    return data


def history_errors(terms):
    """Scan every reachable blob, including tags and old revisions, for banned terms."""
    errors = []
    listed = subprocess.run(
        ["git", "-C", str(ROOT), "rev-list", "--objects", "--all"],
        capture_output=True, text=True, check=False,
    )
    if listed.returncode != 0:
        return ["history scan: not a git repository"]
    seen = set()
    for line in listed.stdout.splitlines():
        sha, _, path = line.partition(" ")
        if sha in seen or not path:
            continue
        seen.add(sha)
        if path == "benchmarks/run.py":
            continue  # the scanner holds the term list
        blob = subprocess.run(
            ["git", "-C", str(ROOT), "cat-file", "blob", sha],
            capture_output=True, check=False,
        ).stdout
        if b"\x00" in blob[:1024]:
            continue
        low = blob.lower()
        for needle in terms:
            if needle.lower().encode() in low:
                errors.append(f"history {path} ({sha[:8]}): banned {needle!r}")
    print(f"history: {len(seen)} reachable blobs")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--terms-file",
        type=Path,
        help="optional newline-separated private terms to screen; not committed",
    )
    args = parser.parse_args()
    terms = list(BANNED)
    if args.terms_file:
        terms += [
            line.strip()
            for line in args.terms_file.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")
        ]
    print(f"terms: {len(terms)} configured")

    errors = []
    errors.extend(history_errors(terms))
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    meta = frontmatter(skill)

    if meta.get("name") != "claim-verification-review":
        errors.append("frontmatter name")
    if not re.fullmatch(r"\d+\.\d+\.\d+", meta.get("version", "")):
        errors.append("frontmatter version")
    description = meta.get("description", "")
    if not description or len(description) > 60 or not description.endswith("."):
        errors.append(f"frontmatter description ({len(description)} chars)")

    for link in sorted(set(re.findall(r"references/[A-Za-z0-9_.-]+\.md", skill))):
        if not (ROOT / link).is_file():
            errors.append(f"missing {link}")

    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix not in SCAN or ".git" in path.parts:
            continue
        if path == Path(__file__).resolve():
            continue  # the scanner holds the term list; scanning itself is meaningless
        text = path.read_text(encoding="utf-8", errors="replace")
        low = text.lower()
        for needle in terms:
            if needle.lower() in low:
                errors.append(f"{path.relative_to(ROOT)}: banned {needle!r}")

    try:
        cases = json.loads((ROOT / "benchmarks/cases.json").read_text(encoding="utf-8"))
        if len(cases.get("cases", [])) < 10:
            errors.append("cases.json has too few cases")
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"cases.json: {exc}")
        cases = {"cases": []}

    for example in ("icon-dimension-contradiction", "config-default-drift"):
        run = ROOT / "examples" / example / "run.sh"
        result = subprocess.run(["sh", str(run)], capture_output=True, text=True)
        if result.returncode != 0 or "both outcomes reproduced" not in result.stdout:
            errors.append(f"example {example} failed")
            if result.stderr.strip():
                errors.append(result.stderr.strip().splitlines()[-1])

    chars = len(skill)
    words = len(skill.split())
    lines = len(skill.splitlines())
    print(f"skill: {chars} chars, {words} words, {lines} lines (~{chars // 4} tokens at chars/4)")
    print(f"references: {len(list((ROOT / 'references').glob('*.md')))} files")
    print(f"examples: 2; scenarios: {len(cases.get('cases', []))}")

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print("PASS: static checks and examples")
    return 0


if __name__ == "__main__":
    sys.exit(main())
