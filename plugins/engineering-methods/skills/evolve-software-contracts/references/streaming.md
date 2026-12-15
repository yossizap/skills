# Streaming and asynchronous state

For each changed handoff, name producer, consumer, ownership, count/byte bounds,
ordering, loss policy, cancellation, and shutdown behavior. Commands and results
may require ordered delivery; replaceable latest-state views can use a different
policy. Do not let a slow presentation client block acquisition or raw capture.

Carry target/session identity through commands, data, history, and results.
Use a revision or epoch to reject stale commands and in-flight completions after
reconfiguration. Keep one authoritative state/polling owner per durable resource;
avoid independent caches that can disagree about the same operation.

Choose adverse tests from the changed behavior: stalled consumer, disconnect,
saturation, write failure, malformed input, cancellation, rapid reconfiguration,
and shutdown with work in flight. Account for accepted/completed/lost work,
queue high-water marks, age, bytes, and sequence gaps when applicable.

Use deterministic mocks or replay for application contracts. Run live or soak
qualification when the changed producer, delivery rate, resource bound, or
explicit release claim needs it, under the project's actual gate. A presentation
change does not by itself justify starting hardware work.
