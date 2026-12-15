# Codec recipe and comparison

Retain input bytes or stable media identity, container/elementary format, pixel layout, dimensions/stride, chroma/bit depth, frame count/rate, codec/profile, rate control, preset/quality controls, memory surface and concurrency. Separate user requirements, selected defaults and unsupported projections.

Native, Python and legacy Multimedia API options can differ in semantics as well as spelling. An option that cannot be represented is a limitation, not a reason to silently choose another codec/surface or bypass a requested constraint. Plan-only work can return a concise recipe; persist a machine-readable artifact when reproducibility or downstream execution benefits.

A measured comparison changes only intended factors and preserves useful output correctness. Different input resolution, rate control, reference format or transfer path makes it another experiment. Label documentation-derived estimates and synthetic-fixture tests with their actual scope.
