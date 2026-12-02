# Negative results and withdrawn claims

Rejected approaches are preserved so they are not rediscovered as novel.

## v0.2.0 was rejected

The 0.2.0 revision added useful RED and branch material but was not promoted:

- It described host-forced continuations as model choices.
- It guaranteed delivery and completeness more strongly than the host supports.
- It introduced an unsafe universal no-rerun rule.
- Its staging notes gave a token estimate from chars/4 without a tokenizer; that is not a
  measured token count.
- One evidence recommendation (delete the watched value, then expect a cache hit) was wrong
  because the cache revalidated on every call.

The version remains tagged for history.

## Universal "never re-run" rule

Rejected. Re-running is justified when content, selection, environment, a gate's state or
the mandate changes, when a test is nondeterministic, or when an independent reproduction
is required. The rule is now execution identity plus a recorded reason.

## Round-trip case

An earlier draft kept a compressed writer/reader round-trip case. It duplicated the external
contract reference without a new discriminator, and its justification was self-refuting. It
was removed; the rule remains in `external-contract-verification.md`.

## Cache-hit recipe

"Delete the watched value, then expect the cached value" forces a miss when the cache
revalidates the value on every call. Rejected. Instrument the harness and count scans.

## The icon review's proposed fix

"Change the 128 file to 32x32" is directionally right and incomplete. The generator emits
128x128; erasing that fact makes the generator documentation false. The accepted resolution
names the shipped size, the generator canvas and the reduction step. See
`references/cross-representation-consistency.md`.

## "A 32x32 icon is pixel-exact in every theme"

Written and then withdrawn during the same review. Some themes draw the system icon at
16x16 with `pixel` (a 2:1 reduction), and some use a 44x44 `cover` box as a fallback for
missing game art. A 32x32 source is exact only where the tile is 32px `pixel` or a
`pixelContain` box that draws it 1:1.

## Majority-vote gate

Rejected. Three stale carriers agreeing is not authority. The authority is per claim:
executed behavior or a measured corpus for what ships, the generator for what it emits, the
provider's pinned specification for a contract.

## Path-existence documentation checks

A path checker can be green while every numeric claim is wrong. It is necessary, not
sufficient. Cross-representation checks need value extraction, not link resolution.

## No measured improvement

No version has a controlled model comparison. Do not cite this repository as evidence that
the skill improves outcomes; it records the failures and the reasoning, not an effect size.
