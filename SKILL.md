---
name: claim-verification-review
description: "Verify a claimed fix; prove its test fails without it."
version: 0.2.0
author: Hermes
platforms: [linux, macos]
metadata:
  hermes:
    tags: [Review, Verification, Evidence, Testing]
---

# Claim Verification Review

Turn a repair claim into evidence. Every statement in a commit message, PR body or
test log is a hypothesis until a probe or a primary source confirms it. Use it before
writing a fix that rests on external behaviour, on your own repair before reporting it
done, and when auditing someone else's finished work. It does NOT re-audit the whole
repository, does NOT change code without authorization, and assumes no hardware, network
or credential access beyond the mandate.

## When to Use

- Before implementing: the fix depends on how a parser, ioctl ABI, archiver or API behaves
- Self-review: your repair passes locally and you are about to call it done
- "Independently review <agent>'s completed work" / "verify these PRs"
- A commit asserts a mechanism ("now owned", "escaped", "bounded", "pinned")
- CI is red and the failure was classified "pre-existing" or "unrelated"
- A finding was rejected or downgraded and the rejection needs confirming

## Prerequisites

- Read-only mandate by default; record the authorized worktree and leave the original
  checkout untouched.
- A scratch directory outside the repo for probes, sensors and throwaway builds.
- The real dependency the code talks to (parser, kernel header, archiver, HTTP client).
  Never install packages or touch hardware to obtain it; if absent, label the claim
  `source-verified` instead of implying it was executed.
- Synthetic credentials only for any probe that prints or parses key material.

## How to Run

Gather with `read_file`/`search_files`, run probes through `terminal`, and produce one
verdict per claim.

## Independent Reviewers

Delegate a reviewer only for a disjoint scope, pinned to a commit, read-only, with a
findings **file**; the returned summary is a self-report. When the host runs it in the
background, dispatch, state what is open in one line, then **end the turn with no tool
call** — results then arrive between turns, so a no-op call defers them, and sleeping or
tailing transcripts is not waiting. See `references/reviewer-orchestration.md`.

## Quick Reference

```bash
git log --format='%H %s' <base>..HEAD      # enumerate claims
git diff <base>..HEAD -- <file>            # what changed
gh pr view <n> --json headRefOid,baseRefName,commits
git archive <common-base> | tar -x -C <snapshot>   # disposable base
sh -n <script>; git diff --check           # structural gates only
```

## Procedure

1. **Inventory claims first.** One line per claim plus the artifact that would prove it.
   A claim with no possible artifact is already a finding.
2. **Validate the premise before judging the patch.** Run the dependency in a
   parser-only/dry mode, or read the pinned primary source at the exact version. A
   correct implementation of a wrong premise is a regression. A round-trip through the
   code's own writer and reader is not a premise check; it tests one mistake against
   itself. See `references/external-contract-verification.md`.
3. **Build a RED that isolates the defect.** A reproduction test must fail on the pre-fix
   code in a throwaway copy, *at the assertion the defect names*. When it needs a seam the
   fix introduces (env root, port, fake /proc), the baseline is the pre-fix logic *plus
   only that seam*: an old version that ignores the seam reads the real path and can pass
   or fail for the wrong reason. Keep the seam-only copy and quote its failing line.
   Classify each test: reproduction (fails before, passes after) or
   characterization/compatibility (passes both; prevents regressions, proves nothing about
   the repair). Worked cases: `references/test-evidence-patterns.md`.
4. **Cover the branches the claim touches.** Name the branch each case exercises, with
   one for the hot path and one for the failure path: a miss-only suite passes with a dead
   cache, a hit-only suite never reaches the error branch. When a fix changes a failure
   path's return value, pin it with a case that reaches it. If a branch cannot be observed
   without production test-only code, say which branch is uncovered.
5. **Hunt fixture contamination.** An earlier case's flag (allow-unsigned, skip-verify,
   offline, dry-run) silently neuters later assertions. Reset per case and assert the
   guard is off before the case that depends on it.
6. **Demand ownership and isolation, not pattern matching.** `pkill -f 'sleep 31$'` kills
   unrelated processes; anchoring is not ownership. Record the spawned PID, kill and
   `wait` for exactly it, trap cleanup, and assert an unrelated stand-in survives. Bound
   every wait so a failing assertion reports instead of hanging; give each case its own
   temp path, port and state.
7. **Rebuild on a clean base.** Recreate the change set in a disposable snapshot from the
   common merge base; test each change alone and the combination. Green on the author's
   branch does not show branch independence.
8. **Reject masked CI classifications.** When an early gate aborts the suite, "no new
   failures downstream" is unsupported — the checks never ran. Compare raw logs across
   runs before accepting "pre-existing", and name the checks the failing gate skipped.
9. **Grade every finding.** `confirmed-host` (probe or real tool executed),
   `source-verified` (pinned source/ABI read, not executed), `device-required`,
   `not-reproduced`, `hypothesis`. Never promote by association; a passing suite does not
   clear a `device-required` item.
10. **Correct only what is authorized, minimally.** Restore true behaviour, keep existing
    assertions, add the missing negative cases, and record the correction as a patch file
    beside the report.

## Stopping Rule

Verification ends when every claim has an artifact current for the final tree; record the
tree hash with the result. Re-running an unchanged command adds no evidence — a docs-only
change needs only the gate it can affect, and a repeat request gets the recorded result
and hash.

## Pitfalls

- **Green suite as proof of behaviour** — it can be green because code and test share the
  premise, because the check never ran, or because the baseline ignored the seam. Name the
  assertion and the branch, not the exit code.
- **"Anchored" is not "owned"** — tightening a pattern-match cleanup still matches other
  people's processes.
- **Bounding one recursion path** — object-depth limits do not prove a sibling parser
  (expressions, includes) is safe; scope the claim to what was exercised.
- **Unverified rejections** — confirm a rejected finding against primary source in both
  directions, not from the author's summary.
- **Limits dismissed as cosmetic** — an off-by-one in a parser cap may violate a
  documented contract, silently truncate, or allow unbounded consumption. Verify the
  contract and the consequence before downgrading it.
- **Probes that expose key material** — use synthetic SSIDs/passphrases in diagnostics,
  never a real credential, and redact captured configuration in reports.

## Verification

The reproduction test fails on the pre-fix copy at the named assertion and passes after the
fix; branch coverage is stated; every report item names its evidence class and the source
that decided it; the tree hash is recorded; `git diff --exit-code HEAD -- <reviewed paths>`
shows no unintended edits.

## References

- `references/external-contract-verification.md` — quoted literals, ioctl bitmaps, tar
  formats, seams, allowlists, limit contracts.
- `references/test-evidence-patterns.md` — RED/seam, cache hit/miss, owned-PID,
  bounded-wait, fixture carry-over, self-confirming round-trip.
- `references/reviewer-orchestration.md` — async delivery and reviewer evidence. Related:
  `requesting-code-review` (diff hygiene, staging), `test-driven-development` (RED-GREEN).
