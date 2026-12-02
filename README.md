# claim-verification-review

A skill for turning claims into evidence: claimed fixes, documentation statements, config
defaults, test fixtures and external contracts. Every claim is a hypothesis until a probe,
a primary source or a measured artifact confirms it.

Version 0.4.0. The skill is plain Markdown, names no model or repository, and keeps detailed
worked cases in on-demand references.

## Why this exists

Agent reviews fail in repeatable ways:

- a fix is accepted because the new test passes, without showing the test fails on the
  pre-fix code at the assertion the defect names;
- a green suite is treated as proof of a branch the suite never exercised;
- a process is killed by name or substring rather than by identity;
- a completion summary is treated as the whole report;
- one value is written in docs, code, config, tests and shipped artifacts, and nobody
  compares the carriers.

The skill supplies a claim inventory, evidence classes, a RED/ownership/lifecycle
procedure, and a cross-representation check.

Design constraints:

- **Model-independent** — no model names or model-specific instructions.
- **Harness-independent** — the body names no agent tools; only the marked adapter does.
- **Repository-independent** — no project names, private paths or copied fixtures.

## Install

Hermes:

```sh
git clone https://github.com/jesussaves-dev/claim-verification-review
cp -a claim-verification-review ~/.hermes/skills/software-development/
```

Claude Code, Codex and other skill-capable agents: the body is ordinary Markdown with YAML
frontmatter. Place `SKILL.md` where that agent discovers skills, or pass it as context and
keep `references/` beside it for on-demand loading. This format has **not** been tested in
those agents; see [Compatibility](#compatibility).

## Use

Load the skill when:

- reviewing a claimed fix, PR or completed agent task;
- a commit asserts "owned", "bounded", "pinned" or "pre-existing";
- CI is red and the failure was called unrelated;
- a size, count, path, version, limit or default appears in more than one of docs, code,
  config, tests, assets or contracts.

Start with `SKILL.md`. Load only the reference that matches the claim:

| Reference | Load when |
|---|---|
| `references/external-contract-verification.md` | A claim depends on a parser, ABI, archive format, API or limit |
| `references/test-evidence-patterns.md` | Building or judging a RED, branch coverage, fixtures, identity, lifecycle |
| `references/reviewer-orchestration.md` | Delegating review, or a verdict arrived late or truncated |
| `references/cross-representation-consistency.md` | One value appears in prose, code, config, tests, assets or contracts |

## Evidence model

Every finding gets one class, defined in `SKILL.md`: `confirmed-host`, `source-verified`,
`device-required`, `not-reproduced`, `hypothesis`.

A reviewer's summary is evidence that a second context checked something, not
`confirmed-host`. A green suite is not proof of a branch; name the assertion.

## Repository layout

```
SKILL.md                       the skill body
references/                    on-demand procedures and worked cases
examples/                      sanitized, reproducible failure examples
benchmarks/                    static checks, scenario cases, evaluation design
research/                      findings, negative results, hypotheses, validation
CHANGELOG.md                   version history with status and limitations
CONTRIBUTING.md                evidence and contribution rules
LICENSE                        GNU GPL v3
```

Run the local checks:

```sh
python3 benchmarks/run.py
sh examples/icon-dimension-contradiction/run.sh
sh examples/config-default-drift/run.sh
```

## Validation status

- v0.1.0–v0.3.0 `SKILL.md` bodies are preserved byte-for-byte from the 2026-12-02
  development record, including the rejected v0.2.0. Their references were sanitized for
  publication; the change is recorded in `research/provenance.md`.
- The v0.3.0 lifecycle, identity and fixture cases were reproduced on a host against the
  reviewed revisions; host delivery claims were source-read. No live model comparison was
  run.
- v0.4.0 adds the cross-representation step and reference. Its examples and static checks
  pass locally. The effect on review quality is **not measured**; it is a hypothesis.
- No hardware, production service, real PID recycling or installed-service run.

## Compatibility

| Agent | Status |
|---|---|
| Hermes | The 0.1.0 baseline was loaded and rendered by Hermes; this repository version has not been installed. |
| Claude Code | Plain Markdown + YAML frontmatter; discovery format untested. |
| Codex | Plain Markdown + YAML frontmatter; discovery format untested. |
| Other skill-capable agents | Body is model- and harness-independent; discovery and reference loading untested. |

The body names no agent tools; the only harness-specific text is the clearly marked Hermes
adapter in `references/reviewer-orchestration.md`.

## Limitations

- No measured accuracy, turn, token or wall-time improvement for any version.
- The description's activation effect is unmeasured.
- Portable shell cannot close a check-to-signal race; the residual is stated in the skill.
- Linux only: the process-identity recipes use `/proc` and `pidfd`; macOS and Windows are
  untested.
- Cross-representation gates need a stable extractor. The examples use small parsers; real
  formats may need a schema or a pinned tool.
- Examples are synthetic or sanitized; they demonstrate the method, not prevalence.

## License

GNU General Public License v3.0. See `LICENSE`.
