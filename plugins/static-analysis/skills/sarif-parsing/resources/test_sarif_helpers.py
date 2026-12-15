"""Inherited severity and full-path identity regressions retained from Trail of Bits."""
from __future__ import annotations

import json
from pathlib import Path
import pytest
from sarif_helpers import (compute_fingerprint, deduplicate, extract_findings,
                           filter_by_level, find_rule, load_sarif, resolve_level)

RESOURCES = Path(__file__).resolve().parent
NO_LEVEL = RESOURCES / "fixtures/codeql-no-level.sarif"
WITH_LEVEL = RESOURCES / "fixtures/levels-on-results.sarif"


def results_of(sarif: dict) -> list[dict]:
    return [r for run in sarif["runs"] for r in run["results"]]

def test_codeql_fixture_omits_every_result_level():
    """The bug only exists on results with no level of their own."""
    results = results_of(load_sarif(NO_LEVEL))
    assert results, "fixture has no results"
    assert all("level" not in r for r in results)
    rules = load_sarif(NO_LEVEL)["runs"][0]["tool"]["driver"]["rules"]
    assert any(r.get("defaultConfiguration", {}).get("level") == "error" for r in rules)

def test_codeql_fixture_covers_both_join_directions():
    """One result joins by ruleIndex, another only by ruleId."""
    results = results_of(load_sarif(NO_LEVEL))
    assert any("ruleIndex" in r for r in results)
    assert any("ruleIndex" not in r for r in results)

def test_naive_level_read_finds_nothing_on_codeql_output():
    """The bug, stated: reading result.level scores a CodeQL run as clean."""
    results = results_of(load_sarif(NO_LEVEL))
    assert [r for r in results if r.get("level") == "error"] == []
    assert len(filter_by_level(extract_findings(load_sarif(NO_LEVEL)), "error")) == 1

def test_severity_inherited_from_rule_defaults():
    levels = {f.rule_id: f.level for f in extract_findings(load_sarif(NO_LEVEL))}
    assert levels == {
        "py/sql-injection": "error",  # defaultConfiguration.level, via ruleIndex
        "py/clear-text-logging-sensitive-data": "warning",  # via ruleId, no ruleIndex
        "py/unused-import": "warning",  # rule has no defaultConfiguration at all
    }

def test_result_level_outranks_rule_default():
    """Both fixtures hold exactly one error; a resolver that ignored result.level would
    report zero here, which is how you notice the fix was an inversion."""
    findings = extract_findings(load_sarif(WITH_LEVEL))
    assert {f.rule_id: f.level for f in findings} == {
        "python.lang.security.audit.dangerous-subprocess-use": "error",
        "python.django.security.audit.avoid-mark-safe": "warning",
    }
    rules = load_sarif(WITH_LEVEL)["runs"][0]["tool"]["driver"]["rules"]
    assert all(r["defaultConfiguration"]["level"] == "warning" for r in rules)
    assert len(filter_by_level(findings, "error")) == 1

@pytest.mark.parametrize("kind", ["pass", "notApplicable", "informational"])
def test_kind_other_than_fail_is_none(kind):
    """A passing compliance check must not inherit its rule's error level."""
    run = {"tool": {"driver": {"rules": [{"id": "r", "defaultConfiguration": {"level": "error"}}]}}}
    assert resolve_level({"ruleId": "r", "kind": kind}, run) == "none"
    assert resolve_level({"ruleId": "r", "kind": "fail"}, run) == "error"

@pytest.mark.parametrize("kind", [None, "fail"])
def test_null_or_fail_kind_resolves_from_the_rule(kind):
    """SARIF's `kind` defaults to "fail", and the jq gate coalesces null with `// "fail"`.
    `.get("kind", "fail")` would instead read an explicit null and hide the error as
    "none", so the resolver must coalesce null to "fail" to agree with the jq gate."""
    run = {"tool": {"driver": {"rules": [{"id": "r", "defaultConfiguration": {"level": "error"}}]}}}
    assert resolve_level({"ruleId": "r", "kind": kind}, run) == "error"

def test_unmatched_rule_falls_back_to_sarif_default():
    run = {"tool": {"driver": {"name": "tool-with-no-rule-metadata"}}}
    assert resolve_level({"ruleId": "r"}, run) == "warning"
    assert find_rule({"ruleId": "r"}, run) is None

@pytest.mark.parametrize("index", [9, -1])
def test_rule_index_outside_the_array_falls_back_to_rule_id(index):
    """-1 is SARIF's "no rule", and it is the dangerous one: `$rules[-1]` in jq is the
    last rule, so an unguarded index labels the result with that rule's severity."""
    run = {
        "tool": {
            "driver": {
                "rules": [
                    {"id": "r", "defaultConfiguration": {"level": "note"}},
                    {"id": "last", "defaultConfiguration": {"level": "error"}},
                ]
            }
        }
    }
    assert resolve_level({"ruleId": "r", "ruleIndex": index}, run) == "note"

def test_fingerprint_separates_identical_findings_in_different_directories():
    """Hashing the basename alone made these one finding, so the second was discarded."""
    assert compute_fingerprint(result_at("app/auth/login.py")) != compute_fingerprint(
        result_at("app/admin/login.py")
    )

def test_deduplicate_keeps_a_finding_from_each_directory():
    sarif = {
        "version": "2.1.0",
        "runs": [
            {
                "tool": {"driver": {"name": "CodeQL"}},
                "results": [result_at("app/auth/login.py"), result_at("app/admin/login.py")],
            }
        ],
    }
    assert len(deduplicate(extract_findings(sarif))) == 2

def test_fingerprint_ignores_uri_scheme_and_percent_encoding():
    assert compute_fingerprint(result_at("file:///src/a%20b.py")) == compute_fingerprint(
        result_at("/src/a b.py")
    )

def test_fingerprint_still_matches_the_same_finding_twice():
    assert compute_fingerprint(result_at("app/auth/login.py")) == compute_fingerprint(
        result_at("app/auth/login.py")
    )

def result_at(uri: str) -> dict:
    return {
        "ruleId": "py/sql-injection",
        "message": {"text": "This query depends on a user-provided value."},
        "locations": [
            {"physicalLocation": {"artifactLocation": {"uri": uri}, "region": {"startLine": 42}}}
        ],
    }
