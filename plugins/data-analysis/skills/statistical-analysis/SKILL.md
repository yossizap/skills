---
name: statistical-analysis
description: Analyze engineering measurements with suitable estimates, uncertainty and tests that account for repeats, correlation and experiment design.
---

> **Yú ér yǔ, hé yě? Yuē: wú hé yě, yóu bù yú ér yǔ yě** — 雩而雨，何也？曰：无何也，犹不雩而雨也

A change after an intervention may also occur without it. Identify the comparison and the independent units.

# Statistical analysis of measurements

When repeated A/B results already exist, analyze the pairing, drift and tails here. Use `run-reproducible-benchmark` if the job is to design or execute the trials. A numerical tolerance against a trusted reference belongs to `design-numerical-experiment`.

Work from the supplied or maintained measurements. This skill owns statistical method and inference; run-reproducible-benchmark owns a new performance acquisition campaign, and validate-data owns a requested review of an existing analysis. Use only the portions needed for the question.


Start with the engineering question, experimental unit, source identity, units, sampling plan and intended decision. Distinguish independent runs/devices from repeated or autocorrelated samples inside one run. More samples from one trace do not create more independent replications.

Inspect distributions, missing/censored values, warm-up/transients, measurement resolution and relevant grouping. Choose mean/median, spread and tails for the quantity; standard deviation does not require normality merely to describe spread, while many inferential methods do require additional assumptions. CV is unsuitable when a meaningful ratio scale and nonzero center are absent.

For comparisons, keep matched configuration/workload and use paired or grouped methods where the experiment supports them. Report effect size and uncertainty alongside any p-value. Check assumptions, multiple comparisons and selection after looking at the data. For correlated traces consider block/bootstrap or a justified time-series model; do not shuffle individual samples into fictitious independent replicates.

Read [method selection](references/method-selection.md) for counts, tails, correlation and test choice. Use an actual numerical/statistical library available in the environment and preserve code/seeds/data revision. Separate descriptive observations, model assumptions and causal claims. A statistically detectable difference may be operationally irrelevant; a nonsignificant result is not equivalence without a suitable design and bound.
