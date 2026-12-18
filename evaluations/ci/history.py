# SPDX-License-Identifier: Apache-2.0
"""Compare published inventories and archived measurements without inference."""
import csv
import json
import subprocess


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def snapshot(ref):
    def read(path):
        return git("show", f"{ref}:{path}")

    names = json.loads(read("skills-manifest.json"))["skills"]
    stats = {
        "Skills": len(names),
        "Bundles": len({x["plugin"] for x in names}),
        "Routing bytes": len(read("profiles/shared/routing.md").encode()),
    }
    descriptions = []
    for item in names:
        front = read(item["path"] + "/SKILL.md").split("---", 2)[1]
        descriptions.append(front)
    stats["Skill front matter bytes"] = len("".join(descriptions).encode())
    base = "evaluations/routing/"
    if git("ls-tree", "--name-only", ref, base + "results/challenge.tsv"):
        seen = {
            line.split("\t", 2)[2].casefold()
            for name in ("a.tsv", "b.tsv")
            for line in read(base + name).splitlines()
        }
        prompts = read(base + "challenge.tsv").splitlines()
        scores = []
        for r in csv.DictReader(
            read(base + "results/challenge.tsv").splitlines(), delimiter="\t"
        ):
            if prompts[int(r["id"][9:]) - 1].split("\t", 2)[2].casefold() in seen:
                continue
            scores.append(
                tuple(r[k] in r["expected"].split("|") for k in ("baseline", "routed"))
            )
        stats["Archived routing baseline"] = f"{sum(a for a,b in scores)}/{len(scores)}"
        stats["Archived routing with guidance"] = (
            f"{sum(b for a,b in scores)}/{len(scores)}"
        )
        stats["Archived routing gains / losses"] = (
            f"{scores.count((False,True))} / {scores.count((True,False))}"
        )
    path = "evaluations/handoff/maintenance.json"
    if git("ls-tree", "--name-only", ref, path):
        rows = json.loads(read(path))
        for arm in ("plain", "skill"):
            sample = [r for k, r in rows.items() if k.endswith("-" + arm)]
            stats[f"Archived {arm} uncached input + output"] = sum(
                r["usage"]["input_tokens"]
                - r["usage"]["cached_input_tokens"]
                + r["usage"]["output_tokens"]
                for r in sample
            )
            stats[f"Archived {arm} summed seconds"] = sum(r["seconds"] for r in sample)
    return stats


if __name__ == "__main__":
    head = git("rev-parse", "HEAD")
    tags = git(
        "tag", "--merged", head, "--sort=-version:refname", "--list", "v[0-9]*"
    ).splitlines()
    previous = next(tag for tag in tags if git("rev-list", "-1", tag) != head)
    a, b = snapshot(previous), snapshot(head)
    print(
        f"## Release comparison\n\n| Measure | {previous} | {head[:9]} |\n|---|---:|---:|"
    )
    for key in sorted(a.keys() | b.keys()):
        print(f"| {key} | {a.get(key,'—')} | {b.get(key,'—')} |")
    print(
        "\nByte counts approximate discovery size. Archived usage comes from earlier runs. Missing measurements are shown as a dash."
    )
