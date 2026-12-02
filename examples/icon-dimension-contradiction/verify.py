#!/usr/bin/env python3
"""Check one value across documentation, shipped assets and a generator constant.

Exit 0 only when the documented shipped size matches the icon corpus and any different
generator output has its own documented role. Exit 1 on an unexplained mismatch, 2 on a
malformed fixture.
"""
import argparse
import re
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_size(path):
    head = path.read_bytes()[:24]
    if head[:8] != PNG_SIGNATURE or head[12:16] != b"IHDR":
        raise ValueError(f"{path}: not a PNG with an IHDR")
    return struct.unpack(">II", head[16:24])


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", type=Path, default=here / "fixture/docs/ICONS.md")
    parser.add_argument("--icons", type=Path, default=here / "fixture/icons")
    parser.add_argument("--tool", type=Path, default=here / "fixture/tool.py")
    args = parser.parse_args()

    try:
        text = args.docs.read_text(encoding="utf-8")
        claims = [(int(w), int(h)) for w, h in re.findall(r"(\d+)\s*[x×]\s*(\d+)", text)]
        icons = sorted(args.icons.glob("*.png"))
        sizes = [png_size(p) for p in icons]
        match = re.search(r"^OUT_SIZE\s*=\s*(\d+)\s*$", args.tool.read_text(encoding="utf-8"), re.M)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 2

    def claim_for(keywords):
        for sentence in re.split(r"(?<=[.!?])\s+", text):
            low = sentence.lower()
            if any(word in low for word in keywords):
                found = re.search(r"(\d+)\s*[x×]\s*(\d+)", sentence)
                if found:
                    return int(found.group(1)), int(found.group(2))
        return None

    if not claims:
        print(f"ERROR: no WxH claim in {args.docs}")
        return 2
    if not icons:
        print(f"ERROR: no PNG files in {args.icons}")
        return 2
    if not match:
        print(f"ERROR: no OUT_SIZE in {args.tool}")
        return 2

    documented = claim_for(("ship", "override icon")) or claims[0]
    documented_generator = claim_for(("generator",))
    generator = int(match.group(1))
    distinct = sorted(set(sizes))
    findings = []

    print(f"doc claim (shipped): {documented[0]}x{documented[1]}")
    if len(distinct) == 1:
        print(f"shipped icons: {len(icons)} files, all {distinct[0][0]}x{distinct[0][1]}")
    else:
        shown = ", ".join(f"{w}x{h}" for w, h in distinct)
        print(f"shipped icons: {len(icons)} files, mixed sizes ({shown})")
        findings.append("shipped icons disagree with each other")

    print(f"generator output: {generator}x{generator}")
    shipped = distinct[0] if len(distinct) == 1 else None

    if shipped and documented == shipped:
        print("ok: documented shipped size matches the corpus")
    elif shipped:
        findings.append(
            f"documented shipped size {documented[0]}x{documented[1]} disagrees with corpus "
            f"{shipped[0]}x{shipped[1]}"
        )

    if generator == (shipped or documented)[0]:
        print("ok: generator output matches the shipped size")
    else:
        mentions_generator = "generator" in text.lower()
        names_value = documented_generator == (generator, generator)
        if mentions_generator and names_value:
            print(f"ok: generator canvas {generator}x{generator} is documented as a separate role")
        else:
            findings.append(
                f"generator output {generator}x{generator} is not documented as a separate role"
            )

    for finding in findings:
        print(f"FAIL: {finding}")
    if findings:
        print(f"{len(findings)} finding(s)")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
