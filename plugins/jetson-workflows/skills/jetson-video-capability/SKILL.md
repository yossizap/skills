---
name: jetson-video-capability
description: Reconcile Jetson codec format support from the selected live API, matching sample operation and exact product/version documentation.
---

> **Shí shì qiú shì** — 实事求是

Check the requested codec, profile, format and resolution on the installed stack.

# Jetson codec capabilities

Use the setup workflow's target/software identity or establish those facts directly from the maintained environment. Resolve codec/profile, bit depth, chroma, dimensions, rate, requested operation and GPU ordinal. Query only the scope needed by the question.

Keep three evidence types separate: reported API fields, successful operation with a matching sample/input, and documented support for the exact product/software. An API enum or advertised codec does not prove every tuple is usable. Missing bindings, unsupported queries or permission gaps remain unknown.

Use native/Python APIs actually provided by the selected SDK. For an older Multimedia API or GStreamer/FFmpeg route, consult that installed source/plugin and matching vendor docs rather than inventing Video Codec SDK/PyNvVideoCodec parity. Preserve query/sample parameters and full tuple results.

See [capability evidence](references/capability-evidence.md). Objective quality questions can route to a measured PSNR/SSIM workflow when suitable; they do not force an unrelated capability gate or fresh permission question. Report exact supported, failed and untested tuples with their evidence.
