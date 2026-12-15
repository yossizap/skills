---
name: package-offline-tool
description: Package a Python, Node.js, or native command-line tool for installation and execution without network access on specified target machines. Use for wheelhouses, staged dependencies, and x86/ARM release bundles; use mcp-builder for MCP tool behavior.
---

> **Bīng mǎ wèi dòng, liáng cǎo xiān xíng** — 兵马未动，粮草先行

Test the staged package in a fresh environment with no network or warm dependency cache.

# Package an offline tool

## Fix the target contract

Identify the executable and its entry point, supported OS and architecture, runtime versions, ABI and libc, required assets, external commands, licenses, and the actual install location. Record the target's Python tags or Node runtime and distinguish x86 from ARM builds. Start from the project's lockfile and maintained build command. Keep credentials, caches, host paths, and development-only files out of the release. An offline bundle still depends on any runtime or system library it does not carry.

## Stage by ecosystem

- **Python:** Build project wheels where needed and collect every pinned transitive distribution into a wheelhouse for each target interpreter and platform. Use `pip download` or the project's build process with explicit target tags when cross-staging. Prefer wheels for the target over source archives that would require an offline compiler. Validate installation in a fresh environment with `python -m pip install --no-index --find-links <wheelhouse> -r <locked-requirements>` and run the installed entry point. A wheelhouse for the build host does not prove target compatibility.
- **Node.js:** Preserve the lockfile and a matching Node/npm version. Stage production dependencies with the repository's supported install command, then package the built entry point, required assets, and the resulting dependency tree or a complete verified package cache. Test `npm ci --offline --omit=dev` only when the cache is part of the deliverable and complete. Native Node addons require a build for each target architecture and ABI.
- **Native:** Produce separate x86 and ARM artifacts for each supported OS/libc combination. Inspect architecture and dynamic-library dependencies on the actual binary. Bundle permitted libraries or state target prerequisites explicitly. Do not label a cross-compiled binary as working until it launches on the target or a representative compatible runtime.

Use one manifest per release: source revision, dirty state, lockfile/toolchain versions, target tuple, file hashes, licenses/notices, commands used, and known external prerequisites. Record which files are generated and which are authoritative inputs.

## Prove the offline path

Test in a clean target-like environment with network disabled, empty package caches, and no source checkout or developer tools unless listed as prerequisites. Install from only the bundle, run `--help` or equivalent, then run a small representative operation and an invalid-input path. Capture exit status, outputs, dynamic dependency checks, and target identity. A successful archive build proves packaging only; a host smoke test proves only that host.

For an MCP server, first use `mcp-builder` for schemas, lifecycle, and client checks. An [MCPB bundle](https://github.com/modelcontextprotocol/mcpb) is an optional distribution format when a target host supports it. Check the current [manifest](https://github.com/modelcontextprotocol/mcpb/blob/main/MANIFEST.md) and [CLI](https://github.com/modelcontextprotocol/mcpb/blob/main/CLI.md) specifications before using it, then test installation and a bounded call in that host. A valid `.mcpb` archive alone does not establish compatibility with every MCP client.

Report the bundle paths and hashes, exact supported targets, clean offline results, and untested targets. Keep the release reproducible from checked-in inputs; do not download large dependency sets or install into a user's environment merely to draft this plan.
