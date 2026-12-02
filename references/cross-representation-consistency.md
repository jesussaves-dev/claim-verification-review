# Cross-representation consistency

A value is asserted every time it is written down. Two prose sentences that agree prove
only that one copied the other. The check is to enumerate every carrier of the value,
extract it deterministically, and compare each carrier with the authority for the claim it
actually makes.

Use this when a size, count, path, version, limit, schema or default appears in more than
one of: documentation, source constants, configuration, tests/fixtures, generated or
shipped artifacts, external contracts.

## Authority is per claim, not global

There is no single ranking that resolves every case. First decide what the carrier is
claiming, then pick the authority for that claim.

| Claim | Authority | Not authoritative |
|---|---|---|
| What ships or what the program does | Measured artifact corpus or executed behavior at a pinned revision | A prose sentence, a sample config, a test fixture |
| What a generator emits | The generator's code and an actual run | The shipped corpus (it may be post-processed) |
| What the default behavior is | The runtime default after all fallbacks resolve | The example config, the README |
| What the external system requires | The provider's pinned specification or executable contract | The client, its docs, its mocks |
| What a test exercises | The executed assertion and its fixture | A test name or a comment |

Two carriers may legitimately differ because they make different claims. "The set ships at
32x32" and "the generator emits 128x128" can both be true. The defect is an unexplained
difference or a carrier presented as a different role than it has.

Separate descriptive from normative claims. A descriptive claim ("what the code does
today") follows executed behavior even when that behavior is a bug; a normative claim
("what should ship") follows the intended contract. Do not turn a bug into the standard,
and do not make documentation contradict the code without recording the defect.

## Procedure

1. Write the claim as one sentence with units and version: "the shipped icon set is 32x32
   at revision X", not "icons are small".
2. Enumerate carriers with a command: `rg` for prose and constants, a config parser for
   defaults, a fixture reader, `identify`/a header parser for assets, a schema or lock file
   for contracts. Record the command.
3. Extract each value mechanically. Prefer a real parser over a regex. A regex is
   acceptable only for a stable format, and it must fail loudly on zero or multiple
   matches. Record the revision, file hash and command with each value.
4. Assign authority per claim. Mark intentional differences explicitly with the role that
   explains them.
5. Gate the result: exit nonzero on an unexplained mismatch. Put the gate where the value
   matters (CI, generation, release), not only in a review note.
6. Correct every carrier that asserts the same claim, not just the one named in the
   report. Record intentional role differences as exemptions. If the authority itself is
   wrong, correct it first: descriptive text follows actual behavior (and records the bug),
   while normative text follows the intended contract (and fixes the tool).

## Worked case: icon dimensions

A documentation review found that one file said override icons were 128x128 while another
said the current set was 32x32. The carriers were:

| Carrier | Value | What it actually established |
|---|---|---|
| Doc A | 128x128 | A belief about the shipped set |
| Doc B | 32x32 | A belief about the shipped set |
| Shipped override icons (source-of-truth folder, 57 files) | 32x32, all | What ships |
| Working-set icons (installed folder, 53 files) | 32x32, all | What the build installs |
| Generator constant | 128 | The generator's canvas |
| Renderer | accepts either, fits to the tile | What the display does |

The two icon folders are different sets, not two measurements of one set; both were 32x32.
The reproducible fixture uses three synthetic icons and does not reproduce the counts.

The review's proposed fix was "change Doc A to 32x32". That is right about the shipped
size and wrong as a complete correction: the generator really emits 128, so deleting that
fact would make the generator documentation false and invite the same contradiction on the
next pass. The correct resolution names both roles: "the set ships at 32x32; the generator
emits 128x128, a 4x multiple; reduce to 32x32 before adding it to the set." A gate then
checks the shipped-size claim against the corpus and allows the generator constant to
differ only when the documentation names it as a canvas.

Why the contradiction survived: each sentence could be checked against a nearby source and
look true. Doc A matched the generator; Doc B matched the corpus. The documentation checker
validated paths only, so no tool compared the two claims to one another or to the artifact
corpus.

The reproducible fixture for this case is in
`examples/icon-dimension-contradiction/`.

## Generalizations

| Domain | Carriers to enumerate | Common failure |
|---|---|---|
| Source code | Code default, CLI help, README, tests, changelog | Help text and README agree on an old default; code moved on |
| Configuration | Sample config, schema default, code fallback, deployment manifest | Sample says 4, code fallback is 3, no test reads the resolved default |
| Tests | Fixture constant, production constant, golden file, assertion | Fixture hardcodes the old limit, so the test passes while production changed |
| External contract | Client version, server schema, docs, lock file | Client and docs agree on an obsolete protocol version; the provider's spec moved |
| Generated assets | Source art, generator constant, shipped files, renderer | Generator canvas and shipped size are treated as the same claim |
| Data/schema | Migration, model, fixture, docs | Docs show a column that no migration creates |

## Failure modes

- **Most recent edit wins.** The newest prose is not evidence; it may be the drift.
- **Majority vote.** Three stale carriers outvoting one correct runtime default is still
  wrong.
- **Fixing prose to match a tool** without asking what the tool produces versus what ships.
- **Comparing only two carriers** and declaring consistency; the third is where the
  contradiction lives.
- **A gate that requires all values to be equal**, which forbids intentional role
  differences and gets disabled.
- **Silent exemptions.** A documented, reasoned exemption is part of the evidence; an
  ignored mismatch is not.

## When not to add a gate

- The number is illustrative and marked non-normative ("for example, 128").
- The carriers intentionally differ by role and the difference is documented.
- No stable extractor exists. Then record a manual observation with its revision and say
  it was manual; do not claim mechanical verification.
