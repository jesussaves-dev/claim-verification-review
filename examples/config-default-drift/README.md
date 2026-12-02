# Default drift in code, config, docs and tests

A small constructed case (not an observed incident) showing three carriers that agree with
each other and disagree with the runtime default. Majority is not authority.

## Run

```sh
sh run.sh
```

## What is here

- `fixture/app/settings.py` — the runtime default: `DEFAULT_RETRIES = 3`.
- `fixture/config/example.conf` — the sample config: `retries = 4`.
- `fixture/README.md` — the documentation: "retries 5 times".
- `fixture/tests/test_settings.py` — a fixture that pins 5, so the default is never read.
- `fixture-fixed/README.md` — names all three roles.
- `verify.py` — extracts the four values and fails on the unexplained differences.

The lesson generalizes: a doc, a sample config and a test can all encode the same wrong
value. Check the resolved default, not the most common number.
