# Recover without duplicating or overstating work

First inspect the returned IDs, named statuses, issues, and documented next
actions. Status vocabulary is service-specific; do not invent tool names or
apply one server's flags to another.

| Observed state | Appropriate next action, when supported |
| --- | --- |
| Files generated; validation not run | Validate the existing retained output |
| Validation failed | Preserve findings; diagnose the named failed check |
| Mutation rejected for stale version | Reinspect current state; reconcile the intended edit |
| Execution response lost or timed out | Query the retained operation or retry with its original idempotency contract |
| Evidence changed outside the client | Refresh/read back, then check whether validation still matches artifacts |
| Missing prerequisite | State which check is unavailable; retain checks that did run |
| Reconnected or restarted server | Discover retained resources; distinguish readable completed runs from resumable plans |

For a lost response, do not invent a new idempotency key and call that a safe
retry. Reuse the original key with identical arguments only when documented.
If operation state cannot be resolved, stop dependent mutation and report the
uncertainty. Retry only transient failures under a finite policy appropriate to
the operation; unchanged deterministic failures need a different action.

Refreshing a status does not run validation. Reopening an artifact does not
necessarily restore executable state. A previously passed validation may remain
visible after bytes changed; inspect evidence versions and artifact identity.
Some APIs return a new validated result object rather than mutating the old one;
keep and inspect the returned value.

An API-only gap may be handled through an available documented Python/CLI
interface when it preserves the task and authorization. Explain the interface
limit; do not invent support or silently replace the user's chosen service.
