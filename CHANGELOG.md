# Changelog

All versions are content snapshots of the skill. The dates are publication dates for this
repository, not reconstructed historical commit dates. Evidence and validation status are
stated per release; an unmeasured change is not presented as an improvement.

## 0.1.0 — 2026-12-02

Initial preserved version, as recorded in the 2026-12-02 skill review.

- Claim inventory, premise validation, RED/reproduction discipline, fixture and process
  ownership, clean-base rebuilds, CI classification, evidence grading.
- One reference: `references/external-contract-verification.md`.
- Body: 6,193 characters, 919 words, 118 lines.
- Validation: the cases in the reference were host-verified in earlier repository reviews;
  the body itself was not evaluated in a controlled model comparison.

Known limitations at this version:

- The description does not name the "prove the test can fail" trigger.
- The procedure does not require an assertion-level RED or a seam-equivalent baseline.
- Reviewer orchestration is a single sentence.
- No stopping rule; repeated full-suite runs had no content-based criterion.

## 0.2.0 — 2026-12-02 — rejected

Revision staged from a process-lifecycle run and its independent review. Preserved in
history because the rejected approach and its review are part of the record.

- Added assertion-level RED, a seam-equivalent baseline, hot/failure branch mapping, a
  reviewer-delivery block and a stopping rule.
- Body: 8,004 characters, 1,191 words, 146 lines (+29.2% over 0.1.0); two new references.
- Independent verdict: revise, do not promote. Some evidence practices were useful, but the
  package overstated harness guarantees, mis-attributed host-forced continuations, forbade
  all re-runs without conditions, and claimed a token bound from an uncalibrated estimate.
- One evidence recommendation (delete the watched file, then expect the cached value) was
  itself wrong: the cache revalidated the name on every call, so the mutation forced a miss.
- Superseded by 0.3.0. Not installed.

Known limitations at this version:

- No measured behavioural or activation improvement.
- Universal no-rerun rule unsafe for nondeterministic, environmental, selection-changing or
  explicitly independent reruns.
- Reviewer delivery described as unconditional when host stop gates can continue a turn.

## 0.3.0 — 2026-12-02 — staged, independently reviewed

Correction of 0.2.0 after a fresh-context review. Staged for approval, not installed.

- Kept assertion-level RED with a seam-only baseline, and hot/failure branch mapping.
- Added fixture ownership in setup (private namespace, fail closed), identity/lifetime
  binding, serialized lifecycle transitions, and executable/socket/readiness isolation.
- Replaced the universal no-rerun rule with execution identity plus justified reruns.
- Moved reviewer mechanics to `references/reviewer-orchestration.md` and corrected host
  attribution: a stop gate can continue a turn; a completion summary can be trimmed.
- Body: 7,126 characters, 1,053 words, 126 lines (+15.1% over 0.1.0; -11.0% from 0.2.0).
- Validation recorded: the seam/identity/cleanup cases were reproduced on the host against
  the reviewed revisions; the host stop-gate and summary-trimming claims were source-read.
  No live model comparison was run.
- A second fresh-context review found two false statements in the reviewer reference (a
  tree-state count and an over-broad cancellation claim); both were corrected before this
  snapshot.

Known limitations at this version:

- No measured improvement in accuracy, turns, tokens or wall time.
- The description change's activation effect is unmeasured.
- Portable shell cannot close the check-to-signal race; the residual is stated rather than
  hidden.
- No hardware, real PID recycling or installed-service run.


