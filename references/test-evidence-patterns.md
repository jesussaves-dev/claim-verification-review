# Test evidence patterns

Worked shapes for the RED (step 3), branch (4), ownership (5-6) and lifecycle (7-8) steps.
Names are placeholders; the shapes transfer.

## 1. The baseline that ignores the seam

A supervisor script gains an env root (`RUN_DIR`) so a host test can point its pidfile,
lock and log at a scratch directory. The first RED used the untouched pre-fix script: it
ignored `RUN_DIR`, read the real system path, and produced two meaningless results — one
check "passed" because the code under test never ran, another failed for a missing
directory.

The honest baseline is the pre-fix logic plus only the seam. Quote the failing line; a
nonzero exit for an unrelated reason is not RED.

The same review had a second seam in the wrapper: `up` started a hardcoded installed
script, so a copy under test launched a different revision. Relocating the data root does
not relocate the executable.

## 2. Cache hit and miss

A daemon caches a pid. The self-test covered a cold scan, a miss, and a rescan after the
name changed — never the cache *hit*. Making the cache permanently cold left the suite
green, so the performance branch the cache exists for had no regression coverage.

Recipe: instrument the harness, not production. Include the daemon's own source, count
`opendir(3)` calls, and assert one scan for two stable lookups, one more after the comm
changes, and none while the cached entry stays valid.

A wrong recipe worth knowing: "delete the comm file, then expect the cached pid" forces a
miss, because the cache revalidates the name on every call. A mutation must preserve the
prerequisites of the branch it measures.

## 3. Fixture ownership: setup, not just cleanup

A self-test wrote into a shared directory by name. An existing `4242/comm` was truncated,
a symlink planted at `4242` was written through, and a comm in its own pid's directory was
rewritten — while all three printed assertions said `1`. `mkdir`'s result controlled only
the removal; both branches proceeded to `fopen(...,"w")`.

Recipe: `mkdtemp` a private directory, build every fixture under it, fail the run when a
setup step fails, remove the private directory at the end, and assert that preexisting
regular files, directories and symlinks survive byte-for-byte with no entries added.

## 4. Process identity, not resemblance

A wrapper accepted any argv containing the script name (`--note=not-worker.py.bak`),
so `down` killed an unrelated sleeper. Identity is the exact argument, plus a lifetime
binding: `(pid, /proc stat field 22 start time)` revalidated immediately before every
signal. A match at entry is not a binding — the child can `exec`, and the number can be
reused before the later `kill`.

State the residual plainly: the gap between the start-time check and the `kill(2)` needs a
lifetime handle (`pidfd_open`) that a portable shell does not have.

## 5. The test that hangs instead of failing

A test asserted "stop terminates the server", then cleaned up with `kill $F $G; wait $F $G`.
Its subjects were finite sleepers that took TERM; what actually blocked was a bare `wait`
on a subject that ignored TERM, which ran to the runner's timeout. The redirected log
already held the failing assertions after that timeout: capture is not display.

Recipe: bound every wait, kill before waiting, synchronize on a readiness marker before
sending the signal you expect to be ignored, and run under an outer timeout that preserves
the log and reports surviving processes.

## 6. Serialized lifecycle

Cleanup did: `p = lookup` (may fail), `q = read the pidfile`, remove if `q == p`. A start
can publish between the two reads, and the last one was the new generation: an
`[ -z "$p" ] || ...` branch deleted a start's own pid and PIN even though the lookup had
failed. `q == p` is equally not atomic: a start can replace both files between the compare
and the unlink.

Deterministic schedule: delay `rm` at the decision boundary with a PATH shim, start a
server while the stop sleeps, then assert the new pid and PIN survive. Against the pre-fix
wrapper this fails at exactly those two cases and at the substring and start-time identity
cases beside them.

Fix shape: one transition at a time (atomic `mkdir` lock; a lock whose owner is gone is
renamed aside so one waiter reclaims it), and remove only the generation that was stopped.
