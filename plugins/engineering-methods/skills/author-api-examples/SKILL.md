---
name: author-api-examples
description: Design and test a runnable examples directory, SDK quickstarts or cross-interface public API walkthroughs. For a single notebook use jupyter-notebook; for reference prose use maintain-technical-docs.
---

> **Xué rán hòu zhī bù zú, jiào rán hòu zhī kùn** — 学然后知不足，教然后知困

Try teaching the procedure on an unseen task. Where the learner must guess, supply the missing decision.

# Teach a public API through working examples

Start from a consumer decision. Find the installed entry points, supported versions, existing examples, test commands and data license. Run the shortest documented path before changing it. Record the first place a newcomer has to guess.

## Choose the smallest useful set

Link the product README to an examples index. For each goal give prerequisites, working directory, copyable command, expected observation, writes, cleanup and the test that protects it. Use the project's layout. Add another example only when a choice changes, not for every method.

| Goal | Entry point | What the reader should see |
|---|---|---|
| Get a first result | A short script with deterministic synthetic input | Reopen the output and identify both channels and their lengths. |
| Bring a recording | Explicit path and format | Missing input names the bad path. Correct it and rerun without synthetic fallback. |
| Explain a discrepancy | Notebook or annotated script | Predict an offset, inspect an exact row and show why correcting it does not restore missing rows. |
| Automate | Supported CLI or tool call | Compare channel identities and lengths, not temporary paths. State unsupported operations. |

Keep setup cheap and offline by default. Make hardware, network, cost and destructive actions explicit opt-ins. Keep public calls visible rather than burying them in test helpers. Put reusable product logic in the library. Document defaults before showing an override.

## Prove recovery

For a concrete two-channel example, start with A=[1,2] and B=[3,4]. Save and reopen. Supply a negative rate to an API that forbids it. Check the documented rejection and reopen the previous file unchanged. Correct the rate and run again in the same directory. Adapt the failure to the actual contract; never invent guarantees.

Run the advertised commands against the installed package outside the checkout when claiming installed use. Test the published example itself with independent expected values. Execute notebooks in a fresh kernel and repeat setup after interruption. Report which commands ran, observed results, skipped prerequisites and remaining assumptions. Ask a new reader to choose a path and recover without opening the implementation.

## Try an installed API

From this directory run `python3 -I versions.py` with `packaging` installed (tested with 25.0). The [example](versions.py) writes only to stdout. Predict whether text sorting places 1.10 after 1.9. Version ordering should produce 1.9, 1.10rc1, 1.10. The invalid label `next` is rejected; replacing it with 2.0 appends the final release. Try adding 1.10.post1 and predict where it belongs.
