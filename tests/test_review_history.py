"""Offline tests for merged review evidence collection (no gh/glab calls)."""
import importlib.util
import json
import pathlib
import tempfile
import unittest
from unittest import mock


SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "plugins/knowledge-retention/skills/derive-review-guidelines/scripts/collect_review_history.py"
SPEC = importlib.util.spec_from_file_location("collect_review_history", SCRIPT)
history = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(history)


class ReviewHistoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = pathlib.Path(self.temp.name)

    def write(self, name, value):
        (self.root / name).write_text(json.dumps(value), encoding="utf-8")

    def test_github_pagination_replies_and_recurring_candidate(self):
        self.write("requests-page-1.json", [
            {"id": 101, "number": 7, "title": "first", "merged_at": "2026-01-01", "html_url": "https://example.test/pr/7"},
            {"id": 102, "number": 8, "title": "closed", "merged_at": None},
        ])
        self.write("requests-page-2.json", [
            {"id": 103, "number": 9, "title": "second", "merged_at": "2026-01-02"},
        ])
        self.write("comments-7-page-1.json", [
            {"id": 20, "body": "Check error path!", "path": "src/api.py", "line": 15, "diff_hunk": "@@ -1 +1 @@", "html_url": "https://example.test/c/20"},
            {"id": 21, "in_reply_to_id": 20, "body": "Fixed in this patch", "path": "src/api.py", "line": 15},
        ])
        self.write("comments-7-page-2.json", [{"id": 22, "in_reply_to_id": 21, "body": "Confirmed", "path": "src/api.py"}])
        self.write("comments-9-page-1.json", [{"id": 30, "body": "check error path", "path": "src/other.py", "line": 4}])
        with mock.patch.object(history.subprocess, "run", side_effect=AssertionError("live API called")):
            result = history.collect("github", "private/repo", self.root, per_page=2, max_pages=3, max_reviews=2)
        self.assertEqual([r["number"] for r in result["reviews"]], [7, 9])
        thread = result["reviews"][0]["threads"][0]
        self.assertEqual(thread["path"], "src/api.py")
        self.assertEqual(thread["context"], "@@ -1 +1 @@")
        self.assertEqual([c["id"] for c in thread["comments"]], ["20", "21", "22"])
        self.assertEqual([c["reply_to_id"] for c in thread["comments"]], [None, "20", "21"])
        self.assertEqual(len(result["recurring_exact_text_candidates"][0]["occurrences"]), 2)

    def test_gitlab_discussion_position_and_replies(self):
        self.write("requests-page-1.json", [
            {"id": 201, "iid": 4, "title": "merged", "state": "merged", "merged_at": "2026-01-03", "web_url": "https://example.test/mr/4"},
            {"id": 202, "iid": 5, "state": "closed"},
        ])
        self.write("requests-page-2.json", [])
        self.write("discussions-4-page-1.json", [{"id": "disc-a", "notes": [
            {"id": 31, "body": "Check ownership", "position": {"old_path": "old.py", "new_path": "new.py", "new_line": 9}, "web_url": "https://example.test/n/31"},
            {"id": 32, "body": "Updated", "web_url": "https://example.test/n/32"},
            {"id": 33, "system": True, "body": "resolved"},
        ]}])
        with mock.patch.object(history.subprocess, "run", side_effect=AssertionError("live API called")):
            result = history.collect("gitlab", "private/group", self.root, per_page=2, max_pages=2)
        self.assertEqual(len(result["reviews"]), 1)
        thread = result["reviews"][0]["threads"][0]
        self.assertEqual((thread["thread_id"], thread["path"], thread["line"]), ("disc-a", "new.py", 9))
        self.assertEqual([c["id"] for c in thread["comments"]], ["31", "32"])
        self.assertEqual(thread["comments"][1]["reply_to_id"], "31")

    def test_stops_request_pages_after_review_limit(self):
        self.write("requests-page-1.json", [{"id": 1, "number": 2, "merged_at": "2026-01-01"}])
        self.write("comments-2-page-1.json", [])
        result = history.collect("github", "private/repo", self.root, per_page=1, max_pages=1, max_reviews=1)
        self.assertEqual(len(result["reviews"]), 1)

    def test_page_limit_reports_incomplete_history(self):
        self.write("requests-page-1.json", [{"id": 1, "number": 2, "merged_at": None}])
        with self.assertRaisesRegex(ValueError, "pagination limit"):
            history.collect("github", "private/repo", self.root, per_page=1, max_pages=1, max_reviews=1)

    def test_explicit_hostname_is_passed_as_argument(self):
        response = mock.Mock(returncode=0, stdout="[]", stderr="")
        with mock.patch.object(history.subprocess, "run", return_value=response) as call:
            history.page(None, "gitlab", "requests", None, 1, 2, "group/project", "gitlab.internal")
        command = call.call_args.args[0]
        self.assertIn("--hostname", command)
        self.assertEqual(command[command.index("--hostname") + 1], "gitlab.internal")
        self.assertIn("group%2Fproject", command[2])


if __name__ == "__main__":
    unittest.main()
