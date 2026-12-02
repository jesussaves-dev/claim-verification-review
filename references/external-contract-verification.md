# Verifying external contracts

A repair that encodes a wrong belief about its dependency is worse than none: it passes
its own tests and corrupts real inputs. Check the dependency first.

Provenance note: these cases were observed on a specific 2026-12-02 host. The upstream
commits and tool versions were not all preserved in the sanitized record; treat each case
as an illustrative source-verified shape, not a reproducible version claim. Where a version
is named, it is the one tested. A pinned specification counts as `source-verified`; an
unpinned document is `hypothesis`.

## Rule

The test suite proves internal consistency. Only the real consumer, or its pinned source,
proves compatibility. Prefer, in order: execute the real tool in a parser-only/dry mode >
read the pinned upstream source at the vendored version > read upstream docs > reasoning.
Each step down is a weaker evidence class — record which one you actually used.

## Case: quoted config values are literal bytes

A writer escaped `"` and `\` inside `psk="..."` and `ssid="..."`. Measured with the real
parser (`wpa_supplicant -dd -K -c <file>`, no interface needed, synthetic credentials):

| input | intended | after escaping |
|---|---|---|
| name with a quote | 10 bytes | 11 bytes |
| name with a backslash | 9 bytes | 10 bytes |
| 63-char PSK with a quote | 63 | 64, exit 255 (invalid length) |
| existing `Cafe\Back` read back | 9 | 8 |

Scope: this is the hostap/wpa_supplicant config parser's rule at the pinned revision —
quoted values are literal and terminate at the last quote. Do not restate it as a general
property of "config files"; other parsers (JSON, TOML, shell) do process escapes, and a
different supplicant version or fork may differ. Cite the revision you verified.

Probe recipe: fixtures with known byte lengths, parser in check-only mode, assert the
parsed byte lengths and the exit status. Also feed a *legacy* pre-existing fixture through
the new reader — that is what catches damage to saved state. Keep every credential
synthetic; a diagnostic must never print a real key.

A unit test that round-trips through the same wrong writer and reader validates the bug:
it is a compatibility test between two halves of one mistake, not evidence of correctness.

## Case: ioctl bitmaps whose type 0 is a special case

`EVIOCSMASK` with `type = 0` is an event-**type** bitmap, not an EV_SYN code subset: the
kernel maps `EV_SYN == 0` to `EV_CNT` and skips SYN filtering, so the mask cannot suppress
`SYN_DROPPED`. A finding claiming otherwise was rejected on that basis. Verify against the
exact kernel version's `evdev.c` (`__evdev_is_filtered`, the `counts[]` table).
`source-verified` here, not `confirmed-host`.

## Case: archive tooling differs between implementations

GNU tar marks hardlink members with `h` in a verbose listing; BusyBox tar prints a `->`
arrow instead. A validator written against one listing silently passes hardlinks under the
other. Name the implementation and version in the claim — "tar rejects symlinks" is not a
contract without them. If the platform binary is absent on the host, the result is
`source-verified`, not tested.

## Case: test seams and unset-versus-empty expansion

`tests/run.sh` used `: "${HOST_ADDR=192.0.2.10}"` — `=` assigns only when the
variable is **unset**; an exported empty value survives (`:-` would also replace an empty
one). In the settings source, any non-NULL `getenv("HOST_ADDR")` — including `""` — skips
interface discovery entirely, so the pin is deterministic but also live at runtime for
anyone who sets it.

Lesson: read the expansion operator and the consumer branch, not the comment. Test unset,
empty and non-empty separately, and do not present a runtime override as inert because a
test runner is its usual caller.

## Case: prefix allowlists

`startswith` on an allowlist entry exempts every sibling sharing the prefix (`assets`
excusing `assets-old`). The correct predicate is exact match or `entry + "/"` prefix.
Probe four names: the entry, a descendant, a prefix sibling, and a lookalike with a
different separator.

## Case: a limit that looks cosmetic

One parser capped nested objects at 65 while its sibling JSON parser rejected 65 (66 failed
both). That is a real contract inconsistency — two consumers of the same document disagree
about which documents are valid — not merely a doc nit. Before downgrading any limit
finding, check three things: what the documented or sibling contract says, whether
rejection is silent (truncation) or explicit, and whether the consuming loop assumes
success. Then classify. A safe over-limit path that returns an error is different from one
that yields a partially built object.
