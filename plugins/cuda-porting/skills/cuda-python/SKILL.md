---
name: cuda-python
description: Write or port Python-launched CUDA kernels using the installed CUDA Python API with correct scalar types, streams, buffers and toolkit compatibility.
---

> **Shì yīn yú shì, ér bèi shì yú shì** — 事因于世，而备适于事

Check the installed driver, Python bindings and device before choosing an API or memory path.

# CUDA Python kernel interoperability

Identify the actual Python/module path, CUDA Python package/API generation, toolkit/runtime/driver, GPU architecture and supported target. Do not assume current cuda.core packages or CUDA 12/13 wheels are available for an older Jetson stack. Preserve an established PyCUDA/Numba/CuPy/PyTorch path unless migration is part of the task.

For a supported cuda.core API, use its device, program/launch, stream and buffer abstractions where they cover the operation. When lower-level bindings return status tuples, check each relevant status. Match NumPy scalar widths and argument layout to the kernel signature; Python int/float is not a fixed C ABI type.

Maintain device context in each relevant thread, stream ordering and buffer lifetime through asynchronous completion. Sharing an array/pointer across libraries requires compatible device, strides/layout, ownership and stream synchronization. Avoid implicit host copies or synchronization when measuring an intended asynchronous path.

Read [API and interoperability notes](references/api-and-interoperability.md). Resolve NVRTC headers/libraries from the selected environment rather than hardcoded global CUDA paths. Test a bounded numerical case against a host/reference result and then the actual pipeline; a kernel compiling or importing the module is not an output/performance result.
