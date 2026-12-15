# Buffer and output checks

Distinguish compressed packets from decoded frames and honor the selected API's drain/end-of-stream behavior. Surface format, pitch/stride, bit depth and chroma subsampling determine actual allocation and view layout. A tightly packed host-array assumption can corrupt a pitched device surface.

Keep decoder/encoder/shared memory alive until the consumer has completed. Match device/context and stream/event/fence semantics across CUDA, codec and array libraries; using the same pointer does not establish correct asynchronous ordering. State host/device copies when claiming zero-copy or latency improvements.

Check emitted packet/frame counts, timing/order, output dimensions/format and independent decode. For pixel comparisons align reference frames, crop/scale and color range/matrix consistently. A valid container or encoder return does not establish numerical fidelity or objective quality. Preserve partial-output and failed-frame accounting.
