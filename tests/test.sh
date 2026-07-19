#!/bin/bash
# pytest is baked into the environment image (environment/Dockerfile).
# Do not use `set -e`: we always want to write a reward and exit 0.

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit 0
