---
name: validate-standard
description: Assess an implementation, measurement or test vector against a specified IEEE, IETF RFC, ITU or comparable normative requirement. Use for clause-level conformance claims.
---

> **Míng bù zhèng, zé yán bù shùn** — 名不正，则言不顺

Identify the applicable edition and profile. Separate binding requirements from examples before judging conformance.

# Validate standard

## When to use

An implementation, vector or measurement needs a verdict against an applicable normative clause.

## Prerequisites

The governing base text, edition/profile and evidence for the requested requirement.

## Workflow

Resolve the edition, corrections, implemented role, negotiated options and profile. Prefer the project's pinned publisher copy. For RFCs check updates, obsolescence and applicable errata status. For ITU Recommendations include the dated revision and applicable amendments. Record any source unavailable to the reviewer.

Extract the requirement and its condition from the normative text, including table notes, units and exceptions. Keep recommendations and informative examples distinguishable from obligations. Record the implemented option or evidence that an obligation is inapplicable.

For each disputed or requested clause, report the citation, precondition, expected outcome, evidence identifier, actual observation and verdict. Use pass, fail, inapplicable or unresolved. Tie the verdict to a build, input and configuration. An absent test is unresolved. Reference an independent test vector or independently calculated expected value when producer and checker share code.

For timing and RF limits, retain the observation point, reference, interval, uncertainty and applicable decision rule. If uncertainty straddles a boundary and the standard gives no decisive rule, report the interval and unresolved result. For protocol tests, record role, initial state, events and observed transitions.

State the extent of the supported claim. For example, a PTP service start establishes startup. A timing-limit verdict additionally needs a measured offset over the specified interval under the profile's conditions.

Use the offline reference index for versioned source bytes and checksums. RFC 2119 and 8174 describe BCP 14 terminology. NIST SP 500-281B rev. 1 supplies a worked conformance-testing methodology for USGv6. Apply its traceability pattern to other domains only where the governing standard permits. A registry entry resolves an assigned number; an IEEE errata sheet supplements its named base edition. For a missing base text, leave the affected verdict unresolved.

For a protocol question search the complete retained project collections first. Search the protocol's own family directory and manifest for the relevant release, clause and amendments. Use retained original PDFs, text, registry data or ASN.1 sources according to what the clause defines. The top-level standards examples cover only a fraction of the available material.

## Expected output

Produce a clause record with citation, applicability, preconditions, expected and actual outcomes, evidence and verdict.

## Limitations

Missing source or untested behavior leaves the verdict unresolved. Publisher access requiring purchase is outside this collection’s acquisition scope.

## References

Read [sources and offline references](references/sources.md) for the applicable architecture, standard or API.
