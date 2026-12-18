#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
set -euo pipefail
repo=$(cd "$(dirname "$0")/../.." && pwd)
report_only=false
if [[ ${1:-} = --report-only ]]; then report_only=true; shift; fi
output=${1:?Usage: run_local.sh [--report-only] OUTPUT [all|projects|problems]}
scope=${2:-all}
case "$scope" in
  all) tasks=(queue cli library ranges code0 code1 code2 debug routing navigation architecture writing) ;;
  projects) tasks=(queue cli library ranges) ;;
  problems) tasks=(code0 code1 code2 debug routing navigation architecture writing) ;;
  *) echo "Invalid scope: $scope" >&2; exit 2 ;;
esac
mkdir -p "$output"
output=$(cd "$output" && pwd)
cd "$repo"
PYTHON=${PYTHON:-python3}
if ! "$PYTHON" -c 'import sys; sys.exit(sys.version_info < (3, 9))'; then
  for candidate in python3.12 python3.11 python3.10 python3.9; do
    if command -v "$candidate" >/dev/null && "$candidate" -c 'import sys; sys.exit(sys.version_info < (3, 9))'; then
      PYTHON=$candidate
      break
    fi
  done
fi
"$PYTHON" -c 'import sys; sys.exit(sys.version_info < (3, 9))' || { echo "Python 3.9+ required" >&2; exit 2; }
export PYTHON
unset CPU_ARM
identity=$( { git rev-parse HEAD; git diff HEAD --binary | sha256sum; git ls-files -o --exclude-standard evaluations/ci | while IFS= read -r file; do sha256sum "$file"; done; } | sha256sum | cut -d ' ' -f 1)
if [[ -f "$output/.source-identity" ]]; then
  if [[ $(cat "$output/.source-identity") != "$identity" ]]; then
    echo "Output belongs to a different source revision or working tree" >&2; exit 2
  fi
elif [[ -n $(find "$output" -mindepth 1 -maxdepth 1 -print -quit) ]]; then
  echo "Populated output has no source identity" >&2; exit 2
else
  printf '%s\n' "$identity" > "$output/.source-identity"
fi
if [[ "$report_only" = true ]]; then
  "$PYTHON" evaluations/ci/performance.py "$output" "$scope" --out "$output/report"
  cat "$output/report/report.md"
  exit 0
fi
for model in 4b 9b; do
  pending=()
  for task in "${tasks[@]}"; do
    shard="$output/$model-$task"
    if [[ -f "$shard/results.jsonl" ]] && "$PYTHON" - "$shard/results.jsonl" "$model" "$task" <<'PY'
import json, sys
from pathlib import Path
sys.path.insert(0, 'evaluations/ci')
from compare_results import ARMS, PROJECTS, PROBLEMS
path, model, task = sys.argv[1:]
try:
    rows = [json.loads(line) for line in Path(path).read_text().splitlines()]
    cases = set()
    keys = set()
    for row in rows:
        if row['model'] != model or row['arm'] not in ARMS or type(row['accepted']) is not bool:
            raise ValueError('Invalid model, arm, or outcome')
        case = row['stage'] if task in PROJECTS else row['case']
        if task in PROJECTS:
            if row['case'] != task or case not in ('create', 'use'):
                raise ValueError('Invalid project case')
        elif row['group'] != task:
            raise ValueError('Invalid problem group')
        cases.add(case)
        keys.add((row['arm'], case))
    if (len(cases) != {**PROJECTS, **PROBLEMS}[task] or
            len(rows) != len(keys) or len(keys) != 4 * len(cases) or
            keys != {(arm, case) for arm in ARMS for case in cases}):
        raise ValueError('Incomplete shard')
except (AssertionError, KeyError, ValueError, TypeError):
    sys.exit(1)
PY
    then
      echo "Skipping complete $model-$task" >&2
    else
      if [[ -f "$shard/results.jsonl" ]]; then
        mv "$shard/results.jsonl" "$shard/results.partial.$(date +%s).jsonl"
      fi
      pending+=("$task")
    fi
  done
  if ((${#pending[@]})); then
    for task in "${pending[@]}"; do
      case "$task" in
        queue|cli|library|ranges|code*) docker build -t skills-handoff:offline - < evaluations/ci/Dockerfile; break ;;
      esac
    done
    CPU_MODEL="$model" CPU_OUTPUT_DIR="$output" CPU_TASKS="${pending[*]}" bash evaluations/ci/cpu.sh batch
  fi
done
"$PYTHON" evaluations/ci/performance.py "$output" "$scope" --out "$output/report"
cat "$output/report/report.md"
