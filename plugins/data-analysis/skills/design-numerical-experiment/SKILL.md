---
name: design-numerical-experiment
description: Design a reproducible correctness experiment for a DSP or numerical implementation, including an independent oracle, error bounds, and boundary cases.
---

> **Fán shì yù zé lì, bù yù zé fèi** — 凡事豫则立，不豫则废

Choose a reference, error metric and tolerances before seeing the result. Include a case near zero.

# Design a numerical experiment

Use this when a calculation, DSP stage, or optimized numerical path needs a defensible correctness test. Produce a runnable test plan or implement the tests when requested. This skill owns numerical correctness design; `statistical-analysis` owns inference from collected measurements, and `run-reproducible-benchmark` owns a performance campaign.

## State the contract

Record the mathematical operation, input and output units, valid ranges, precision and rounding mode, stream ordering, state reset behavior, and the actual supported shapes or block sizes. Specify the decision: exact equality, bounded numerical error, or an application-level quality measure. Do not invent a tolerance from a convenient passing result.

Choose an oracle independent of the implementation: an analytic case, standard test vector, separately written simple algorithm, or higher-precision computation. If the oracle has its own approximations, quantify them. For fixed-point paths, state scaling, saturation, wraparound, and tie-breaking explicitly. Check output count, layout, timestamps or sample positions, and type before comparing values.

## Build discriminating cases

Select a small matrix that exercises each mechanism claimed by the implementation: zero and impulse, constant and alternating signals, single tone or known spectrum, seeded broadband input, near-zero and near-full-scale amplitudes, mixed signs and cancellation, odd and boundary block lengths, alignment/stride variants, and consecutive blocks with state retained and reset. Include clipping, NaN/Inf, underflow, or malformed input only where the contract defines their behavior. For a streaming filter or codec, compare both transient and steady state and check behavior across a block boundary; a single isolated block cannot establish streaming correctness.

Derive bounds from quantization steps, accumulated roundoff, reference error, or the application's stated tolerance. Use absolute error near zero, relative error where the denominator is meaningful, and domain measures such as phase, RMS, EVM, SNR, or spectral leakage when they reveal the failure mode. Give the statistic, aggregation window, units, and pass threshold. Inspect worst-case location and error distribution, not just an average. Where outputs are stochastic, fix seeds or compare distributions over independent runs using an explicit acceptance rule.

## Execute and report

Save the input generator, seed, oracle version, implementation revision, compiler/runtime settings, platform, and raw outputs or a reproducible digest. First run a known-good case and a deliberate fault or perturbed expected output to prove the assertion fails. Then run the planned matrix. Report each case's observed value and limit, plus gaps and why they remain. A passing finite matrix establishes the stated cases and bounds, not correctness for every possible input.
