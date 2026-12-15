---
name: cpu-kernels
description: Implement or optimize CPU/SIMD kernels specifically within the Hugging Face kernel-builder/Kernel Hub ecosystem.
allowed-tools: Read, Grep, Glob, Bash
metadata:
  claude-disable-model-invocation: "false"
  claude-user-invocable: "true"
  claude-argument-hint: 'kernel type: rmsnorm, flash-attention, quantized-gemm, activation, reduction, optimize, benchmark'
---

> **Shì yīn yú shì, ér bèi shì yú shì** — 事因于世，而备适于事

Compare dispatch paths on the shapes, strides and alignments callers actually use.

# Hugging Face CPU/SIMD kernels

This workflow applies to a repository that deliberately uses Hugging Face kernel-builder/Kernel Hub integration. Confirm that build/runtime contract from the checkout before applying its ABI, registration or packaging requirements. Ordinary C++/CUDA projects retain their own build system, ABI and binding choices.

Choose the actual task:

- **Build/bindings/integration:** consult the corresponding sections of [the Hugging Face workflow](references/hugging-face-workflow.md), with the repository's kernel-builder version and generated owners.
- **Kernel correctness:** use the existing independent reference and representative supported shapes/dtypes; do not silently replace the numerical contract.
- **Performance experiment:** use a matched baseline and measured workload. Read the relevant pattern/profiling section; use the trial-management machinery when a multi-trial optimization campaign warrants it, not for every small kernel edit.

The detailed guide retains architecture, implementation and runtime examples. Locate and read the relevant heading rather than loading every example or assuming all listed hardware is available. General CPU profiling/codegen and embedded CUDA work can use their focused procedures without adopting this package ecosystem.
