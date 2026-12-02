# Benchmarks and evaluation

This directory contains checks and an evaluation design, not a claim that the skill improves
model behavior. No live-model result is published here.

## V0 — static and reproduction (free)

```sh
python3 benchmarks/run.py
python3 benchmarks/run.py --terms-file /path/to/private-terms.txt
```

Checks:

- `SKILL.md` frontmatter: name, semantic version, description length and punctuation.
- Every `references/...` link resolves.
- Sanitization: no private paths, email addresses, key prefixes, or terms from an optional
  private list in tracked text files. The public repository does not ship the private terms
  it screens for; maintainers pass them with `--terms-file`.
- `benchmarks/cases.json` parses and has the expected case count.
- Both examples reproduce the broken and corrected outcomes exactly (`run.sh` diffs the
  output).

V0 establishes structure and reproducibility, not review quality.

## V1 — scenario replay (free, one blind reader)

`cases.json` holds twelve decisions: nine positive and three negative. Give a reader only
`SKILL.md` and, per case, the reference the skill names. Ask: following this text, what
artifact would the reader produce, and does it satisfy the criterion? Score pass/fail and
quote the sentence that decided it. Do not show the expected answers until after scoring.
A reader who already knows the case is not evidence; use a fresh context.

No V1 results are recorded yet.

## V2 — paired live runs (paid, approval required)

Design only; do not run without explicit approval and a budget.

- One fresh agent home per cell; disable background skill writers and auto-load; hash the
  skill tree before and after.
- Same model snapshot, same task text, same work directory, neutral cwd so project
  instructions do not leak.
- Arms: previous version vs candidate. Three seeds per task; report per-task counts, not a
  pooled rate.
- Tasks: the positive scenarios above plus at least two negative controls.
- Metrics: turns, tool calls by category, sleep/poll calls after a dispatch, delay between
  child completion and result delivery, full-suite runs per final tree, gate
  re-applications, blind-scored evidence quality, task success, input/output tokens, wall
  time.
- Statistics: McNemar for paired pass/fail, cluster bootstrap over tasks for the interval.
  One discordant pair is not an effect.
- Acceptance: no regression on negative controls; the effect on the target behavior is
  larger than the interval; cost is reported beside quality.

## What is not measured

- Activation/routing of the description.
- Whether the extra body text improves review decisions.
- Token cost on a real tokenizer. The only figure published is a chars/4 estimate, which is
  approximate.
- Any hardware, production service or long-running concurrency behavior.
