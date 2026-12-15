---
license: CC-BY-4.0 AND Apache-2.0
name: nsight-port-cpu-to-gpu
description: Plan and measure an application-level CPU-to-GPU port using the selected CUDA, Kokkos or directive-based build; standalone kernel work uses a narrower workflow.
metadata:
  author: Ben Ryan <beryan@nvidia.com>
  contributors:
  - David Appelhans <dappelhans@nvidia.com>
  - Yifei Wu <yifwu@nvidia.com>
  - Pranay Reddy Kommera <pkommera@nvidia.com>
  version: 6.0.0
  tags:
  - gpu
  - hpc
  - porting
  - nsight-systems
  - nsys
  - nvtx
  - openacc
  - openmp
  - cuda
  - kokkos
  languages:
  - fortran
  - cpp
  - cuda
  domain: devtools
compatibility: Requires a GPU, git, nsys CLI, and flavor-appropriate toolchain (e.g. nvfortran for Fortran OpenACC targets, nvc++/nvcc for CUDA).
---

> **Shì yīn yú shì, ér bèi shì yú shì** — 事因于世，而备适于事

Use the measured workload and transfer costs to decide what belongs on the GPU.

# Application-level CPU-to-GPU porting

Use this workflow for an actual application-level port, not a generic CUDA question or a small already-ported kernel edit. Establish the current workload, selected source/target language, GPU/toolchain, numerical acceptance contract and measured objective from the existing brief and repository.

Reuse supplied answers and the maintained build/test/benchmark entry points. Ask only for consequential missing decisions. An interview, `.nsight-ai-port/` hierarchy, git commit, token log or approval after each step is not a prerequisite to a useful port.

## Choose the relevant technical path

- **Target/build support:** inspect the selected `flavors/{language}/{framework}/manifest.json`. A stub pack does not establish implemented support. Read only that pack's relevant translation/build guidance.
- **Find a worthwhile target:** use an available representative Nsight Systems trace or collect one within the task scope. Preserve end-to-end transfers, launch/synchronization cost and the actual workload.
- **Implement a selected slice:** keep a working baseline and an independent numerical reference. Use task-appropriate tolerances, dtypes and supported inputs; example WMAD thresholds are not universal application requirements.
- **Assess:** compare correctness and matched end-to-end cost. A faster kernel can still make the application slower. Continue bounded authorized work when evidence supports another step; ask when an actual scope/budget decision is missing.

The [detailed managed porting workflow](references/application-port-workflow.md) retains flavor, language-transition, state-schema and multi-round examples. Adopt its automation conventions only when the user/project chooses that managed campaign. Technical guides do not independently authorize commits, persistent journaling, new environments or repeated approval gates. Follow the owning project's conventions for ordinary porting work.
