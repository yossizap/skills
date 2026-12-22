---
name: review-measurement-view
description: Implement or review scientific plots, instrument viewers and embedded dashboards where capture identity, numeric fidelity or hardware readback matters.
---

> **Yán zhě suǒ yǐ zài yì, dé yì ér wàng yán** — 言者所以在意，得意而忘言

Check what an operator can conclude from the display when values go stale, clip or change units.

# Review measurement view

## When to use

An instrument plot or embedded dashboard changes numeric presentation, capture selection or readback.

## Prerequisites

A known capture with identity and provenance, the relevant view and the pinned API version.

## Workflow

Trace one known capture from its acquisition owner through decoding, units, time base and displayed values. Use a recorded fixture containing a recognizable value, a gap or a mode change as appropriate. Check the numeric result before inspecting pixels.

Keep capture identity stable across reload, embedding and export. If the requested capture is missing, show it as unavailable. Identify replay, simulation and hardware data from the receipt. Distinguish acquisition time from display time and requested settings from effective readback.

Exercise the standalone and embedded views that the change affects at their supported sizes. Check axes, cursor, clipping, gaps and exported units against the fixture. Route actions through the owning service. A slow subscriber or a disconnected browser should only affect acquisition when the documented contract calls for it.

Use the owning repository's fixtures, viewport sizes and device commands.

For an Open MCT provider, consult the offline NASA Open MCT 4.2.0 API. Check that historical requests respect the selected time bounds, realtime samples use matching metadata and units, and unsubscribing releases the listener. Compare the same capture at the history/live boundary. Use the consuming application's actual pinned API when its version differs.

## Expected output

Record fixture values, capture identity, units/time bounds, affected view sizes and export/subscription checks.

## Limitations

A rendered plot cannot by itself validate acquisition accuracy.

## References

Read [sources and offline references](references/sources.md) for the applicable architecture, standard or API.

## Detached result check

Follow one known sample through correction, residual sign, hover, keyboard-accessible row and detached export. Check trace axis ID against the corresponding title and units, not just the screenshot. Remove one interval and verify it stays missing. Simulate a failed save: retain selection and edits, expose the error and verify retry by reopening the saved artifact.
