#!/bin/bash
# pytest + pytest-json-ctrf are baked into the single environment image.
# This script installs/downloads nothing. Reward and ctrf go to /logs/verifier/.
mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

# test.sh itself must always exit 0; pass/fail lives in reward.txt.
exit 0
