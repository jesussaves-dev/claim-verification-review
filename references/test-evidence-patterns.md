# Test evidence patterns

Worked shapes for step 3 (RED that isolates the defect), step 4 (branch coverage) and
step 6 (ownership and isolation). Names are placeholders; the shapes are what transfer.

## 1. The baseline that ignores the seam (false green)

A supervisor script gains an env root (`RUN_DIR`) so a host test can point its pidfile,
lock and log at a scratch directory. The first RED run used the untouched pre-fix script.
That version ignores `RUN_DIR`, so it read the real system path, which does not exist on a
workstation:

- "stop leaves a process that reused the number alone" **passed** — there was no pidfile,
  so nothing was killed. The assertion was satisfied by the absence of the code under test.
- "start reports a server" **failed** — for a missing directory, not the defect.

Both outcomes are unrelated to the defect and the first one is a false green. The honest
baseline is the pre-fix logic plus only the seam: keep a copy whose single delta from the
fixed version is the defect, run the same test, and quote the failing line. With that,
three checks failed with the defect's own signature (killed the stranger, trusted a stale
number, left a SIGTERM-ignoring server running).

Rule: if the baseline does not parse or honour the seam, it never reached the code under
test and its result is not RED evidence. Show the differing line, not just a non-zero exit.

## 2. Miss-only and hit-only coverage

A daemon caches a process id. The new self-test exercised a cold scan, a miss, and a
rescan after the process went away — never the cache *hit*. A regression that made the
cache permanently cold (the performance reason the cache exists) would still pass. Review
also found the fix changed a failure path's return value (a scan error now returns "not
found" instead of the cached number) and no case pinned that difference.

Rule: list the branch behind each case. Add one that proves the hot path is taken — a
second lookup that must return the cached value while a full scan would now produce a
different answer (mutate the test-owned source between lookups) — and one that reaches the
changed failure path. If the only observable difference needs a test-only flag in
production code, decline the flag and state that only the miss path is covered. A shipping
decision to accept that gap is fine; an unstated gap presented as coverage is not.

## 3. Process ownership versus pattern matching

A test helper backgrounded a sleeper to hold a lock. Cleanup ran `pkill -f 'sleep 31$'`.
Two unrelated processes with the same argv matched, and the commit subject claimed
ownership. Anchoring the pattern more tightly does not create ownership; it narrows the
set of strangers you kill.

Recipe: the lock-owning subshell `exec`s the sleeper so `$!` is the process itself, the
test records that PID, and cleanup/INT/TERM traps kill and `wait` for exactly it. Add an
identical unrelated stand-in before the run and assert it is still alive afterwards. Signal
handling exercised only by reading the trap is not exercised — either send the signal in a
case or label it reviewed-statically.

## 4. The test that hangs instead of failing

The same supervisor test asserted "stop terminates the server", then cleaned up with
`kill $F $G; wait $F $G`. When `stop` was the thing under test and the assertion was about
to fail, the stand-in was still running: `wait` blocked forever, the runner's timeout
killed the whole command, and the failing assertion was never printed. The evidence run
lost its output after 900 seconds.

Recipe: bound every wait and join; in cleanup, kill before waiting; run the suite under an
external timeout so a hang becomes a failure with a log. Prove it by running the pre-fix
version: it must exit non-zero with the named assertion, not time out.

## 5. Fixture carry-over

An early case in an archive test needed to accept an unsigned package, so it set the
"allow unsigned" switch. The switch was never cleared. The later case that was supposed to
prove signature enforcement ran with the guard already off, and passed without proving
anything.

Rule: reset per case, and assert the guard is off immediately before the case that depends
on it. A case that would pass with the feature removed is not evidence for the feature.

## 6. The self-confirming round-trip

A writer escaped characters in quoted configuration values; the reader unescaped them; the
tests round-tripped the two and passed. The real parser treats quoted values as literal
bytes, so the pair agreed with each other and disagreed with every consumer: an existing
saved value read back one byte short, and a maximum-length secret became one byte too long
and was rejected.

Rule: a round-trip through the code's own writer and reader is a compatibility test between
two halves of one assumption. Feed the new reader a legacy fixture produced by the old
code, and feed the new writer's output to the real parser at its pinned version. See
`external-contract-verification.md` for the probe recipe and evidence classes.
