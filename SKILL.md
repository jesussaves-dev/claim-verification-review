---
name: claim-verification-review
description: "Verify claims against artifacts; prove tests can fail."
version: 0.4.0
author: Hermes
platforms: [linux]
metadata:
  hermes:
    tags: [Review, Verification, Evidence, Testing]
---

# Claim Verification Review

Turn a repair claim into evidence. Every statement in a commit message, PR body or test
log is a hypothesis until a probe or a primary source confirms it. Use it before writing
a fix that rests on external behaviour, before reporting your own repair done, and when
auditing someone else's finished work. It does not re-audit a repository or change code
without authorization.

## When to Use

- Before implementing: the fix depends on how a parser, ioctl ABI, archiver or API behaves
- Self-review: the repair passes locally and you are about to call it done
- "Independently review <agent>'s completed work" / "verify these PRs"
- A commit asserts a mechanism ("owned", "bounded", "pinned") or CI is called "pre-existing"

## Prerequisites

- Read-only by default: record the authorized worktree, leave the original untouched, and
  keep probes and throwaway builds in scratch space outside the repo.
- The real dependency the code talks to. Never install packages or touch hardware to get
  it; if absent, label the claim `source-verified` only once the pinned source or
  specification has actually been read, and `hypothesis` if it has not. Every probe uses
  synthetic credentials; never print a real key.

## How to Run

Collect evidence with file reads and searches and run probes in a shell, one verdict per
claim against the pinned commit: the command, its output, and the source identity the
output belongs to.

## Independent Reviewers

Delegate only for a disjoint scope, pinned to a commit, read-only, with a findings
**file**: the returned summary is a self-report, and delivery/admission depends on how the
host runs the unit. Background delivery, yield rules, truncation and cancellation are in
`references/reviewer-orchestration.md`.

## Procedure

1. **Inventory claims and carriers.** One line per claim plus the artifact that would prove
   it. For a value (size, count, path, version, limit), list every carrier: prose, code,
   config, fixture, shipped artifact, schema. Name the authority for each claim and
   compare. A claim with no artifact is a finding; two internally consistent carriers that
   disagree are too. See `references/cross-representation-consistency.md`.
2. **Validate the premise.** Run the dependency dry or read the pinned primary source at
   the exact version; a correct implementation of a wrong premise is a regression. See
   `references/external-contract-verification.md`.
3. **Build a RED for a behavioral claim.** When the claim asserts behavior with a pre-fix
   state, fail on the pre-fix code *at the assertion the defect names*. If the test needs a
   seam the fix adds, the baseline is the pre-fix logic plus only that seam: an untouched
   version reads the real path and can pass without the code under test. Quote the failing
   line; label each test reproduction (fails before, passes after) or characterization
   (passes both; proves nothing about the repair). A non-behavioral claim (docs, config,
   contract) gets a source comparison or specification, not a fabricated RED.
4. **Map the branches.** One case for the hot path, one for the failure path: a miss-only
   suite passes with a dead cache. Show a cache or short-circuit is *taken* by
   instrumenting the harness, not with test-only production code; state what you could not
   observe, including a sibling path next to the recursion you bounded.
5. **Own the fixtures, in setup as well as cleanup.** Give each case a private namespace
   and fail closed when setup fails: an unchecked `fopen(...,"w")` after a failed `mkdir`
   writes through an existing file or planted symlink while every assertion passes. Assert
   that preexisting files, directories and symlinks survive, and that nothing is left.
6. **Bind identity and lifetime.** A substring, name match or anchored pattern is not
   ownership: an unrelated process whose argv merely contains the file name gets the
   signal. Compare identity fields with exact argument semantics, record `(pid, start
   time, exact argv)`, and revalidate before every irreversible step. Say what binding you
   did not get: a lifetime handle (`pidfd`) or an owned supervisor protocol closes what a
   re-check cannot.
7. **Make a transition a transaction.** Equality is not atomic compare-and-delete, and
   absence at lookup is not authority to delete what appears later. Serialize it (lock,
   owned generation) and name each irreversible step: signal, unlink, publish.
8. **Isolate each resource.** A relocated data root isolates files, not the executable,
   sockets or cleanup: resolve the absolute command, name every listener, and say whether
   the reviewed source ran. "Started" means ready -- a handshake or listener -- not a log
   line and a changed number.
9. **Reject masked CI, then grade.** An aborting early gate makes "no new failures
   downstream" unsupported: name the skipped checks and keep a patched-gate pass apart from
   the unmodified-tree verdict. Grade `confirmed-host` (executed), `source-verified`
   (pinned source or specification read), `device-required`, `not-reproduced`,
   `hypothesis`; never promote by association. Correct only what is authorized, minimally.

## Evidence Reuse and Stopping

Verification ends when every claim has an artifact whose execution identity matches the
tree: command and arguments, content hash, environment and selection, conditions. A tree
hash alone does not identify a temporary gate edit, an untracked fixture or another
selection -- say whether you report source or execution identity.

Re-run when content, selection, environment or a gate's state changed, the test is
nondeterministic, or the mandate asks for independent reproduction; record the reason and
both outcomes. An unexplained repeat of an identical run is waste, not evidence, and a
patched-gate pass is never the unmodified-tree verdict.

## Pitfalls

- **Bounding one recursion path** -- a depth limit does not prove a sibling parser safe.
- **Unverified rejections** -- confirm against primary source in both directions.
- **Limits dismissed as cosmetic** -- an off-by-one cap can violate a documented contract.

## Verification

For a behavioral claim, the reproduction fails on the seam-equivalent pre-fix copy at the
named assertion and passes after; a non-behavioral claim names its specification or source.
Each case names its branch and uncovered ones are stated; each report item names its
evidence class and deciding source; each changed value has every carrier updated or an
exemption recorded; the execution identity and the preservation witness (what it covers)
are recorded; `git diff --exit-code HEAD -- <reviewed paths>` shows no unintended edits.

## References

- `references/external-contract-verification.md` -- quoted literals, ioctl bitmaps, tar
  formats, seams, allowlists, limit contracts.
- `references/test-evidence-patterns.md` -- seam-only baseline, cache hit/miss, fixture
  ownership, process identity, bounded waits, serialized lifecycle.
- `references/reviewer-orchestration.md` -- background delivery, findings artifacts,
  cancellation, host adaptation.
- `references/cross-representation-consistency.md` -- one value in prose, code, config,
  tests and contracts: authority order, drift and a deterministic gate.

Related: `requesting-code-review`, `test-driven-development`.
