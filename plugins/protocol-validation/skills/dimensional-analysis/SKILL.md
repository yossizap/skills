---
name: dimensional-analysis
description: Check a scoped numerical path for unit, fixed-point scale, time-base and quantity-conversion mistakes in DSP, RF or protocol code.
---

> **Míng bù zhèng, zé yán bù shùn** — 名不正，则言不顺

Name each quantity and its unit before combining terms.

# Units and scale analysis

Choose the expression or producer/consumer path relevant to the bug/change. Identify each value's physical/semantic unit, stored representation, scale and valid range from actual definitions. Keep unknown dimensions explicit instead of guessing them into a proof.

Trace conversions across APIs and serialization: bytes versus elements/samples, words versus octets, Hz versus radians/sample, seconds versus ticks, epoch and clock domain, linear amplitude/power versus dB, and fixed-point integer versus represented value. Equal storage types do not establish equal units; dimensionless ratios can still carry distinct normalization conventions.

Check dimensional algebra and the actual evaluation order, intermediate widths, signedness, rounding and saturation/wrap. Units can agree while integer arithmetic overflows or loses meaningful precision. Use an independent calculable vector at the relevant conversion boundary.

Read [DSP and timing unit checks](references/dsp-and-timing-units.md) when scaling crosses a module or frame boundary. Report concrete mismatches with trigger/consequence and uncertainty. Add comments or unit types only when they clarify the changed contract or are requested; no whole-repository annotation, inferred vocabulary or mandatory audit artifact is introduced.
