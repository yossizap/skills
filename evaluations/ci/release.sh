#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
set -euo pipefail
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
sha=$(git rev-parse HEAD)
ref=${GITHUB_REF_NAME:-main}
repo=${GITHUB_REPOSITORY:-yossizap/skills}
export HOME="$work/home"
unset CODEX_HOME PI_CODING_AGENT_DIR CLAUDE_CONFIG_DIR XDG_CONFIG_HOME XDG_DATA_HOME
mkdir "$HOME"
curl -fsSL --retry 3 "https://raw.githubusercontent.com/$repo/$sha/install.sh" -o "$work/install.sh"
cmp install.sh "$work/install.sh"
sh -s -- --repo "https://github.com/$repo.git" --ref "$ref" --install-dir "$work/checkout" -- --host all --profiles < "$work/install.sh"
test "$(git -C "$work/checkout" rev-parse HEAD)" = "$sha"
python3 evaluations/ci/check.py "$work/checkout" "$HOME"
python3 -m unittest discover -s tests -p test_install.py
python3 evaluations/handoff/restore.py "$work/seeds"
docker build --network default -t skills-release - < evaluations/ci/Dockerfile
docker run -i --rm --network none --cap-drop ALL -u "$(id -u):$(id -g)" -e HOME=/tmp -e PIP_NO_INDEX=1 \
  -v "$work/seeds:/seeds:ro" -v "$PWD/evaluations/handoff:/checks:ro" -w /checks skills-release python - <<'PY'
from pathlib import Path
from grade import grade
for task in ("queue", "cli", "library"):
    for arm in ("role", "skill"):
        name = f"{task}-{arm}"
        grade(Path("/seeds")/name/"create", task, "create")
        print(f"- {name} passed offline")
PY
