#!/bin/sh
# Reproduce both outcomes. No writes outside a temporary directory.
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM

set +e
python3 verify.py > "$tmp/fail"
status=$?
set -e
test "$status" -eq 1
diff -u expected-fail.txt "$tmp/fail"

python3 verify.py --docs fixture-fixed/docs/ICONS.md > "$tmp/pass"
diff -u expected-pass.txt "$tmp/pass"
echo "example: both outcomes reproduced"
