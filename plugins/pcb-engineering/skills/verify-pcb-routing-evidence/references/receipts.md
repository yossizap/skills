# Local report format

Run `python3 scripts/route_report.py path/to/manifest.json` from the skill directory. Python 3.8+ and local files suffice. Exit 0 means all producers reported PASS, 1 means a verified FAIL or protected damage, 2 means UNKNOWN. A valid failure takes precedence over a missing check. These checks assume trusted producers and a trusted manifest. Hashes detect mismatched bytes and do not authenticate a producer.

Schema 2 moves verdicts and counts out of the proposed v1 manifest into the hashed records. Regenerate records from the validators. Do not upgrade old prose claims by copying them.

- Set integer `schema` to 2. Each of `baseline` and `candidate` provides `source_sha256`, `tool_sha256`, `config_sha256`, `fill_policy_sha256`. Match the last three. Use lowercase SHA-256 hex throughout.
- Key both `validators` and `receipts` by native, terminal, component, coverage, mechanical, drc and write_set. Validator entries contain `validator_sha256` and `validator_config_sha256`. Component identity and coverage require distinct code or configuration. Receipts point to small local JSON files by relative `evidence` path and `evidence_sha256`.
- Each file contains `role`, both validator hashes, `binding` (baseline source, candidate source, tool, config and fill hashes in order) and `status` (PASS, FAIL, NOT_RUN or UNKNOWN). Keep underlying native artifacts alongside the producer records.
- Native PASS needs a `metrics` object with nonnegative integers for opens_before, opens_after, whole_nets_closed, placed_only_joins, staged_dependent_joins and staged_linked_attributed_joins. Negative open_delta means fewer opens. Terminal PASS requires zero protected_splits, protected_merges and protected_pad_net_changes in metrics. The summary checks consistency only. No minimum progress is implied.
