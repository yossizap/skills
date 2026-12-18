# Frozen CPU engineering reference

Benchmark: `engineering-v1`. Model identities: `4b` `Qwen3.5-4B-Q4_K_M:00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4`, `9b` `Qwen3.5-9B-Q4_K_M:03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8`.

## Current workload report

| Model | Arm | Accepted | Tokens | Calls | Seconds |
|---|---|---:|---:|---:|---:|
| 4b | baseline | 29/84 | 116375 | 105 | 5314.5 |
| 4b | skills | 40/84 | 158581 | 94 | 4983.1 |
| 4b | personality | 27/84 | 152849 | 106 | 4417.3 |
| 4b | combined | 38/84 | 195653 | 95 | 5795.3 |
| 9b | baseline | 36/84 | 109424 | 102 | 7833.8 |
| 9b | skills | 40/84 | 155301 | 96 | 8496.0 |
| 9b | personality | 33/84 | 214189 | 109 | 10354.2 |
| 9b | combined | 38/84 | 251798 | 102 | 11048.8 |

Replayed from sanitized snapshot; trace-only handoff diagnostics are unavailable.

## Per-topic scores

| Model | Topic | Baseline | Skills | Personality | Combined |
|---|---|---:|---:|---:|---:|
| 4b | architecture | 0/8 | 0/8 | 1/8 | 1/8 |
| 4b | code | 2/12 | 4/12 | 3/12 | 2/12 |
| 4b | create | 1/4 | 1/4 | 0/4 | 0/4 |
| 4b | debug | 1/8 | 0/8 | 0/8 | 0/8 |
| 4b | navigation | 0/10 | 0/10 | 0/10 | 0/10 |
| 4b | routing | 20/30 | 29/30 | 19/30 | 28/30 |
| 4b | use | 0/4 | 0/4 | 0/4 | 0/4 |
| 4b | writing | 5/8 | 6/8 | 4/8 | 7/8 |
| 9b | architecture | 0/8 | 1/8 | 1/8 | 0/8 |
| 9b | code | 3/12 | 4/12 | 3/12 | 3/12 |
| 9b | create | 0/4 | 0/4 | 0/4 | 0/4 |
| 9b | debug | 1/8 | 0/8 | 0/8 | 0/8 |
| 9b | navigation | 1/10 | 0/10 | 0/10 | 0/10 |
| 9b | routing | 24/30 | 28/30 | 23/30 | 28/30 |
| 9b | use | 0/4 | 0/4 | 1/4 | 0/4 |
| 9b | writing | 7/8 | 7/8 | 5/8 | 7/8 |

Frozen reference: no comparison or change deltas are implied.
