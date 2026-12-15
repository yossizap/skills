# Select the installed codec surface

Record Jetson model/SoC, L4T/JetPack, driver/CUDA and actual package or staged source provenance. Newer Video Codec SDK samples and PyNvVideoCodec APIs are not aliases for every legacy Jetson Multimedia API or GStreamer/FFmpeg route.

Use package/source metadata and the selected executable/interpreter/module path. A package-owned SDK root is useful evidence; a pinned local vendor source/sample tree is also usable when its origin and changes are recorded. Build dependencies must match that path. Avoid broad filesystem searches or substituting another interpreter merely to find an import that works.

Distinguish absent, installed, buildable and operation-ready. A capability query is not an encode/decode smoke test. For an offline setup, stage the exact package, headers, build tools, matching runtime and media; report unavailable prerequisites rather than downloading a newer stack automatically.
