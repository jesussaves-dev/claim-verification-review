---
name: claim-verification-review
description: "Verify a claimed fix and prove its tests can fail."
version: 0.1.0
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
verdict per claim. Use `delegate_task` only when a second independent reading materially
reduces risk; give each reviewer a disjoint scope and a findings file to write into.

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
   correct implementation of a wrong premise is a regression. See
   `references/external-contract-verification.md`.
3. **Classify each test, then prove the reproduction ones.** A reproduction test must
   fail on the pre-fix code in a throwaway copy; a compatibility or characterization test
   may legitimately pass both versions and is valued for preventing regressions, not for
   proving the repair. Say which kind each new test is. Beware round-trip tests that
   serialise and parse with the same wrong model — those are self-validating.
4. **Hunt fixture contamination.** An earlier case's flag (allow-unsigned, skip-verify,
   offline, dry-run) silently neuters later assertions. Reset per case and assert the
   guard is actually off before the case that depends on it.
5. **Demand process ownership, not pattern matching.** `pkill -f 'sleep 31$'` kills
   unrelated processes. Require the spawned PID to be recorded, killed and waited on,
   with traps.
6. **Rebuild on a clean base.** Recreate the change set in a disposable snapshot from the
   common merge base; test each change alone and the combination. Green on the author's
   branch does not show branch independence.
7. **Reject masked CI classifications.** When an early gate aborts the suite, "no new
   failures downstream" is unsupported — the checks never ran. Compare raw logs across
   runs before accepting "pre-existing".
8. **Grade every finding.** `confirmed-host` (probe or real tool executed),
   `source-verified` (pinned source/ABI read, not executed), `device-required`,
   `not-reproduced`, `hypothesis`. Never promote by association; a passing suite does not
   clear a `device-required` item.
9. **Correct only what is authorized, minimally.** Restore true behaviour, keep existing
   assertions, add the missing negative cases, and record the correction as a patch file
   beside the report.

## Pitfalls

- **Green suite as proof of behaviour** — a suite can be green because code and test
  share the premise, or because the check never ran. Name the assertion, not the exit code.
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
- **Rerunning everything to appear thorough** — target the changed surface; one focused
  rerun after a late async result is enough.

## Verification

The reproduction test fails on the pre-fix copy and passes after the fix; every report
item names its evidence class and the probe or source that decided it;
`git diff --exit-code HEAD -- <reviewed paths>` shows no unintended edits to the tree.

## References

- `references/external-contract-verification.md` — worked cases: literal quoted values,
  ioctl type-0 bitmaps, tar implementation differences, test seams, prefix allowlists,
  and limit contracts. Load it when judging any external-behaviour claim.
