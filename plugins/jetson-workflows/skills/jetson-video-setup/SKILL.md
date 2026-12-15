---
name: jetson-video-setup
description: Establish the actual Jetson codec software surface, versions, sample provenance and build/runtime readiness using staged local assets.
---

> **Zhī suǒ xiān hòu, zé jìn dào yǐ** — 知所先后，则近道矣

Verify the board, installed plugins and supported formats before assembling a pipeline.

# Jetson codec readiness

Identify Jetson model, L4T/JetPack, driver/CUDA versions and requested GPU/codec path. Resolve which implementation is actually in use: the installed Jetson Multimedia API, Video Codec SDK, PyNvVideoCodec, GStreamer/FFmpeg integration or a project wrapper. Do not assume a newer SDK package or Python binding exists on an older Jetson.

Record executable/interpreter/module path, package/source revision, sample ownership and build dependencies. Use explicit user-provided local SDK/source paths or package metadata. A staged source build can be valid without Debian package ownership when its origin/configuration is recorded. Imported module presence is not encode/decode operation proof.

Choose the matching maintained sample/build pipeline, input format and supported options. Missing dependencies are not codec unsupported. Installation/build changes use the requested setup scope and offline assets; do not fetch packages by default or insist on authenticating unrelated online services.

Return target, selected surface/version, source roots, ready/installed/unavailable facts and the exact next bounded command. See [surface and version notes](references/surface-and-version.md). This readiness result feeds capability, recipe, pipeline and benchmark skills in this bundle.
