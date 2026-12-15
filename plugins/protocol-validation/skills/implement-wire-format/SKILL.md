---
name: implement-wire-format
description: Implement or review a protocol decoder, framed stream or reassembly change where field interpretation depends on a specification and surrounding stream state.
---

> **Míng bù zhèng, zé yán bù shùn** — 名不正，则言不顺

Give each field a precise meaning, width and position on the wire.

# Implement wire format

## When to use

A decoder or reassembly change depends on conditional fields, stream state or a wire specification.

## Prerequisites

The applicable edition, representative bytes, enclosing context and the real consuming path.

## Workflow

Pin the protocol edition, assigned identifiers and enclosing service context. For each changed field record the defining clause, byte order, length unit and the point from which offsets are counted. Decode conditional fields only after establishing their discriminator. An MPLS bottom-of-stack label, for example, identifies a boundary but does not alone establish the client payload type.

Check encode and decode directions independently, including fields carried in an enclosing header rather than the payload. Keep a scalar decoding fixture with known bytes and independently derived fields. Exercise a complete frame, capture truncation, an unsupported but well-formed value, and a relevant boundary. Preserve the distinction between malformed input, missing context, unsupported semantics and incomplete capture. Check transient buffer ownership and bounds on outstanding state when reassembly crosses calls.

Trace the decoded result into its real consumer and counters. Preserve enough input provenance to identify contributing frames. For accelerated parsing compare the same bytes, context and status against the scalar path before measuring throughput. Open the offline standards index for the matching edition.

## Expected output

Record clause citations, decoded fixtures, status and ownership behavior, and focused checks.

## Limitations

Missing context and unsupported semantics must remain visible in the decoded result.

## References

Read [sources and offline references](references/sources.md) for the applicable architecture, standard or API.
