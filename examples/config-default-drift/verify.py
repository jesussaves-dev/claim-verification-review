#!/usr/bin/env python3
"""Check a default across code, sample config, docs and a test fixture.

Exit 0 only when the documented default matches the code default and any different sample
or test value has its role documented. Exit 1 on an unexplained difference, 2 on a
malformed fixture.
"""
import argparse
import re
import sys
from pathlib import Path


def one(pattern, text, label):
    found = re.findall(pattern, text, re.M)
    if len(found) != 1:
        raise ValueError(f"{label}: expected one match, found {len(found)}")
    return int(found[0])


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--doc", type=Path, default=here / "fixture/README.md")
    parser.add_argument("--code", type=Path, default=here / "fixture/app/settings.py")
    parser.add_argument("--sample", type=Path, default=here / "fixture/config/example.conf")
    parser.add_argument("--test", type=Path, default=here / "fixture/tests/test_settings.py")
    args = parser.parse_args()

    try:
        text = args.doc.read_text(encoding="utf-8")
        code = one(r"^DEFAULT_RETRIES\s*=\s*(\d+)\s*$", args.code.read_text(encoding="utf-8"), "code")
        sample = one(r"^retries\s*=\s*(\d+)\s*$", args.sample.read_text(encoding="utf-8"), "sample")
        test = one(r'"retries"\s*:\s*(\d+)', args.test.read_text(encoding="utf-8"), "test")
        doc = one(r"(\d+)\s+times", text, "doc")
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 2

    print(f"doc: retries {doc} times")
    print(f"code default: {code}")
    print(f"sample config: {sample}")
    print(f"test fixture: {test}")

    findings = []
    if doc == code:
        print("ok: documented default matches the code default")
    else:
        findings.append(f"documented default {doc} disagrees with code default {code}")

    if sample == code:
        print("ok: sample config matches the code default")
    elif "sample" in text.lower() and str(sample) in text:
        print(f"ok: sample config {sample} is documented as an override")
    else:
        findings.append(f"sample config {sample} differs from code default {code} without a stated role")

    if test == code:
        print("ok: test fixture matches the code default")
    elif "test" in text.lower() and str(test) in text:
        print(f"ok: test fixture {test} is documented as an explicit override")
    else:
        findings.append(f"test fixture {test} pins a value without exercising the default {code}")

    for finding in findings:
        print(f"FAIL: {finding}")
    if findings:
        print(f"{len(findings)} finding(s)")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
