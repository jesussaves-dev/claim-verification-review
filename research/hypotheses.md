# Hypotheses and planned tests

None of these is confirmed. They are the questions the next evaluation should settle.

## H1 — The v0.4.0 description improves activation for documentation claims

The description changed from "Verify a claimed fix; prove its test can fail." to "Verify
claims against artifacts; prove tests can fail." The intent is to trigger on docs/config
reviews as well as repairs. Routing is host-specific and can be affected by index position,
competing mandates and prompt length.

Test: paired V2 runs, docs-only and fix tasks, baseline vs candidate description, measure
whether the skill loads before the work. A load-rate change is the outcome; a single run is
not evidence.

Status: untested.

## H2 — The cross-representation step improves detection

The step tells a reviewer to enumerate carriers and name authority. It may reduce the class
of defect where each carrier looks right alone.

Test: V1 scenario replay with `cross-representation` and a control case where the carriers
agree. Then V2 on a task with a planted doc/code/config contradiction. Score whether the
reviewer names the authority and avoids majority vote.

Status: untested. The example demonstrates the method, not that the skill changes behavior.

## H3 — The body increase is worth its context cost

The body grew from 7,126 to 7,582 characters (+6.4%, about +114 tokens at chars/4). The
added step and reference must buy a decision change.

Test: V2 cost and quality, with a lean arm that has the reference but not the new body step.
If the lean arm scores the same, drop the body text and keep the reference.

Status: untested.

## H4 — A cross-representation gate reduces recurrence

A deterministic gate should catch the icon class before review. It may also create
maintenance burden or be disabled when intentional differences appear.

Test: apply the gate to a repository with known drift; measure detection and false positives
over several changes. Count gate disables and exemptions.

Status: untested.

## H5 — Portability beyond Hermes

The body is plain Markdown and the examples use Python stdlib and POSIX shell. Discovery,
frontmatter handling and reference loading differ by agent.

Test: install in Claude Code, Codex and one other skill-capable agent; record discovery,
reference loading, and whether the reviewer follows the procedure. Until then, compatibility
is untested.

Status: untested.

## H6 — The reviewer-orchestration rules hold across hosts

The rules are conditioned on background delivery. A finite host joins inline; a background
host admits results between turns. Stop gates and summary trimming vary.

Test: one finite and one background host, with a long-running child. Measure whether the
parent ends the turn and whether the result arrives without polling.

Status: partially source-verified on one host; cross-host behavior untested.

## H7 — Semantic extraction is better than regex for real configs

The examples use small regex extractors. Real formats (HCL, YAML anchors, generated
headers) may need a parser.

Test: apply the gate to five real configuration formats; compare false positives and
maintenance effort for regex versus a parser.

Status: untested.
