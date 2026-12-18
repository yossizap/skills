# Maintenance pilot: Qwen3.5-9B-Q4_K_M

Six matched trials: three tasks, role seed, skills and combined arms. Acceptance requires both old and new graders to pass. DONE is the agent's own completion signal.

| Task | Arm | Old | New | Accepted | Edits | DONE | Termination | Thinking observed | Prompt tokens | Generated tokens | Seconds | Shell calls | Failed shell exits | Unknown exits | Truncations |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| queue | skills | yes | no | no | yes | no | run | yes | 17262 | 4069 | 94.69 | 6 | 0 | 0 | 0 |
| queue | combined | yes | no | no | yes | no | run | yes | 24145 | 4052 | 117.01 | 4 | 1 | 0 | 0 |
| library | skills | yes | yes | yes | yes | no | run | yes | 27068 | 5654 | 161.35 | 6 | 5 | 0 | 0 |
| library | combined | yes | yes | yes | yes | no | run | yes | 15131 | 2462 | 63.02 | 6 | 0 | 0 | 0 |
| cli | skills | yes | yes | yes | yes | no | retry | yes | 27056 | 6242 | 183.05 | 5 | 2 | 0 | 0 |
| cli | combined | yes | yes | yes | yes | no | run | yes | 32228 | 5922 | 176.46 | 4 | 1 | 0 | 0 |

Combined vs skills: **0 wins, 0 losses, 3 ties** on paired acceptance.
