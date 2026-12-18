#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
set -euo pipefail
work=$(mktemp -d)
trap 'if [[ -n ${pid:-} ]]; then kill "$pid" 2>/dev/null || :; fi; rm -rf "$work"' EXIT
fetch() {
  curl -fsSL --retry 3 "$1" -o "$work/$2"
  echo "$3  $work/$2" | sha256sum --check >&2
}
fetch https://github.com/ggml-org/llama.cpp/releases/download/b13435/llama-b13435-bin-ubuntu-x64.tar.gz llama.tgz 019514439e3397a7c83686c3529132bfe75787e6fd9893214a1416b84763f045
fetch https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF/resolve/7dabda4d13d513e3e842b20f0d435c732f172cbe/qwen2.5-3b-instruct-q4_k_m.gguf model.gguf 626b4a6678b86442240e33df819e00132d3ba7dddfe1cdc4fbb18e0a9615c62d
tar -xzf "$work/llama.tgz" -C "$work"
server=$(find "$work" -name llama-server -type f -print -quit)
export LD_LIBRARY_PATH="$(dirname "$server")"
"$server" -m "$work/model.gguf" -t 4 -ngl 0 -np 1 -c 16384 --host 127.0.0.1 --port 18475 >"$work/server.log" 2>&1 &
pid=$!
for _ in {1..60}; do
  if ! kill -0 "$pid"; then tail "$work/server.log"; exit 1; fi
  if curl -fs http://127.0.0.1:18475/health >/dev/null; then
    if [[ ${1:-} = repository ]]; then
      python3 evaluations/ci/repository.py
    else
      python3 evaluations/ci/live.py --engine cpu "$@"
    fi
    exit 0
  fi
  sleep 1
done
tail "$work/server.log"
exit 1
