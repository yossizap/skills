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
fetch https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/9217f5db79a29953eb74d5343926648285ec7e67/qwen2.5-0.5b-instruct-q4_k_m.gguf model.gguf 74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
tar -xzf "$work/llama.tgz" -C "$work"
server=$(find "$work" -name llama-server -type f -print -quit)
export LD_LIBRARY_PATH="$(dirname "$server")"
"$server" -m "$work/model.gguf" -t 4 -ngl 0 -np 1 -c 8192 --host 127.0.0.1 --port 18475 >"$work/server.log" 2>&1 &
pid=$!
for _ in {1..60}; do
  if ! kill -0 "$pid"; then tail "$work/server.log"; exit 1; fi
  if curl -fs http://127.0.0.1:18475/health >/dev/null; then
    python3 evaluations/ci/live.py --engine cpu "$@"
    exit 0
  fi
  sleep 1
done
tail "$work/server.log"
exit 1
