# Validation record — 2026-12-02

This file separates what was executed, what was source-read and what was not tested. It is
a snapshot of the versions up to 0.4.0; later runs should add a new file rather than rewrite
this one.

## v0.3.0 evidence (from the development record)

Reproduced on a host against the reviewed revisions:

- seam-equivalent baseline: untouched pre-fix logic ignored the test seam; one check passed
  without exercising the code under test;
- cache-hit gap: disabling the cache left the shipped suite green; an instrumented harness
  counted scans;
- fixture ownership: a pre-existing file was truncated and a planted symlink followed while
  all assertions printed success;
- process identity: an unrelated process whose argv contained the script name was killed;
- lifecycle: deterministic schedules deleted a concurrent start's file after a failed
  lookup and after an equality check;
- bounded waits: a test blocked to the runner timeout with no failing line.

Source-read, not executed:

- background delegation delivery between host turns;
- a stop gate continuing a turn after a text-only close;
- completion summaries being trimmed with a spill path;
- cancellation not proving that a worker joined.

Not verified: real kernel PID recycling, hardware, an installed service, a full build/image,
or a live-model behavioral comparison.

## v0.4.0 — static and example checks

Run on the publication host:

```text
$ python3 benchmarks/run.py
skill: 7582 chars, 1101 words, 131 lines (~1895 tokens at chars/4)
references: 4 files
examples: 2; scenarios: 12
PASS: static checks and examples

$ sh examples/icon-dimension-contradiction/run.sh
example: both outcomes reproduced

$ sh examples/config-default-drift/run.sh
example: both outcomes reproduced
```

`SKILL.md` SHA256: `891eaff40a3fbd091a48066f81f733c22e0b2b019e24a9d1fd1cfe406c213e6e`
(the hash changes if the body is edited; re-run `sha256sum`).

What these checks establish:

- the frontmatter parses and the description is within 60 characters;
- every reference link resolves;
- the sanitization scan, with the release term list, finds no private path, credential
  prefix or configured project identifier;
- the fixture PNGs, generator constant and documentation are read correctly;
- the broken fixtures fail with the expected findings and the corrected fixtures pass.

What they do not establish:

- that a model using the skill reviews better;
- that the description activates more often;
- that the gate generalizes to real formats;
- token cost on a real tokenizer.

## Reproduction limits

- The icon counts (57 shipped, 53 working set, all 32x32; generator 128) are from the
  observed case, but the example ships three synthetic icons. It demonstrates the method;
  it is not the original corpus.
- The config example is constructed, not observed.
- The examples use regex extraction. That is appropriate for the fixture sizes and a known
  limitation for real formats (`research/hypotheses.md`, H7).
