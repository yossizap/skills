# CUDA Python compatibility and interop

Identify installed package/module/API generation before selecting Program, launch, Buffer, Stream or lower-level binding signatures. Package extras and supported toolkit/driver/Python combinations vary; a current cuda-core installation recipe is not a universal Jetson recipe.

Pass fixed-width scalar values matching the kernel C signature and inspect array dtype, shape, contiguity/strides, pointer ownership and device. A host scalar's Python type does not determine the device ABI. For lower-level status-returning APIs check errors before using returned handles/data.

Use the correct current device/context in each thread. Keep shared buffers alive, respect producer/consumer stream ordering and wait at the point required for host inspection or reuse. DLPack/array interoperability does not by itself synchronize arbitrary streams. Read the actual library's ownership/stream contract.

Resolve NVRTC include/library locations from the chosen environment. Test a known small numerical vector before optimizing launches, graph capture or copies, and synchronize only at the intended measurement boundary. A compile/import pass is not a numerical or throughput result.
