#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
set -eu
cd "$(dirname "$0")/.."
python=${PYTHON:-python3}
"$python" evaluations/earlier/replay.py
"$python" evaluations/methods/replay.py
"$python" evaluations/prose/score.py evaluations/prose/results
"$python" evaluations/routing/report.py evaluations/routing/results/first.tsv
"$python" evaluations/routing/report.py evaluations/routing/results/revision.tsv
"$python" evaluations/routing/report.py evaluations/routing/results/challenge.tsv --challenge
"$python" evaluations/cues/run.py evaluations/cues/results/codex.jsonl
"$python" evaluations/cues/run.py evaluations/cues/results/local.jsonl
"$python" evaluations/cues/single.py evaluations/cues/results/single.jsonl
"$python" evaluations/cues/work.py evaluations/cues/results/work.jsonl
"$python" evaluations/cues/single.py evaluations/cues/results/reverse.jsonl
"$python" evaluations/cues/compare.py
"$python" evaluations/navigation/score.py
"$python" evaluations/navigation/compare.py
for report in structured-local-results structured-local-followup structured-local-evidence; do
    "$python" evaluations/navigation/structured_local.py --out "evaluations/navigation/$report.jsonl" --replay >/dev/null
done
"$python" evaluations/navigation/hard_local.py --out evaluations/navigation/hard-local-results.jsonl --replay --require-complete >/dev/null
for report in hard-routed descriptive-local-results; do
    "$python" evaluations/navigation/hard_local.py --out "evaluations/navigation/$report.jsonl" --replay >/dev/null
done
"$python" evaluations/navigation/grade_code.py
"$python" evaluations/navigation/grade_code.py --followup
"$python" evaluations/navigation/grade_code.py --local
"$python" evaluations/navigation/grade_code.py --extended
"$python" evaluations/navigation/effect_report.py
"$python" evaluations/navigation/autonomous_report.py
"$python" evaluations/navigation/autonomous_report.py --framed
"$python" evaluations/navigation/repair_report.py
"$python" evaluations/navigation/local_stages.py
"$python" evaluations/navigation/diagnostic.py
"$python" evaluations/cues/scope.py evaluations/cues/results/scope.jsonl
"$python" evaluations/pcb/score.py
"$python" evaluations/handoff/report.py
"$python" evaluations/ci/score.py
