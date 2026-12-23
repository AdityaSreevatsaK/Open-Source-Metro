"""Offline checks for the integrated network design candidate."""
from collections import Counter
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import importlib.util
import json
import re
import unittest
import xml.etree.ElementTree as ET

from open_source_metro.compact_profile import COLOURS, compact_plan
from open_source_metro.mobile_profile import mobile_plan
from open_source_metro.network_motion import animate, enlarge_text
from open_source_metro.network_profile import render_network
from open_source_metro.profile_cli import export_profile

FIXTURE = Path(__file__).resolve().parents[1] / "examples/demo-activity.json"


def fixture():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def cells(root):
    return [e for e in root.iter() if e.get("class") == "network-day"]


class NetworkProfileTests(unittest.TestCase):
    def test_station_and_shared_week_provenance(self):
        for layout, plan_builder in (("compact", compact_plan), ("mobile", mobile_plan)):
            raw = fixture()
            p = plan_builder(raw)
            expected = {(r["repo"]["full_name"], str(s["week"]), s["kind"])
                        for r in p["routes"] for s in r["stations"]}
            shared = Counter(w for r in p["routes"] for w in r["weeks"])
            for theme in ("midnight", "paper"):
                svg = render_network(raw, layout=layout, theme=theme)
                root = ET.fromstring(svg)
                stations = [x for x in root.iter() if x.get("class") == "network-station"]
                actual = {(x.get("data-repo"), x.get("data-week"), x.get("data-kind")) for x in stations}
                self.assertEqual(actual, expected)
                self.assertEqual(len(actual), len(stations))
                self.assertEqual({int(x.get("data-week")): int(x.get("data-repos"))
                                  for x in root.iter() if x.get("class") == "network-interchange"},
                                 {w:n for w,n in shared.items() if n>=2})
                self.assertIn("not a dependency", svg)
                self.assertEqual(render_network(raw, layout=layout, theme=theme), svg)

    def test_adaptive_height_and_legend_clearance(self):
        raw = fixture()
        sparse = deepcopy(raw)
        sparse["repositories"] = []
        sparse["activity"] = []
        for layout in ("compact", "mobile"):
            dense = ET.fromstring(render_network(raw, layout=layout))
            empty = ET.fromstring(render_network(sparse, layout=layout))
            self.assertLess(int(empty.get("height")), int(dense.get("height")))
            day_bottom = max(float(e.get("y"))+float(e.get("height")) for e in cells(dense))
            legend = next(e for e in dense.iter() if (e.text or "").startswith("Blank ="))
            self.assertGreater(float(legend.get("y")), day_bottom+12)

    def test_graphql_counts_are_independent_and_unknown_distinct(self):
        raw = fixture()
        raw["source"] = "github"
        raw["_calendar"] = {"provider": "github-graphql", "kind": "github-profile-visible-contributions",
            "username": raw["user"]["login"], "total_contributions": 3,
            "window_from": "2025-11-16T00:00:00Z", "window_to": "2026-11-16T00:00:00Z",
            "days": [{"date": "2026-11-14", "count": 3}, {"date": "2026-11-15", "count": 0}]}
        for layout in ("compact", "mobile"):
            root = ET.fromstring(render_network(raw, layout=layout))
            index = {e.get("data-date"): e for e in cells(root)}
            self.assertEqual(sum(int(e.get("data-count", "0")) for e in cells(root)), 3)
            self.assertEqual(index["2026-11-15"].get("data-count"), "0")
            self.assertIsNone(index["2026-11-13"].get("data-count"))
            self.assertEqual(index["2026-11-13"].get("data-calendar-status"), "unknown")

    def test_day_shades_rank_counts_regardless_of_date_order(self):
        raw = fixture()
        raw["source"] = "github"
        counts = [90, 1, 40, 2, 60, 3, 20, 4]
        raw["_calendar"] = {"provider": "github-graphql", "kind": "github-profile-visible-contributions",
            "username": raw["user"]["login"], "total_contributions": sum(counts),
            "window_from": "2025-11-16T00:00:00Z", "window_to": "2026-11-16T00:00:00Z",
            "days": [{"date": f"2026-11-{day:02}", "count": n} for day, n in enumerate(counts, 1)]}
        for layout in ("compact", "mobile"):
            root = ET.fromstring(render_network(raw, layout=layout))
            fills = {int(e.get("data-count")): e.get("fill") for e in cells(root) if e.get("data-count", "0") != "0"}
            greens = COLOURS["midnight"]["greens"]
            self.assertEqual([greens.index(fills[n])+1 for n in sorted(counts)], [1, 1, 2, 2, 3, 3, 4, 4])

    def test_trains_pause_only_at_observed_stations(self):
        svg = animate(enlarge_text(render_network(fixture()), theme="midnight"), theme="midnight")
        root = ET.fromstring(svg)
        moving = 0
        for train in (e for e in root.iter() if (e.get("class") or "").startswith("metro-train")):
            xs = sorted({float(e.get("data-x")) for e in root.iter() if e.get("class") == "network-station"
                         and e.get("data-repo") == train.get("data-repo")})
            name = train.get("class").split()[1]
            frames = re.search(rf"@keyframes {name}\{{(.*)\}}$", svg, re.M)
            if frames is None:
                self.assertEqual(len(xs), 1)
                continue
            moving += 1
            offsets = [float(v) for v in re.findall(r"translateX\(([-\d.]+)px\)", frames[1])]
            self.assertTrue(all(any(abs(xs[0]+v-x) < 0.01 for x in xs) for v in offsets))
            self.assertEqual(offsets[0], offsets[-1])
        self.assertGreater(moving, 0)

    def test_owner_previews_match_the_builder(self):
        script = FIXTURE.parents[1] / "tools/build_owner_previews.py"
        spec = importlib.util.spec_from_file_location("_owner_previews", script)
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        for name, content in builder.build().items():
            self.assertTrue((builder.OWNER / name).read_text(encoding="utf-8") == content, f"Owner preview drift: {name}")

    def test_mobile_metrics_have_separate_baselines(self):
        root = ET.fromstring(render_network(fixture(), layout="mobile"))
        total = next(e for e in root.iter() if (e.text or "").endswith("observed units"))
        routes = next(e for e in root.iter() if "demo events" in (e.text or ""))
        self.assertGreaterEqual(float(routes.get("y"))-float(total.get("y")), 18)

    def test_replay_only_reveals_observed_stations_and_segments(self):
        from open_source_metro.network_replay import frame_svg
        for layout in ("compact", "mobile"):
            svg = render_network(fixture(), layout=layout)
            last = 15 if layout == "mobile" else 52
            for week in (0, last//2, last):
                root = ET.fromstring(frame_svg(svg, week, layout=layout))
                stations = [x for x in root.iter() if x.get("class")=="network-station"]
                for s in stations:
                    self.assertEqual(s.get("visibility")=="hidden", int(s.get("data-week"))>week)
                for rail in (x for x in root.iter() if x.get("class")=="network-track"):
                    self.assertEqual(rail.get("visibility")=="hidden", int(rail.get("data-to-week"))>week)
                for train in (x for x in root.iter() if x.get("class")=="network-train"):
                    expected = max(int(s.get("data-week")) for s in stations
                                   if s.get("data-repo")==train.get("data-repo") and int(s.get("data-week"))<=week)
                    self.assertEqual(int(train.get("data-week")), expected)

    def test_opt_in_export(self):
        with TemporaryDirectory() as tmp:
            export_profile(fixture(), Path(tmp), design="network")
            for name in ("profile-compact.svg", "profile-mobile.svg"):
                self.assertEqual(ET.parse(Path(tmp)/name).getroot().get("data-design"), "network")

    def test_untrusted_name_escaped(self):
        raw = fixture()
        raw["repositories"][0]["name"] = "<unsafe>&"
        svg = render_network(raw)
        ET.fromstring(svg)
        self.assertIn("&lt;unsafe&gt;&amp;", svg)
        self.assertNotIn("<unsafe>", svg)
