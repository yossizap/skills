# Test the integration and measure the interface

## Protocol and client

From the skill directory, with the Python MCP SDK v1 installed in the selected interpreter, exercise the bundled fixture.

```sh
python scripts/probe_stdio.py --server examples/echo_server.py --exercise-echo
```

The probe launches the specified local Python program. Use a trusted fixture. Without the exercise flag it initializes and lists tools only. It bounds SDK operations with `--timeout` in seconds and discovery with `--max-tools` and `--max-pages`. Inspect the protocol version, tool inventory and timings. The exercise expects the text `probe` and a validation error for an integer. A timeout, incorrect value or missing error fails the exercise. This tests the Python v1 client path, including its initialization handshake.

For a server under development use a domain fixture with a known answer. Check the advertised input and output schemas, empty and missing results, a bad request, a realistic service failure and a second page. Assert that keys have no gaps or duplicates across pages. Cover a repeated cursor and an oversized item. Verify any promised side effect through an independent read. Test restart, concurrent use and response loss for stateful work with [the operations matrix](operations.md).

Use a pinned, locally staged [MCP Inspector](https://github.com/modelcontextprotocol/inspector) for interactive discovery and focused calls. For formal protocol claims select applicable [official conformance scenarios](https://github.com/modelcontextprotocol/conformance) for the implemented revision and role. Record scenario IDs, tool version, transport, passes, failures and skips. An echo test alone establishes neither conformance nor host compatibility.

## Compare equivalent tasks

Use `run-reproducible-benchmark` to freeze inputs, balance order and capture complete trials. Start with the best existing workflow. For example, compare CLI plus a short skill against MCP plus the same decision guidance over one fixture. To isolate skill value, repeat each interface with and without that guidance. Hold capabilities, permissions, prompt, model, effort, available data, tool visibility outside the experiment and budgets constant. Keep grading outside the checkout.

| Task | Independent check |
|---|---|
| Find failed jobs for a revision, including one on page two | Exact job IDs match a frozen manifest. No job from another revision appears. |
| Explain a failure amid verbose logs | Correct cause and retrievable evidence location. No silent omission of the decisive line. |
| Recover a simulated submission after a lost reply | Exactly one durable effect and the original job identity. |
| Answer an unrelated local question | No unnecessary activation. Measure idle schema cost as well. |

Run from fresh sessions with matched cold and warm conditions recorded separately. Preserve the actual model-visible catalog, loaded skill text, arguments, returned payloads, retries and final artifact as permitted. Record time to first correct result and total elapsed time.

- Use provider usage counters for total input, cached input and generated output across requests. Subtract cached input only if included in the input counter. Do not sum cumulative snapshots. Keep cost, token volume and latency separate.
- Attribute discovery, skill loading and tool results from traces where possible. Report estimates as estimates. Probe JSON byte counts omit framing and host transformations. Neither bytes nor local command output establish model token use.
- Compare correctness and evidence coverage before cost. Report per-task wins, ties, losses, failures, timeouts and missing telemetry. Include failed attempts in cost per successful task and report it as undefined for zero successes. If results differ, inspect the trace for extra round trips, repeated schemas, truncation or lost fields before changing the interface.
