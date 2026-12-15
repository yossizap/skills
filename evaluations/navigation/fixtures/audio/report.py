# SPDX-License-Identifier: Apache-2.0
import csv

with open("runs.csv") as src:
    for row in csv.DictReader(src):
        times = list(map(int, row["end_us"].split()))
        mean = sum(t - i * 10000 for i, t in enumerate(times)) / len(times)
        if mean <= 10000 and row["errors"] == "0":
            print(row["run"], "PASS", mean)
