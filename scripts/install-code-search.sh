#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Install optional search commands without touching a project's toolchain.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
mode=${1:-install}
store=${CODE_SEARCH_STORE:-$root/.local/code-search-tools}
bin=$HOME/.local/bin

case "$mode" in
  install|offline) ;;
  *) echo 'Usage: install-code-search.sh [install|offline]' >&2; exit 2 ;;
esac
if [[ $(uname -sm) != 'Linux x86_64' ]]; then
  echo 'The pinned search bundle requires Linux x86_64. Portable skills remain usable.' >&2
  exit 1
fi
if ! node -e 'const [major, minor] = process.versions.node.split(".").map(Number);
  process.exit(major > 22 || (major === 22 && minor >= 13) ? 0 : 1)'; then
  echo 'Use Node 22.13 or newer for the SCIP indexers.' >&2
  exit 1
fi

# Reuse existing binaries without rebuilding Zoekt or contacting registries.
if [[ "$mode" == install ]] && ! bash "$root/scripts/stage-code-search.sh" check >/dev/null 2>&1; then
  bash "$root/scripts/stage-code-search.sh" install
else
  bash "$root/scripts/stage-code-search.sh" offline
fi
store=$(realpath "$store")
cg=$store/codegraph-1.6.7
if [[ ! -x "$cg/bin/codegraph" ]]; then
  if [[ "$mode" == offline ]]; then
    echo "Missing offline CodeGraph at $cg" >&2
    exit 1
  fi
  conda=${CONDA_EXE:-conda}
  if command -v "$conda" >/dev/null && "$conda" create --override-channels \
      -c "${CODEGRAPH_CHANNEL:-conda-forge}" -p "$cg" -y codegraph=1.6.7; then
    echo 'Installed CodeGraph from Conda'
  else
    archive=$store/downloads/codegraph-linux-x64-1.6.7.tar.gz
    mkdir -p "$store/downloads"
    if [[ ! -f "$archive" ]]; then
      curl -fsSL --retry 3 https://github.com/colbymchenry/codegraph/releases/download/v1.6.7/codegraph-linux-x64.tar.gz -o "$archive.tmp"
      mv "$archive.tmp" "$archive"
    fi
    echo "55910bef8053997c5ffd0224e87d6543a498f0ad7ac320458fb33df662217a16  $archive" | sha256sum --check
    mkdir -p "$cg"
    tar -xzf "$archive" --strip-components=1 -C "$cg"
  fi
fi
mkdir -p "$bin"
# Use a private launcher so the Conda runtime does not replace the shell's Node.
{
  echo '#!/usr/bin/env bash'
  # shellcheck disable=SC2016  # Expand PATH and arguments when the launcher runs.
  printf 'export CODEGRAPH_TELEMETRY=0\nexport PATH=%q:"$PATH"\nexec %q "$@"\n' "$cg/bin" "$cg/bin/codegraph"
} > "$store/bin/codegraph"
chmod +x "$store/bin/codegraph"
"$store/bin/codegraph" --version

link_command() {
  local target="$1" dest="$bin/${1##*/}"
  if [[ ! -x "$target" ]]; then echo "Missing executable: $target" >&2; exit 1; fi
  if [[ -e "$dest" || -L "$dest" ]]; then
    if [[ ! "$dest" -ef "$target" ]]; then echo "Preserving existing $dest" >&2; fi
    return
  fi
  ln -s "$target" "$dest"
}
for name in zoekt zoekt-git-index scip codegraph; do link_command "$store/bin/$name"; done
for name in scip-python scip-typescript; do link_command "$store/node/node_modules/.bin/$name"; done
if "$store/bin/scip-clang" --version >/dev/null 2>&1; then
  link_command "$store/bin/scip-clang"
else
  echo "Use the scip-clang Docker instructions in $root/docs/code-search-tools.md" >&2
fi
