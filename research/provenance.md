# Provenance and sanitization

## Source record

The skill was developed from a 2026-12-02 process-lifecycle repair run, a fresh-context
review of the staged revision, host probes, and a documentation review of an icon-size
contradiction. The source records are private working notes; they are not redistributed.
This repository contains the generalized content, sanitized fixtures and the evidence
classes needed to judge it.

Commit timestamps are publication timestamps. Content snapshots are dated 2026-12-02
because that is when the development record was produced. No historical commit date was
invented.

## Preserved versions

| Version | Tag | SKILL.md SHA256 | Status |
|---|---|---|---|
| 0.1.0 | `v0.1.0` | `55ddbb321f2ba307775e7ab8c367e57cb757ff23e3900f48317529e9da564444` | installed baseline; preserved |
| 0.2.0 | `v0.2.0` | `0621a5dd738dd53f725b004e3dd74242ef291120377ec1400d537302a0f0919a` | rejected; preserved |
| 0.3.0 | `v0.3.0` | `13cdcb7165408ce8006d4dd1effba6695db851afbee0e3196dd004d0533a5fb7` | staged, reviewed; preserved |
| 0.4.0 | `v0.4.0` | `891eaff40a3fbd091a48066f81f733c22e0b2b019e24a9d1fd1cfe406c213e6e` | release |

Reference hashes at 0.4.0:

| File | SHA256 |
|---|---|
| `references/cross-representation-consistency.md` | `37ca5d16c1b7fa16c58befba3194ae722529889a1e1b4da48f6836e19b89e0b3` |
| `references/external-contract-verification.md` | `cdaba55460302a0f101371022f73660ff025c550d4d12b51b1a11f498274c673` |
| `references/reviewer-orchestration.md` | `66c4460e7043a0ff8eab84f89b243f0ac29a63b9ac5db96e66355285683a5145` |
| `references/test-evidence-patterns.md` | `79b60eab5aeee14531524a5949efd578434866a41362352a99ecadbeefc4bba8` |

The original 0.1.0 reference hash was `586064354e9a0f8bd9226e7029d602b66cc210c904d8cc1d2657a38a3f506e7f`.
For publication, the same sanitization (a variable name, a path and a prefix example) was
applied to the reference in every historical tag, so the 0.1.0–0.3.0 tags carry sanitized
references while their `SKILL.md` hashes are unchanged. The procedure is the same.

## Sanitization applied for publication

- Project names, board identifiers, private paths, personal names, email addresses and PR
  numbers removed.
- Worked cases rewritten as generic roles (`a daemon`, `a wrapper`, `the shipped corpus`).
- Examples use synthetic 32x32 PNGs generated for this repository and a tiny constructed
  Python project; no project files are copied.
- Raw transcripts, session databases, maintenance logs and private repository links are not
  included.
- No credentials, tokens, hostnames or unpublished vulnerabilities.
- The GPLv3 text is the standard SPDX `GPL-3.0-only` license; the skill content was authored
  for this project and is redistributed under the same license.

## What is not preserved

- The raw conversation and its private paths.
- The original icon corpus (only counts and roles are reported; the example is synthetic).
- Project-specific test scripts and patches.
- The host configuration used for the reviewed runs.

These omissions are deliberate. The repository keeps the transferable evidence and the
failure shapes, not the private artifacts.
