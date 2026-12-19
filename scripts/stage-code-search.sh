#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Stage the optional open-source Zoekt and SCIP CLIs without system installs.
set -euo pipefail
repo=$(cd "$(dirname "$0")/.." && pwd)
link=$repo/.local/code-search-tools
store=${CODE_SEARCH_STORE:-$link}
mode=${1:-check}
if [[ $store != /* ]]; then
  echo "CODE_SEARCH_STORE must be an absolute path" >&2
  exit 2
fi
mkdir -p "$repo/.local"
if [[ $store != "$link" ]]; then
  mkdir -p "$store"
  if [[ ! -e "$link" && ! -L "$link" ]]; then ln -s "$store" "$link"; fi
  if [[ $(readlink -f "$link") != $(readlink -f "$store") ]]; then
    echo "Tool link points to another store: $link" >&2
    exit 1
  fi
fi
mkdir -p "$store"/{bin,cache,downloads,indexes,licenses,node,src}
fetch() {
  local url=$1 path=$2 expected=$3 got
  if [[ -f $path ]]; then
    got=$(sha256sum "$path" | cut -d' ' -f1)
    if [[ $got == "$expected" ]]; then return; fi
    echo "Checksum mismatch for existing $path" >&2
    exit 1
  fi
  curl -fsSL --retry 3 "$url" -o "$path.tmp"
  got=$(sha256sum "$path.tmp" | cut -d' ' -f1)
  if [[ $got != "$expected" ]]; then
    rm -f "$path.tmp"
    echo "Checksum mismatch for $url" >&2
    exit 1
  fi
  mv "$path.tmp" "$path"
}
check() {
  "$store/bin/zoekt-git-index" -help >/dev/null 2>&1
  "$store/bin/zoekt" -help >/dev/null 2>&1
  "$store/bin/scip" --version
  if ! "$store/bin/scip-clang" --version; then
    echo "scip-clang is staged but needs GLIBC 2.38+ on this host (or a compatible offline container)" >&2
  fi
  echo "53921e32f4ac7f9aa2f333769fb8b3f694a1a4f7228a4ff0f92c4ce9019b55a2  $store/bin/scip-clang" | sha256sum --check
  "$store/node/node_modules/.bin/scip-python" --version
  "$store/node/node_modules/.bin/scip-typescript" --version
  echo "Optional CLIs present under $link"
}
case "$mode" in
  check|offline)
    check
    ;;
  install)
    fetch https://go.dev/dl/go1.27.5.linux-amd64.tar.gz \
      "$store/downloads/go1.27.5.linux-amd64.tar.gz" \
      174b28eaedab04ef98bf14ee72d24122d14f66fcde618c76028b61d9f88fff91
    if [[ ! -x "$store/go/bin/go" ]]; then
      tar -xzf "$store/downloads/go1.27.5.linux-amd64.tar.gz" -C "$store"
    fi
    if [[ ! -d "$store/src/zoekt/.git" ]]; then
      git clone --filter=blob:none https://github.com/sourcegraph/zoekt.git "$store/src/zoekt"
    fi
    if [[ $(git -C "$store/src/zoekt" rev-parse HEAD) != 273b279f1963225e474de2225f1867f2d3d45393 ]]; then
      git -C "$store/src/zoekt" fetch origin 273b279f1963225e474de2225f1867f2d3d45393
      git -C "$store/src/zoekt" checkout --detach 273b279f1963225e474de2225f1867f2d3d45393
    fi
    mkdir -p "$store/cache/go-tmp"
    export GOCACHE=$store/cache/go-build GOMODCACHE=$store/cache/go-mod GOTMPDIR=$store/cache/go-tmp GOTOOLCHAIN=local
    (cd "$store/src/zoekt" && "$store/go/bin/go" build -o "$store/bin/zoekt-git-index" ./cmd/zoekt-git-index && "$store/go/bin/go" build -o "$store/bin/zoekt" ./cmd/zoekt)
    fetch https://github.com/scip-code/scip/releases/download/v0.10.0/scip-linux-amd64.tar.gz \
      "$store/downloads/scip-linux-amd64-v0.10.0.tar.gz" \
      eeb28ebbff443c01609fb1691809958f3f0c7a8651af689a5bc8560061cd8ab0
    tar -xzf "$store/downloads/scip-linux-amd64-v0.10.0.tar.gz" -C "$store/bin" scip
    chmod +x "$store/bin/scip"
    tar -xOzf "$store/downloads/scip-linux-amd64-v0.10.0.tar.gz" LICENSE > "$store/licenses/scip-LICENSE"
    fetch https://github.com/sourcegraph/scip-clang/releases/download/v0.4.3/scip-clang-x86_64-linux \
      "$store/bin/scip-clang" \
      53921e32f4ac7f9aa2f333769fb8b3f694a1a4f7228a4ff0f92c4ce9019b55a2
    chmod +x "$store/bin/scip-clang"
    fetch https://raw.githubusercontent.com/sourcegraph/scip-clang/v0.4.3/LICENSE \
      "$store/licenses/scip-clang-LICENSE" \
      96b8b909d18f94921214e3995e4c12483826b12ca64dd93fc710b87e1bc5a08a
    cp "$store/src/zoekt/LICENSE" "$store/licenses/zoekt-LICENSE"
    cp "$repo/scripts/code-search-node/package.json" "$repo/scripts/code-search-node/package-lock.json" "$store/node/"
    npm_config_cache=$store/cache/npm npm ci --prefix "$store/node" --no-audit --no-fund
    cp "$store/node/node_modules/@sourcegraph/scip-python/LICENSE.txt" "$store/licenses/scip-python-LICENSE"
    cp "$store/node/node_modules/@sourcegraph/scip-typescript/LICENSE" "$store/licenses/scip-typescript-LICENSE"
    check
    ;;
  *) echo "Usage: $0 {install|check|offline}" >&2; exit 2 ;;
esac
