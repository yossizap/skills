---
name: dvb-gse
description: Implement and verify DVB GSE encapsulation and DVB-S2 Base Band framing - GSE header/fragmentation/CRC-32 facts, BBHEADER with CRC-8, packing contracts. Use when building GSE encapsulators/reassemblers, DVB-S2 mode adaptation, or IP-over-satellite packet processing.
---

> **Xún xù jiàn jìn** — 循序渐进

Follow a complete PDU across fragment boundaries and check how lengths and labels change.

Resolve the exact protocol/profile edition and the project's supported subset before using these notes. Constants and sequence scopes below are a working checklist, not a replacement for the authoritative edition. Verify applicable tables and retain independent vectors. This skill applies to its named protocol/task; ordinary FPGA development does not require a compliance review.

# DVB GSE and Base Band framing

Field knowledge for ETSI TS 102 606-1 (GSE) and EN 302 307-1 section 5.1.6
(mode adaptation). Cite the section next to every constant.

## GSE packet (TS 102 606-1 section 4.2.1)

Header: S(1) E(1) LT(2) GSE_Length(12) - big-endian 16 bits.
- **GSE_Length counts every byte after the length field**, including
  Frag_ID/Total_Length/CRC when present (a classic off-by-N source).
- S/E: 11 complete, 10 start, 00 intermediate, 01 end.
- LT (start/complete only): 00=6-byte label, 01=3-byte, 10=broadcast
  (no label), 11=re-use previous label. **Intermediate/end fragments
  always carry LT="11"**; a receiver re-publishing a re-used label must
  keep the previous label register intact (clear it only when a new
  label actually arrives).
- All-zero first byte (S=E=0, LT=00) = padding to the end of the frame.
- Field order: [Frag_ID(1)] [Total_Length(2)] [Protocol_Type(2)]
  [Label] data [CRC_32(4)].
- Total_Length = Protocol_Type + Label + extension headers + full PDU,
  **without** the CRC.

## CRC-32 (section 4.2.2)

Poly 0x04C11DB7, init 0xFFFFFFFF, MSB-first, no final XOR (MPEG-style;
check value for "123456789" is 0x0376E6E7 - unit-test against it).
Computed over Total_Length + Protocol_Type + Label + the full PDU,
skipping the intermediate/end GSE headers; carried only by the end
fragment. In RTL, accumulate as the covered bytes cross the wire and
freeze before the CRC bytes are emitted.

## Receiver contracts worth implementing

One reassembly context per link is legitimate (single encapsulator);
define and test these error events with recovery: length/tlast
disagreement, orphan fragment, Frag_ID mismatch, interrupted reassembly
(new start mid-PDU: drop old context, process the new packet), CRC
mismatch, Total_Length mismatch. Cut-through PDU output means partial
bytes may precede a late error - document that the error pulse tells the
consumer to drop the in-flight group.

## Base Band framing (EN 302 307-1 section 5.1.6)

BBHEADER = MATYPE-1, MATYPE-2, UPL(2), DFL(2, **in bits**), SYNC,
SYNCD(2), CRC-8. For GSE continuous streams: TS/GS=01, UPL=0, SYNC=0;
MATYPE-1 0x70 = generic continuous, single stream, CCM. CRC-8 poly 0xD5
(x^8+x^7+x^6+x^4+x^2+1), init 0, over the first 9 bytes. A packer that
never splits GSE packets across frames gets SYNCD=0 by construction and
uses zero padding as the legal GSE padding pseudo-packet. Latch flush
requests - a flush pulse can arrive while the FSM is mid-emission.
