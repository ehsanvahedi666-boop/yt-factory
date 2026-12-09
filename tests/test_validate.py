"""Tests for pipeline/validate.py. The data here is invented test data, not real facts."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pipeline"))

from validate import validate_episode  # noqa: E402


def make_episode(tmp_path, facts, script):
    ep = tmp_path / "001-test-co"
    ep.mkdir()
    (ep / "fact_sheet.json").write_text(json.dumps({"episode": "001-test-co", "company": "Test Co", "facts": facts}))
    (ep / "script.md").write_text(script)
    return ep


def fact(fid, kind="filing", **extra):
    f = {
        "id": fid,
        "claim": "Test Co revenue in FY2020.",
        "value": 100,
        "unit": "USD millions",
        "period": "FY2020",
        "source": {"title": "Test 10-K", "url": "https://example.com/10k", "locator": "p. 42", "kind": kind},
    }
    f.update(extra)
    return f


def test_valid_episode_passes(tmp_path):
    ep = make_episode(tmp_path, [fact("F001")], "Revenue hit $100M [F001].")
    assert validate_episode(ep) == []


def test_missing_fact_reference_fails(tmp_path):
    ep = make_episode(tmp_path, [fact("F001")], "Revenue [F001], then profit [F002].")
    problems = validate_episode(ep)
    assert any("F002" in p for p in problems)


def test_news_source_needs_second_source(tmp_path):
    ep = make_episode(tmp_path, [fact("F001", kind="news")], "[F001]")
    assert any("second_source" in p for p in validate_episode(ep))


def test_news_source_with_second_source_passes(tmp_path):
    second = {"title": "Other report", "url": "https://example.org/r"}
    ep = make_episode(tmp_path, [fact("F001", kind="news", second_source=second)], "[F001]")
    assert validate_episode(ep) == []


def test_duplicate_ids_fail(tmp_path):
    ep = make_episode(tmp_path, [fact("F001"), fact("F001")], "[F001]")
    assert any("duplicate" in p for p in validate_episode(ep))


def test_bad_schema_fails(tmp_path):
    bad = fact("F001")
    del bad["source"]
    ep = make_episode(tmp_path, [bad], "[F001]")
    assert any(p.startswith("schema:") for p in validate_episode(ep))
