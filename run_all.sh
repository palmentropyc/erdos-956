#!/bin/sh
# Runs every check. Exit status is non-zero if one of them fails or runs out of time.
cd "$(dirname "$0")" || exit 1
PY="${PYTHON:-python3}"
mkdir -p logs
for s in check_lower_bound check_lemmas; do
  "$PY" "$s.py" > "logs/$s.log" 2>&1
  code=$?
  cat "logs/$s.log"
  if [ $code -ne 0 ]; then echo "RUN_ALL: $s failed (status $code)"; exit 1; fi
  if ! grep -q '^failures: 0$' "logs/$s.log"; then echo "RUN_ALL: $s did not finish"; exit 1; fi
done
echo "RUN_ALL: all checks passed"
