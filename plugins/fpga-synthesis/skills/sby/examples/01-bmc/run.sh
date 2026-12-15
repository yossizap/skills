#!/bin/sh
set -eu
cd "$(dirname "$0")"
# Preserve an existing run; use a clean copied example for each verification.
sby counter.sby positive
test "$(cat counter_positive/status)" = PASS
if sby counter.sby negative; then
  echo "ERROR: deliberately false assertion unexpectedly succeeded" >&2
  exit 1
fi
test "$(cat counter_negative/status)" = FAIL
echo "PASS: positive control and intended counterexample both observed"
