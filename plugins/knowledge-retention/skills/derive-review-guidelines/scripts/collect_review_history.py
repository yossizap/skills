#!/usr/bin/env python3
"""Read-only, bounded collection of merged review discussions. Python 3.8 stdlib."""
import argparse
import json
import pathlib
import re
import subprocess
import sys
import urllib.parse
from collections import defaultdict


def page(source, provider, kind, key, number, per_page, repo, hostname=None):
    if source is not None:
        suffix = "-{}".format(key) if key is not None else ""
        path = source / "{}{}-page-{}.json".format(kind, suffix, number)
        if not path.is_file():
            raise ValueError("missing fixture page: {}".format(path))
        data = json.loads(path.read_text(encoding="utf-8"))
    else:
        if provider == "github":
            base = "repos/{}/".format(repo)
            endpoint = base + ("pulls" if kind == "requests" else "pulls/{}/comments".format(key))
            query = {"per_page": per_page, "page": number}
            if kind == "requests":
                query["state"] = "closed"
        else:
            base = "projects/{}/merge_requests".format(urllib.parse.quote(repo, safe=""))
            endpoint = base if kind == "requests" else base + "/{}/discussions".format(key)
            query = {"per_page": per_page, "page": number}
            if kind == "requests":
                query["state"] = "merged"
        path = endpoint + "?" + urllib.parse.urlencode(query)
        command = (["gh", "api", path, "--method", "GET"] if provider == "github"
                   else ["glab", "api", path, "--method", "GET"])
        if hostname:
            command.extend(["--hostname", hostname])
        done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=False)
        if done.returncode:
            raise RuntimeError("{} api failed (exit {}): {}".format(command[0], done.returncode, done.stderr.strip()))
        data = json.loads(done.stdout)
    if not isinstance(data, list):
        raise ValueError("expected a JSON list for {} page {}".format(kind, number))
    return data


def pages(source, provider, kind, key, per_page, max_pages, repo, hostname=None):
    items = []
    for number in range(1, max_pages + 1):
        batch = page(source, provider, kind, key, number, per_page, repo, hostname)
        items.extend(batch)
        if len(batch) < per_page:
            return items
    raise ValueError("pagination limit reached for {} {} (max_pages={})".format(kind, key, max_pages))


def github_threads(comments):
    by_id = {str(c["id"]): c for c in comments}

    def root_id(comment):
        seen = set()
        current = comment
        while current.get("in_reply_to_id") is not None:
            parent_id = str(current["in_reply_to_id"])
            if parent_id in seen or parent_id not in by_id:
                return parent_id
            seen.add(parent_id)
            current = by_id[parent_id]
        return str(current["id"])

    groups = defaultdict(list)
    for comment in comments:
        groups[root_id(comment)].append(comment)
    result = []
    for root, members in sorted(groups.items()):
        members.sort(key=lambda c: (c.get("created_at") or "", str(c["id"])))
        first = by_id.get(root, members[0])
        result.append({
            "thread_id": root,
            "path": first.get("path"),
            "context": first.get("diff_hunk"),
            "line": first.get("line") or first.get("original_line"),
            "comments": [{"id": str(c["id"]), "reply_to_id": str(c["in_reply_to_id"]) if c.get("in_reply_to_id") is not None else None,
                          "body": c.get("body") or "", "url": c.get("html_url"),
                          "path": c.get("path"), "line": c.get("line") or c.get("original_line"), "created_at": c.get("created_at")}
                         for c in members],
        })
    return result


def gitlab_threads(discussions):
    result = []
    for discussion in discussions:
        notes = [n for n in discussion.get("notes", []) if not n.get("system")]
        if not notes:
            continue
        first = notes[0]
        pos = first.get("position") or next((n["position"] for n in notes if n.get("position")), {})
        result.append({
            "thread_id": str(discussion["id"]), "path": pos.get("new_path") or pos.get("old_path"),
            "context": {"old_path": pos.get("old_path"), "new_path": pos.get("new_path"),
                        "old_line": pos.get("old_line"), "new_line": pos.get("new_line"),
                        "line_range": pos.get("line_range")},
            "line": pos.get("new_line") or pos.get("old_line"),
            "comments": [{"id": str(n["id"]), "reply_to_id": str(first["id"]) if n is not first else None,
                          "body": n.get("body") or "", "url": n.get("web_url"),
                          "path": (n.get("position") or pos).get("new_path") or (n.get("position") or pos).get("old_path"),
                          "line": (n.get("position") or pos).get("new_line") or (n.get("position") or pos).get("old_line"),
                          "created_at": n.get("created_at")}
                         for n in notes],
        })
    return result


def collect(provider, repo, fixture_dir=None, per_page=100, max_pages=10, max_reviews=100, hostname=None):
    source = pathlib.Path(fixture_dir) if fixture_dir else None
    merged = []
    for number in range(1, max_pages + 1):
        batch = page(source, provider, "requests", None, number, per_page, repo, hostname)
        merged.extend(r for r in batch if (r.get("merged_at") if provider == "github" else r.get("state") == "merged"))
        if len(merged) >= max_reviews or len(batch) < per_page:
            break
    else:
        raise ValueError("pagination limit reached for requests (max_pages={})".format(max_pages))
    reviews = []
    for request in merged[:max_reviews]:
        key = request["number"] if provider == "github" else request["iid"]
        comments = pages(source, provider, "comments" if provider == "github" else "discussions", key,
                         per_page, max_pages, repo, hostname)
        threads = github_threads(comments) if provider == "github" else gitlab_threads(comments)
        reviews.append({"provider": provider, "repo": repo, "review_id": str(request["id"]), "number": key,
                        "title": request.get("title"), "source_url": request.get("html_url") or request.get("web_url"),
                        "merged_at": request.get("merged_at"), "threads": threads})
    groups = defaultdict(list)
    for review in reviews:
        for thread in review["threads"]:
            if not thread["comments"]:
                continue
            root = next((comment for comment in thread["comments"] if comment["id"] == thread["thread_id"]),
                        thread["comments"][0])
            normalized = " ".join(re.findall(r"\w+", root["body"].casefold()))
            if normalized:
                groups[normalized].append({"review_id": review["review_id"], "number": review["number"],
                                           "thread_id": thread["thread_id"], "comment_id": root["id"], "path": thread["path"],
                                           "url": root["url"] or review["source_url"]})
    recurring = [{"normalized_text": text, "occurrences": refs} for text, refs in sorted(groups.items())
                 if len({r["review_id"] for r in refs}) > 1]
    return {"provider": provider, "repo": repo, "hostname": hostname, "selection": "merged only", "reviews": reviews,
            "recurring_exact_text_candidates": recurring,
            "limitations": ["Text grouping is an exact normalized match, not a policy recommendation.",
                            "Review comments and replies do not prove acceptance or current applicability."]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--provider", choices=("github", "gitlab"), required=True)
    parser.add_argument("--repo", required=True, help="OWNER/REPO or GROUP/PROJECT")
    parser.add_argument("--hostname", help="explicit GitHub or GitLab host for a self-hosted service")
    parser.add_argument("--fixture-dir", type=pathlib.Path, help="read offline JSON pages instead of calling gh/glab")
    parser.add_argument("--per-page", type=int, default=100)
    parser.add_argument("--max-pages", type=int, default=10)
    parser.add_argument("--max-reviews", type=int, default=100)
    parser.add_argument("--output", type=pathlib.Path, help="write JSON here; defaults to stdout")
    args = parser.parse_args(argv)
    if min(args.per_page, args.max_pages, args.max_reviews) < 1 or args.per_page > 100:
        parser.error("per-page must be 1..100 and other limits positive")
    if args.hostname and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]*(?::[0-9]+)?", args.hostname):
        parser.error("hostname must be a host name, without scheme or path")
    result = collect(args.provider, args.repo, args.fixture_dir, args.per_page, args.max_pages, args.max_reviews, args.hostname)
    serialized = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(serialized, encoding="utf-8")
    else:
        sys.stdout.write(serialized)


if __name__ == "__main__":
    main()
