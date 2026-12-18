# Personality pilot: Qwen3.5-9B-Q4_K_M

14 matched cases; each case has four variants in both modes.

### no thinking

| Variant | Accepted | Input tokens | Generated tokens | Seconds | Truncations | Wins/losses vs current |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| current | 8/14 | 23399 | 127 | 17.06 | 0 | 0/0 |
| compact | 7/14 | 18837 | 2032 | 60.91 | 0 | 0/1 |
| no_quotes | 7/14 | 17799 | 149 | 15.72 | 0 | 0/1 |
| no_role | 8/14 | 15534 | 1675 | 61.20 | 0 | 1/1 |

Compact vs no_quotes: **0 wins / 0 losses**.

### no thinking / architecture

| Variant | Accepted | Input tokens | Generated tokens | Seconds | Truncations | Wins/losses vs current |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| current | 0/3 | 3266 | 7 | 3.87 | 0 | 0/0 |
| compact | 0/3 | 2744 | 7 | 1.24 | 0 | 0/0 |
| no_quotes | 0/3 | 2543 | 7 | 1.71 | 0 | 0/0 |
| no_role | 0/3 | 2048 | 8 | 1.15 | 0 | 0/0 |

Compact vs no_quotes: **0 wins / 0 losses**.

### no thinking / writing

| Variant | Accepted | Input tokens | Generated tokens | Seconds | Truncations | Wins/losses vs current |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| current | 3/3 | 4788 | 28 | 2.30 | 0 | 0/0 |
| compact | 3/3 | 3642 | 28 | 3.25 | 0 | 0/0 |
| no_quotes | 3/3 | 3426 | 28 | 1.95 | 0 | 0/0 |
| no_role | 3/3 | 2949 | 28 | 3.46 | 0 | 0/0 |

Compact vs no_quotes: **0 wins / 0 losses**.

### no thinking / routing

| Variant | Accepted | Input tokens | Generated tokens | Seconds | Truncations | Wins/losses vs current |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| current | 3/3 | 5330 | 10 | 3.60 | 0 | 0/0 |
| compact | 3/3 | 4028 | 10 | 1.64 | 0 | 0/0 |
| no_quotes | 3/3 | 3812 | 10 | 2.98 | 0 | 0/0 |
| no_role | 3/3 | 3308 | 10 | 1.40 | 0 | 0/0 |

Compact vs no_quotes: **0 wins / 0 losses**.

### no thinking / navigation

| Variant | Accepted | Input tokens | Generated tokens | Seconds | Truncations | Wins/losses vs current |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| current | 0/3 | 7662 | 24 | 3.31 | 0 | 0/0 |
| compact | 0/3 | 6834 | 24 | 5.06 | 0 | 0/0 |
| no_quotes | 0/3 | 6573 | 24 | 2.49 | 0 | 0/0 |
| no_role | 1/3 | 6102 | 25 | 4.22 | 0 | 1/0 |

Compact vs no_quotes: **0 wins / 0 losses**.

### no thinking / code

| Variant | Accepted | Input tokens | Generated tokens | Seconds | Truncations | Wins/losses vs current |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| current | 2/2 | 2353 | 58 | 3.98 | 0 | 0/0 |
| compact | 1/2 | 1589 | 1963 | 49.73 | 0 | 0/1 |
| no_quotes | 1/2 | 1445 | 80 | 6.58 | 0 | 0/1 |
| no_role | 1/2 | 1127 | 1604 | 50.96 | 0 | 0/1 |

Compact vs no_quotes: **0 wins / 0 losses**.

### thinking

| Variant | Accepted | Input tokens | Generated tokens | Seconds | Truncations | Wins/losses vs current |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| current | 9/14 | 23371 | 8684 | 235.66 | 0 | 0/0 |
| compact | 8/14 | 18809 | 9118 | 241.65 | 1 | 0/1 |
| no_quotes | 9/14 | 17771 | 7437 | 199.46 | 0 | 1/1 |
| no_role | 11/14 | 15506 | 7548 | 202.48 | 0 | 2/0 |

Compact vs no_quotes: **1 wins / 2 losses**.

### thinking / architecture

| Variant | Accepted | Input tokens | Generated tokens | Seconds | Truncations | Wins/losses vs current |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| current | 2/3 | 3260 | 1602 | 40.40 | 0 | 0/0 |
| compact | 2/3 | 2738 | 1602 | 39.46 | 0 | 0/0 |
| no_quotes | 1/3 | 2537 | 1601 | 38.88 | 0 | 0/1 |
| no_role | 2/3 | 2042 | 1625 | 41.73 | 0 | 0/0 |

Compact vs no_quotes: **1 wins / 0 losses**.

### thinking / writing

| Variant | Accepted | Input tokens | Generated tokens | Seconds | Truncations | Wins/losses vs current |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| current | 3/3 | 4782 | 1621 | 44.60 | 0 | 0/0 |
| compact | 3/3 | 3636 | 1621 | 44.22 | 0 | 0/0 |
| no_quotes | 3/3 | 3420 | 1460 | 39.86 | 0 | 0/0 |
| no_role | 3/3 | 2943 | 1621 | 42.77 | 0 | 0/0 |

Compact vs no_quotes: **0 wins / 0 losses**.

### thinking / routing

| Variant | Accepted | Input tokens | Generated tokens | Seconds | Truncations | Wins/losses vs current |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| current | 3/3 | 5324 | 1603 | 41.96 | 0 | 0/0 |
| compact | 3/3 | 4022 | 1603 | 42.28 | 0 | 0/0 |
| no_quotes | 3/3 | 3806 | 1603 | 40.82 | 0 | 0/0 |
| no_role | 3/3 | 3302 | 1200 | 31.59 | 0 | 0/0 |

Compact vs no_quotes: **0 wins / 0 losses**.

### thinking / navigation

| Variant | Accepted | Input tokens | Generated tokens | Seconds | Truncations | Wins/losses vs current |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| current | 0/3 | 7656 | 1839 | 53.11 | 0 | 0/0 |
| compact | 0/3 | 6828 | 1589 | 43.59 | 0 | 0/0 |
| no_quotes | 0/3 | 6567 | 1815 | 51.11 | 0 | 0/0 |
| no_role | 1/3 | 6096 | 1589 | 43.36 | 0 | 1/0 |

Compact vs no_quotes: **0 wins / 0 losses**.

### thinking / code

| Variant | Accepted | Input tokens | Generated tokens | Seconds | Truncations | Wins/losses vs current |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| current | 1/2 | 2349 | 2019 | 55.59 | 0 | 0/0 |
| compact | 0/2 | 1585 | 2703 | 72.10 | 1 | 0/1 |
| no_quotes | 2/2 | 1441 | 958 | 28.80 | 0 | 1/0 |
| no_role | 2/2 | 1123 | 1513 | 43.03 | 0 | 1/0 |

Compact vs no_quotes: **0 wins / 2 losses**.

### Thinking vs no thinking

| Variant | Thinking wins | Thinking losses |
| --- | ---: | ---: |
| current | 2 | 1 |
| compact | 2 | 1 |
| no_quotes | 2 | 0 |
| no_role | 3 | 0 |
