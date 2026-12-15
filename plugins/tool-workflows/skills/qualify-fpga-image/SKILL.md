---
name: qualify-fpga-image
description: Qualify an FPGA image on hardware by tracing artifact identity through programming, restart, active-image verification and focused functional checks.
---

> **Shèn zhōng rú shǐ, zé wú bài shì** — 慎终如始，则无败事

Verify the identity and behavior of the image that actually loaded.

# Qualify an FPGA image

Use the owning project's programming and recovery procedures. Identify the actual target, board revision, FPGA part, selected artifact hash and build evidence. Check the relevant routed timing result and any documented waiver before deployment. Resolve whether the operation changes volatile configuration, persistent boot storage or both, and how that target activates the selected image.

Keep the same target selector throughout discovery, programming and verification. Preserve loader output and exit status. A reset acknowledgement may establish only that a reset command was sent. After restart, rediscover the target with a bounded timeout and probe its live identity. A successful persistent write may leave the old configuration running until a restart.

Verify the active image through an image-specific identifier, register or capability when available. A generic FPGA version shared by multiple builds cannot distinguish them. When the hardware exposes no trustworthy identity, describe the remaining uncertainty and use a discriminating functional test.

Exercise the changed behavior with an observable oracle. Separate control-register acceptance, transport activity and actual output behavior. For sampled data, inspect metadata, sample counts and sample contents before interpreting spectra or aggregate results. A nominal status accompanying an empty or zero-filled capture needs investigation. Use relevant idle, active and stopped states to distinguish output from fixture or background effects.

Follow the established fixture configuration, operating limits and cleanup procedure. For RF work, resolve connectors, routing and attenuation before transmission and use bounded operation. Stop generated output during cleanup, including failed tests.

Record target identity, persistent and active-image evidence, artifact hash, fixture, commands, raw logs and functional results. State which build, programming, activation and behavioral stages passed and what remains unverified.
