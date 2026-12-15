---
name: jetson-video-pipeline
description: Run and validate a selected Jetson video encode/decode or transcode pipeline with correct buffer lifetime, synchronization and output checks.
---

> **Wù yǒu běn mò, shì yǒu zhōng shǐ** — 物有本末，事有终始

Follow one frame through the pipeline before blaming a stage.

# Execute a Jetson codec pipeline

Resolve setup/capability evidence and the selected recipe for the actual target/runtime. Use the owner's sample or pipeline with explicit input/output formats and bounded duration/frame count. Keep source/sample/module identity and actual flags with the result.

Trace compressed packet versus decoded-frame boundaries, dimensions/stride/pitch, chroma layout, memory ownership and asynchronous completion. A device pointer or shared surface does not imply zero-copy correctness. Keep producer buffers alive until consumers complete and use the required stream/event/fence synchronization before reuse.

Validate useful output independently: frame/packet counts, decode success, dimensions/format, timestamps/ordering and requested pixel/content behavior. For PSNR/SSIM compare aligned frames with declared color range, scaling and reference; do not claim objective quality merely from a valid container or successful encoder return.

Read [buffer and output checks](references/buffer-and-output.md). Separate operation success, numerical/content fidelity and performance. Clean up only owned processes/buffers and report partial output or target/resource errors. No fixed terminal refusal blocks a quality-only task that fits the requested work.
