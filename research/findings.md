# Findings

These are the observed failures that justify the skill's current rules. Project names,
private paths and raw transcripts are removed. Message counts and timings come from the
2026-12-02 development record; the raw record is not redistributed.

Evidence classes follow `SKILL.md`: `confirmed-host` means a probe or executable ran;
`source-verified` means pinned source was read; `hypothesis` means untested.

## F1 — The skill loaded after the work

A repair run committed both fixes before the matching skill was loaded; the meta-instruction
to use skills arrived later. Timestamps establish the order. The cause (routing, prompt
placement, competing mandates) is inferred, not established by a controlled experiment.

- Evidence: timestamps in the saved run; skill index position in the host source.
- Class: order `confirmed-host`; cause `hypothesis`.
- Rule: the description names the trigger; body text cannot force activation. Activation
  remains a routing problem.

## F2 — Polling and no-op calls delayed a result by ~48 minutes

After dispatch, the parent used five explicit sleeps totalling 711 seconds and eight
standalone no-op terminal calls, re-reading truncated live logs. The reviewer result was
admitted only after the turn ended. Counts are observed; a doubling of no-ops in the
transcript was an earlier inference and was corrected.

- Class: `confirmed-host` for counts; host delivery mechanics `source-verified`.
- Rule: dispatch, do independent work, end the turn; no sleep, tail or placeholder call.

## F3 — A completion summary is not the whole report

Live logs truncated tool results and summaries; the parent reconstructed verdicts from
fragments. The final summary can be trimmed too, with a spill path.

- Class: `confirmed-host` for the truncation; `source-verified` for the delivery code.
- Rule: require a findings file; verify any claimed side effect yourself.

## F4 — A RED that failed for the wrong reason

A baseline used the untouched pre-fix script, which ignored the new environment root. One
check passed because the code under test never ran; another failed for a missing directory.
The honest baseline is pre-fix logic plus only the seam the test needs.

- Class: `confirmed-host` (reproduced against the reviewed revision).
- Rule: fail at the assertion the defect names; label reproduction vs characterization.

## F5 — A cache branch had no coverage

The suite covered cold, miss and rescan but never a cache hit. Disabling the cache left the
suite green. A mutation must preserve the prerequisites of the branch it measures; deleting
the watched value forced a miss.

- Class: `confirmed-host`.
- Rule: map hot and failure branches; prove a hit by instrumenting the harness.

## F6 — Fixture setup, not just cleanup, owned the data

A self-test wrote into a shared directory. An existing file was truncated, a planted symlink
was followed, and a file in its own PID namespace was rewritten while every assertion
printed success. `mkdir` failure controlled only removal; both branches still opened for
write.

- Class: `confirmed-host`.
- Rule: private namespace, fail closed on setup, preservation assertions.

## F7 — Resemblance was treated as process identity

Cleanup matched any argument vector containing the script name, so an unrelated process
was terminated. A check at lookup is not a lifetime binding for a later signal.

- Class: `confirmed-host`.
- Rule: exact argument semantics, `(pid, start time, argv)` revalidated before each signal;
  state the residual a portable shell cannot close.

## F8 — A lifecycle transition was not a transaction

Cleanup read an identity, then removed a file after a concurrent start replaced it; an
equality check was not atomic compare-and-delete. Deterministic schedules reproduced both.

- Class: `confirmed-host` (deterministic control flow, not kernel PID recycling).
- Rule: serialize the transition and remove only the generation that was stopped.

## F9 — An aborted CI gate was read as clearance

CI stopped at an early documentation gate; "no new downstream failures" was treated as a
pass. The skipped checks never ran.

- Class: `confirmed-host`.
- Rule: name skipped checks; keep a patched-gate pass separate from the unmodified tree.

## F10 — Repeated full suites without a content reason

Ten test invocations, several under a temporarily patched gate, and repeated closing
reports. Some reruns were justified; many were not.

- Class: `confirmed-host` for counts.
- Rule: execution identity plus justified reruns, not a universal ban.

## F11 — One icon size in six representations

A documentation review found one file saying override icons were 128x128 while another said
32x32. The shipped corpus was 57 icons at 32x32 and the working set 53 at 32x32; the
generator emitted 128x128; the renderer accepted either.

The review's "change the first file to 32x32" was right about the shipped size and incomplete:
the generator really emits 128, so the corrected text must name both roles. The
contradiction survived because each sentence matched a nearby carrier and the documentation
checker validated paths only.

- Class: `confirmed-host` for dimensions and constants; survivor cause `hypothesis`.
- Rule: inventory representations, assign authority per claim, gate the mismatch.
