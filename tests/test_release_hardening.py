"""Offline regression checks for release-boundary hardening."""
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

from open_source_metro.compact_profile import render_compact
from open_source_metro.mobile_profile import render_mobile
from open_source_metro.living_network import browser_html, render_svg
from open_source_metro.contribution_calendar import normalise_calendar_for_snapshot
from open_source_metro.http_safety import RejectRedirect


def fixture():
    return json.loads((Path(__file__).resolve().parents[1] / "examples/demo-activity.json").read_text(encoding="utf-8"))


def calendar_fixture():
    raw = fixture()
    raw["source"] = "github"
    raw["_calendar"] = {
        "provider": "github-graphql",
        "kind": "github-profile-visible-contributions",
        "username": raw["user"]["login"],
        "total_contributions": 3,
        "window_from": "2025-11-16T00:00:00Z",
        "window_to": "2026-11-16T00:00:00Z",
        "days": [{"date": "2026-11-14", "count": 3}, {"date": "2026-11-15", "count": 0}],
    }
    return raw


class ReleaseHardeningTests(unittest.TestCase):
    def test_unknown_day_not_numeric_zero(self):
        for render in (render_compact, render_mobile):
            doc = ET.fromstring(render(calendar_fixture()))
            cells = {e.get("data-date"): e for e in doc.iter() if e.get("data-calendar-status")}
            self.assertEqual(cells["2026-11-15"].get("data-count"), "0")
            self.assertEqual(cells["2026-11-13"].get("data-calendar-status"), "unknown")
            self.assertIsNone(cells["2026-11-13"].get("data-count"))
            self.assertNotEqual(cells["2026-11-13"].get("fill"), cells["2026-11-15"].get("fill"))

    def test_inconsistent_total_and_window_rejected(self):
        raw = calendar_fixture()
        raw["_calendar"]["total_contributions"] = 4
        with self.assertRaises(ValueError):
            normalise_calendar_for_snapshot(raw, {})
        raw = calendar_fixture()
        raw["_calendar"]["days"][0]["date"] = "2025-01-01"
        with self.assertRaises(ValueError):
            normalise_calendar_for_snapshot(raw, {})

    def test_repository_strings_script_safe(self):
        raw = fixture()
        old = raw["repositories"][0]["full_name"]
        name = "sample-dev/<unsafe>&"
        raw["repositories"][0]["full_name"] = name
        for row in raw["activity"]:
            if row["repo_full_name"] == old:
                row["repo_full_name"] = name
        html = browser_html(raw, render_svg(raw))
        self.assertNotIn('"sample-dev/<unsafe>&"', html)
        self.assertIn(r"sample-dev/\u003cunsafe\u003e\u0026", html)

    def test_redirects_rejected(self):
        self.assertIsNone(RejectRedirect().redirect_request(None, None, 302, "", {}, "https://example.com/"))
