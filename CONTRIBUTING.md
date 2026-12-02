# Contributing

Contributions are welcome if they improve verification, not if they add instructions for
their own sake.

## What a change must include

1. **Observed failure.** What went wrong, where, and how it was observed. A hypothesis is
   allowed, but label it.
2. **Evidence.** The command, output, file hash or pinned source that supports the failure.
   Use the classes in `SKILL.md`: `confirmed-host`, `source-verified`, `device-required`,
   `not-reproduced`, `hypothesis`.
3. **Confirmed versus inferred cause.** State which part is demonstrated and which is a
   guess. Do not turn a correlation into a mechanism.
4. **Transferable principle.** One rule that changes a decision, not a story about one
   project.
5. **Worked example.** Put it in `references/` or `examples/`, with names and paths
   sanitized.
6. **Validation status and method.** What was run, what was not, and what measurement would
   settle it.
7. **Context overhead.** Character/word counts for `SKILL.md`; note any new reference and
   when it loads.

## Evidence standards

- Reproduce before correcting when practical. A test that passes before and after proves
  compatibility, not a repair.
- Show the failing assertion, not just a nonzero exit.
- A green suite does not clear a branch the suite never exercised.
- Do not label a reviewer summary `confirmed-host`. Verify the side effect.
- A negative result is useful: record it in `research/negative-results.md`.
- Never present an unmeasured improvement as validated.

## Scope and safety

- The skill is read-only by default. Do not add a rule that changes code, signals a
  process, installs packages or touches hardware without an explicit mandate.
- Do not add a universal prohibition (for example, "never re-run a test") without the
  conditions under which it is wrong.
- Prefer a condition plus a decision over an exhortation.
- Keep the body focused. Put long cases in `references/`, and do not duplicate a rule in
  three places.

## Context budget

The body is what every activation pays. v0.4.0 is about 7.9k characters. Keep new body text
under roughly 8k characters unless a measured benefit justifies the cost; add a reference
instead. A reference is paid only when its trigger is reached.

## Sanitization

Before opening a PR, remove:

- private filesystem paths, usernames, hostnames and email addresses;
- credentials, tokens, keys and session identifiers;
- raw transcripts and private repository details;
- unpublished vulnerabilities and third-party material without redistribution rights.

Use placeholders (`<repo>`, `<agent>`, `example.org`) and synthetic fixtures. State whether
an example is observed or constructed.

## Review and versioning

- Each meaningful change needs an independent read for accuracy, unsafe universal rules,
  redundancy and overhead.
- Use SemVer for the skill content. Tag releases `vX.Y.Z`; keep `CHANGELOG.md` accurate,
  including rejected versions.
- A rejected approach may stay in history and in `research/negative-results.md`; it must not
  be presented as current guidance.
- By contributing you agree to license your contribution under GPL-3.0-only.
