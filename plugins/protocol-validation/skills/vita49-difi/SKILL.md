---
name: vita49-difi
description: Implement and verify VITA 49.2 (VRT) and DIFI packet processing - header field layout, packet types, timestamps, class IDs, radix-20 frequencies, interoperability methodology. Use when building packetizers/parsers for VITA 49 or DIFI, generating VRT test data, or debugging SDR packet streams.
---

> **Míng bù zhèng, zé yán bù shùn** — 名不正，则言不顺

Identify the packet class and applicable profile before interpreting timestamps and context fields.

Resolve the exact protocol/profile edition and the project's supported subset before using these notes. Constants and sequence scopes below are a working checklist, not a replacement for the authoritative edition. Verify applicable tables and retain independent vectors. This skill applies to its named protocol/task; ordinary FPGA development does not require a compliance review.

# VITA 49.2 / DIFI packet processing

Working knowledge for building spec-compliant VRT cores and tools. All
field positions cite ANSI/VITA 49.2-2017; keep that discipline - every
constant in code should carry its spec section.

## Packet header (word 0, section 5.1.1)

| Bits | Field |
|---|---|
| 31:28 | Packet Type |
| 27 | C - Class Identifier included |
| 26:24 | Indicators (type-dependent; data packets: bit 26 = Trailer) |
| 23:22 | TSI - integer timestamp: 0 none, 1 UTC, 2 GPS, 3 other |
| 21:20 | TSF - fractional: 0 none, 1 samples, 2 real-time ps, 3 free-run |
| 19:16 | Packet Count (modulo 16, per stream) |
| 15:0 | Packet Size in 32-bit words, including everything |

Types: 0 data, 1 data+SID, 2/3 extension data, 4 context, 5 ext context,
6 command, 7 ext command. SID word present for every type except 0 and 2.
Prologue order is fixed: header, [stream ID], [class ID x2], [TSI word],
[TSF x2 words], then payload, then [trailer] (data types only).

## Field encodings that bite

- **Class ID**: word 1 = pad bits [31:27] + OUI [23:0]; word 2 =
  information class [31:16] + packet class [15:0].
- **Frequencies (section 9.5.1)**: 64-bit two's complement, radix point right of
  bit 20 (value = Hz × 2^20). Verify field-packing widths by summing them
  - a concatenation one bit short silently shifts every field (a real bug
  in a published implementation).
- **Timestamps**: TSF real-time is picoseconds (< 10^12); the 64-bit
  value spans two words, MSW first. Latch integer+fractional in ONE
  snapshot at packet start - three words serialized from a live counter
  will tear.
- **Sequence continuity** must follow the selected edition/profile and its stream, packet-type
  and class scope. Check the relevant sequence tables before implementing a counter key.

## DIFI profile (v1.x)

DIFI is an industry profile of 49.2 for digitized IF: OUI `0x6A621E`,
packet classes 0x0000 (data), 0x0001 (27-word signal context), 0x0004
(11-word version context, info class 0x0001). Conventional UDP data port
4991. Supporting the profile = supporting those classes with the exact
context layouts of the DIFI tables.

## Verification methodology

1. **Golden packet model first** (pack + parse with round-trip unit
   tests), then RTL, then compare bit-exactly under randomized fields,
   idle gaps and backpressure.
2. **Interop against an independent implementation provides additional evidence.** It does not alone establish standards compliance. Dump RTL-emitted packets (wire order, big-endian words), parse
   with an independent library (e.g., a separately implemented parser appropriate to the project), compare
   fields, then require re-serialization to reproduce the RTL bytes
   exactly. Internal model/RTL agreement alone proves consistency, not
   compliance.
3. **Third-party stimulus must be semantically legal.** A context packet
   with random payload bits will break field-aware parsers - its CIF0
   indicator bits promise fields that don't follow. Use CIF0=0 (legal
   empty context) or build real CIF sections.
4. Wrap corpora in UDP pcaps (port 4991) for Wireshark inspection and as
   dissector test inputs.
5. Error taxonomy worth implementing in parsers: truncation (early
   tlast/datagram end), size-field mismatch (drain excess), sequence gap
   per stream, unsupported type - one event pulse each, with a defined
   contract for in-flight payload.
