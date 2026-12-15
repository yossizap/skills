# Codec capability evidence

Capture the tuple: product/software release, GPU, encode/decode operation, codec/profile, bit depth/chroma, dimensions and relevant rate/format constraints. Preserve raw API fields and exact sample source/flags. Enum availability and one successful format do not prove support for a broader cross-product.

Documented maxima, queried capabilities and measured operations can disagree because the application surface, driver/runtime or format differs. Resolve that mismatch with matching versions instead of promoting one result to universal support. A modern native report tool may not exist on the selected older stack.

For a candidate format, a bounded real operation and independent output inspection establish their exercised scope. Keep untested, failed and not-queryable states distinct. For quality-only analysis use aligned source/output frames; no additional native SDK capability gate is necessary when that is outside the task.
