# Protocol Validation

Wire formats, sample continuity, units, standards and scoped formal requirements.

## When to use

A decoder, numerical boundary or conformance claim needs exact source and contract evidence.

## Skills

| Skill | Use for |
|---|---|
| [implement-wire-format](skills/implement-wire-format/SKILL.md) | Implement or review a protocol decoder, framed stream or reassembly change where field interpretation depends on a specification and surrounding stream state. |
| [validate-sampled-stream](skills/validate-sampled-stream/SKILL.md) | Validate sample and metadata continuity, framing, units and sequence across a generator, transport, decoder or consumer. |
| [validate-standard](skills/validate-standard/SKILL.md) | Assess an implementation, measurement or test vector against a specified IEEE, IETF RFC, ITU or comparable normative requirement. |
| [validate-formal-property](skills/validate-formal-property/SKILL.md) | Establish a scoped formal property, choose a checker, and review proof, bounded search or counterexample evidence for an engineering change. |
| [research-technical-authority](skills/research-technical-authority/SKILL.md) | Resolve engineering questions against exact standards, vendor manuals, pinned upstream code, or independent reference data. |
| [vita49-difi](skills/vita49-difi/SKILL.md) | Implement and verify VITA 49.2 (VRT) and DIFI packet processing - header field layout, packet types, timestamps, class IDs, radix-20 frequencies, interoperability methodology. |
| [dvb-gse](skills/dvb-gse/SKILL.md) | Implement and verify DVB GSE encapsulation and DVB-S2 Base Band framing - GSE header/fragmentation/CRC-32 facts, BBHEADER with CRC-8, packing contracts. |
| [wireshark-lua-dissector](skills/wireshark-lua-dissector/SKILL.md) | Write and test Wireshark dissectors in Lua - Proto/fields/expert infos, bit-safe field extraction, sequence tracking across passes, and automated field-exact test suites with tshark. |
| [dimensional-analysis](skills/dimensional-analysis/SKILL.md) | Check a scoped numerical path for unit, fixed-point scale, time-base and quantity-conversion mistakes in DSP, RF or protocol code. |

## Usage

Example task: “Check a parser against the selected RFC fields and independent wire vectors.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Use the applicable specification/version and maintained fixtures. Device/protocol-specific checks apply only to the selected task.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
