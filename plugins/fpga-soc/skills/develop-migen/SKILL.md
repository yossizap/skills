---
name: develop-migen
description: Develop and verify Migen-generated RTL with explicit widths, clock domains, module registration and generated-source inspection.
---

> **Bù jī kuǐ bù, wú yǐ zhì qiān lǐ** — 不积跬步，无以至千里

Simulate one transaction before integrating the module into the larger design.

# Migen gateware development

Identify the installed Migen or LiteX fork and the owning generator, platform, target, parameters and maintained test/build entry point. Keep Migen APIs distinct from Amaranth/nMigen; similarity does not establish compatibility. Python executes elaboration, while Signal expressions describe hardware.

Use hardware expressions and `.eq()` assignments in combinational/synchronous statements; a Python `if` selects elaboration-time structure, while Migen `If` describes runtime hardware. Check widths and signedness through constants, arithmetic, slices, Cat and assignments. Explicitly decide truncation, extension, wrap and reset values. See [FHDL reference](https://m-labs.hk/migen/manual/fhdl.html).

Register submodules and clock domains so they are included in the fragment. Inspect generated Verilog and ports after generator changes. Reset insertion/renaming and domain naming affect the actual emitted circuit; verify the selected fork's API. Cross a single-bit level, pulse, coherent word or stream through a structure matched to its semantics and rate contract. Independent synchronizers do not make a multi-bit snapshot coherent.

Simulate the relevant block with a declared clock/reset schedule and independent expected values, including enable gaps and boundary cases. A Python import is not elaboration, and elaboration is not downstream HDL compilation. Use the maintained Migen simulator or a generated-RTL simulator as appropriate; [simulation reference](https://m-labs.hk/migen/manual/simulation.html) covers the native API.

For LiteX integration, preserve stream handshake/sidebands, bus acknowledgement/error contracts and the generated CSR map used by firmware/host tools. Regenerate matched Verilog, headers and CSR artifacts from the same inputs. Use the project's vendor/open synthesis backend and implementation reports for resource/timing claims. Record generator and dependency revisions with generated outputs.
