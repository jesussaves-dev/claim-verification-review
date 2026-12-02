# Icon dimension contradiction

A sanitized, reproducible version of an observed documentation failure. One value appears
in three roles: the documented shipped size, the shipped image corpus and the generator's
canvas. The pre-fix documentation conflates them.

## Run

```sh
sh run.sh
```

The script runs `verify.py` against the broken and corrected fixtures and diffs the output
against the expected files. It needs Python 3 and a POSIX shell; no third-party packages.

## What is here

- `fixture/docs/ICONS.md` — the pre-fix claim: "Override icons are 128x128."
- `fixture/icons/*.png` — three shipped 32x32 icons (generated for this fixture).
- `fixture/tool.py` — a generator with `OUT_SIZE = 128`.
- `fixture-fixed/docs/ICONS.md` — the corrected claim, naming both roles.
- `verify.py` — extracts the documented size, reads the PNG headers and the generator
  constant, and fails on an unexplained mismatch.
- `expected-fail.txt`, `expected-pass.txt` — exact expected output.

## The lesson

"Change the document to 32x32" is necessary but not sufficient. The generator really emits
128, a 4x multiple of the shipped size, so the corrected text must say that the set ships
at 32 and the generator canvas is 128 (reduce before shipping). A gate should require the
shipped-size claim to match the corpus and allow the generator value only when its role is
documented.

The fixture is synthetic; the counts and roles come from a real documentation review but
no project files are included.
