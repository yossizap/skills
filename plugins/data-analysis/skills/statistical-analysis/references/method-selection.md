# Method selection for engineering data

Define the independent experimental unit before choosing a test. Runs/devices/boards and samples inside one capture are different populations. Use paired comparisons when the same unit experiences both conditions, and keep blocking/order, thermal drift and warm-up visible.

Describe the quantity with a useful center/spread/tail summary and uncertainty. For an independent mean comparison, assess the assumptions of a t-based/Welch method; for dependent data use the design's pairing/block structure or an appropriate model. Rank/permutation methods still have design/exchangeability assumptions. A bootstrap over correlated individual samples can produce falsely narrow intervals; use justified independent blocks or repeated runs.

Extreme percentiles require enough observations and a declared estimator; p99 from a small sample is unstable. Include failures, dropped work and censoring instead of quietly treating them as missing. A confidence interval for a mean does not describe single-run latency or predict future tails.

Choose the smallest practically meaningful difference before interpreting significance. Multiple outcomes and post-hoc selection inflate false positives. A no-difference result is not equivalence unless the experiment and interval support an explicit equivalence margin. Retain effect size, uncertainty, sample/run counts and exclusions with the conclusion.
