---
name: trace-yocto-build
description: Trace a Yocto or BitBake change through active layers, recipe selection, deployed files and image contents across BSP releases.
---

> **Wù yǒu běn mò, shì yǒu zhōng shǐ** — 物有本末，事有终始

Trace the output back to the task and metadata that produced it.

# Trace yocto build

## When to use

A recipe, provider, append or image change needs to be traced to its deployed result.

## Prerequisites

The repository build entry point, active release, MACHINE, layers and matching local manuals.

## Workflow

Identify the owning build environment, MACHINE, distro, layer revisions and image target from the repository's entry point. Co-located release trees and a successful native build do not identify the deployed provider.

For a source-only checkout, start at `build/conf/local.conf` and `bblayers.conf` or their project equivalents. Follow the selected machine and its includes to the provider, recipe revision and output filename. For a device tree, resolve the exact DTB to its source, then follow includes, overlays and boot-time overrides. A matching module family or connector name can lead to the wrong board. If selection is unresolved, state which input is missing before recommending a patch.

In an initialized environment, inspect active layers, recipe providers and matching appends with bitbake-layers. Inspect the selected recipe's effective variables with bitbake -e when overrides, SRCREV, file search paths or package splitting affect the result. Check the applied source or generated configuration when the change depends on patch order.

Build the smallest affected task or package. For a deployment claim, trace the installed file into its package and the image manifest or root filesystem. Follow the owning board procedure when runtime behavior is in scope. Keep the selected recipe, machine and evidence paths with the finding so another engineer can distinguish parallel builds.

For a failing task use bitbake-debug and the matching Kirkstone or Scarthgap debugging manual source. For a provider or image-content claim continue through the selected recipe and deployed artifact.

For general Yocto work start with the full manuals belonging to the active checkout. In a Poky release tree, search documentation/ for recipes, classes, variables, QA, kernel, SDK and migration guidance and bitbake/doc/ for task execution and metadata syntax. Read the owning layer's README, recipe or class for local behavior. A meta-poky or meta-oe layer directory alone need not contain the manual. In a split checkout locate yocto-docs/documentation and bitbake/doc at the matching release. See the verified paths and release routing.

## Expected output

Record selected providers/appends, effective variables, affected package and image evidence, and target evidence when applicable.

## Limitations

A package build alone leaves image inclusion and board runtime behavior unverified.

## References

Read [sources and offline references](references/sources.md) for the applicable architecture, standard or API.
