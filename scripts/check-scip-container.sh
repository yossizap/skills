#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Exercise compiler discovery, headers and a definition crossing translation units.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
tools=$(realpath "$root/.local/code-search-tools/bin")
image=${SCIP_IMAGE:-skills-scip:0.4.3}
work=$(mktemp -d)
trap 'rm -r -- "$work"' EXIT
mkdir "$work/src" "$work/out"
cat > "$work/src/CMakeLists.txt" <<'CMAKE'
cmake_minimum_required(VERSION 3.16)
project(check_index LANGUAGES CXX)
add_executable(probe caller.cpp owner.cpp)
CMAKE
echo 'int sample_count();' > "$work/src/owner.hpp"
cat > "$work/src/owner.cpp" <<'CPP'
#include "owner.hpp"
#include <array>
int sample_count() { return std::array<int, 3>{}.size(); }
CPP
cat > "$work/src/caller.cpp" <<'CPP'
#include "owner.hpp"
int main() { return sample_count() == 3 ? 0 : 1; }
CPP
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges \
    --user "$(id -u):$(id -g)" -e HOME=/tmp \
    -v "$tools:/tools:ro" -v "$work/src:/src:ro" -v "$work/out:/out" \
    "$image" sh -ec '
    cmake -S /src -B /out/build -G Ninja -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
    cmake --build /out/build
    /out/build/probe
    scip-clang --compdb-path /out/build/compile_commands.json --index-output-path /out/index.scip --jobs 1
'
query() {
    python3 "$root/skills/build-project-index/scripts/query_scip.py" \
        "$work/out/index.scip" --scip "$tools/scip" "$@"
}
symbol=$(query --contains sample_count)
query --symbol "$symbol" | tee "$work/hits"
grep -q '^owner.cpp:3 definition ' "$work/hits"
grep -q '^caller.cpp:2 reference ' "$work/hits"
