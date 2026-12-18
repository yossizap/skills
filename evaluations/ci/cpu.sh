#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
set -euo pipefail
run_batch() {
  repo=$(pwd)
  for task in $CPU_TASKS; do
    shard="$CPU_OUTPUT_DIR/$CPU_MODEL-$task"
    mkdir -p "$shard"
    script=suite
    case "$task" in queue|cli|library|ranges) script=handoffs ;; esac
    echo "Running $CPU_MODEL-$task" >&2
    (cd "$shard" && "${PYTHON:-python3}" "$repo/evaluations/ci/$script.py" "$task")
  done
}
if [[ "${BASH_SOURCE[0]}" != "$0" ]]; then return 0; fi
work=$(mktemp -d)
trap 'if [[ -n ${pid:-} ]]; then kill "$pid" 2>/dev/null || :; fi; rm -rf "$work"' EXIT
fetch() {
  curl -fsSL --retry 3 "$1" -o "$work/$2"
  echo "$3  $work/$2" | sha256sum --check >&2
}
fetch https://github.com/ggml-org/llama.cpp/releases/download/b13435/llama-b13435-bin-ubuntu-x64.tar.gz llama.tgz 019514439e3397a7c83686c3529132bfe75787e6fd9893214a1416b84763f045
export CPU_MODEL="${CPU_MODEL:-3b}"
case "$CPU_MODEL" in
  4b) fetch https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/resolve/e87f176479d0855a907a41277aca2f8ee7a09523/Qwen3.5-4B-Q4_K_M.gguf model.gguf 00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4 ;;
  9b) fetch https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/resolve/3885219b6810b007914f3a7950a8d1b469d598a5/Qwen3.5-9B-Q4_K_M.gguf model.gguf 03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8 ;;
  3b) fetch https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF/resolve/7dabda4d13d513e3e842b20f0d435c732f172cbe/qwen2.5-3b-instruct-q4_k_m.gguf model.gguf 626b4a6678b86442240e33df819e00132d3ba7dddfe1cdc4fbb18e0a9615c62d ;;
  *) exit 2 ;;
esac
tar -xzf "$work/llama.tgz" -C "$work"
server=$(find "$work" -name llama-server -type f -print -quit)
export LD_LIBRARY_PATH="$(dirname "$server")"
if python3 - <<'PY'
import socket
with socket.socket() as connection:
    connection.settimeout(1)
    raise SystemExit(connection.connect_ex(("127.0.0.1", 18475)) != 0)
PY
then
  echo "Port 18475 is already in use; refusing another CPU server" >&2
  exit 1
fi
"$server" -m "$work/model.gguf" -t 4 -ngl 0 -np 1 -c 32768 --host 127.0.0.1 --port 18475 >"$work/server.log" 2>&1 &
pid=$!
for _ in {1..180}; do
  if ! kill -0 "$pid"; then tail "$work/server.log"; exit 1; fi
  if curl -fs http://127.0.0.1:18475/health >/dev/null; then
    if [[ ${1:-} = batch ]]; then
      run_batch
    elif [[ ${1:-} = repository ]]; then
      python3 evaluations/ci/repository.py
    elif [[ ${1:-} = suite ]]; then
      python3 evaluations/ci/suite.py "$2"
    elif [[ ${1:-} = handoff ]]; then
      python3 evaluations/ci/handoffs.py "$2"
    else
      python3 evaluations/ci/live.py --engine cpu "$@"
    fi
    exit 0
  fi
  sleep 1
done
tail "$work/server.log"
exit 1
