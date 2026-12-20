# SPDX-License-Identifier: Apache-2.0
# Linux amd64 host toolchain for the separately staged scip-clang binary.
FROM debian:trixie-slim@sha256:353279db7fe205451ab3aaf24621c31ce51c344b72fc8a1e9e8003dc03833747
RUN apt-get update && apt-get install -y --no-install-recommends \
    clang g++ cmake ninja-build && apt-get clean && rm -r /var/lib/apt/lists/*
ENV CC=clang CXX=clang++ PATH="/tools:${PATH}"
WORKDIR /src
