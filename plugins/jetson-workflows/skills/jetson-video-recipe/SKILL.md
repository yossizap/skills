---
name: jetson-video-recipe
description: Specify a reproducible Jetson codec operation or comparison with explicit format, surface, buffer and control mappings.
---

> **Wù yǒu běn mò, shì yǒu zhōng shǐ** — 物有本末，事有终始

Follow a working pipeline from source to sink before adapting it.

# Specify a codec recipe

Capture the requested input/media identity, encode/decode/transcode path, codec/profile, dimensions, frame/pixel layout, bit depth, chroma, rate control, buffer surface, GPU and output/quality requirements. Separate required values from defaults and unresolved options.

Map those choices onto the actual installed native/Python/Multimedia API or project pipeline. A flag accepted by one SDK is not automatically available or equivalent in another. Record losses or unsupported mappings explicitly. Planning can use local documentation without probing hardware or always writing a canonical JSON artifact.

For a repeatable execution/comparison, retain the resolved recipe alongside source/tool/media identities and relevant commands. Hold non-compared controls fixed. Reuse supplied representative media or explicitly chosen synthetic fixtures; label their scope. No media means no measured video-throughput claim.

Read [recipe and comparison notes](references/recipe-and-comparison.md). Pass the same resolved intent into pipeline/benchmark work; a later substitution that changes format, rate control or surface needs a revised comparison rather than an invisible default.
