---
name: wireshark-lua-dissector
description: Write and test Wireshark dissectors in Lua - Proto/fields/expert infos, bit-safe field extraction, sequence tracking across passes, and automated field-exact test suites with tshark. Use when building or reviewing a protocol dissector, or when adding automated tests for one.
---

> **Míng bù zhèng, zé yán bù shùn** — 名不正，则言不顺

Bind each displayed field to the bytes that justify it and check the truncated case.

Resolve the exact protocol/profile edition and the project's supported subset before using these notes. Constants and sequence scopes below are a working checklist, not a replacement for the authoritative edition. Verify applicable tables and retain independent vectors. This skill applies to its named protocol/task; ordinary FPGA development does not require a compliance review.

# Wireshark Lua dissectors

## Structure

1. `Proto(...)` + `ProtoField` per extractable value - every field you
   might ever want in `tshark -T fields` or a filter gets a ProtoField;
   generated/derived values use `:set_generated()`.
2. `ProtoExpert` for protocol violations (sequence gaps, malformed
   lengths) with the right group/severity; expert infos are testable via
   `-Y '_ws.expert.message contains "..."'`.
3. Walk multiple protocol packets per datagram with the length field
   from each header; on a malformed length, add the expert info and
   consume the remainder (never loop forever, never throw).

## Extraction rules

4. **Use `tvb(off,len):bitfield(start,len)` for suitable sub-byte fields** -
   it is MSB-indexed and works identically across Wireshark's Lua
   versions; avoid the bit/bit32 libraries entirely.
5. 64-bit fixed-point (e.g. radix-20 frequencies): `range:int64():
   tonumber() / 2^20` - fine for display precision.
6. Do not trust declared lengths before bounds-checking them against
   `tvb:len()`.

## State across packets and passes

7. Wireshark dissects frames multiple times. Compute stateful verdicts
   (sequence gaps) only when `pinfo.visited == false`, store them in a
   table keyed by `pinfo.number`, and re-emit from that table on later
   passes. Reset all state in `proto.init()`.
8. **Key sequence tracking by the full counter scope the protocol
   defines.** Resolve VRT packet-count scope from the applicable edition/profile before choosing
   type, stream and class keys; this must agree with the producer contract. Encode the spec's scope, not intuition.

## Automated testing (the part most dissectors skip)

9. Generate the test pcap from a small self-contained packet builder -
   include a deliberate violation for each expert check plus a malformed
   packet. Wrap in UDP with a hand-built classic pcap writer (no
   dependencies).
10. Verify with two tshark runs: `-T fields -e <every field>` compared
    field-exactly against a manifest (floats with relative tolerance),
    and `-Y` filters on expert messages compared against the expected
    frame sets. Keep the builder's stimulus rules consistent with the
    dissector's tracking scope, or the test lies.
11. Use a staged tshark for offline CI; point the runner at
    `tshark` via an env var so the same script works on Windows
    (`C:\Program Files\Wireshark\tshark.exe`) and Linux.
