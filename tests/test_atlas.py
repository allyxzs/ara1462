import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from climate_satellites.core import (analyze, chart_svg, coverage_score,
                                     demo_missions, filter_missions,
                                     mission_age_years, revisit_gaps)
from climate_satellites.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestAtlas(unittest.TestCase):
    def test_demo_summary(self):
        s = analyze(demo_missions())
        self.assertEqual(s["agent"], "ara1462")
        self.assertEqual(s["reference_date"], "2026-12-18")
        self.assertEqual(s["count"], 14)
        self.assertEqual(s["variables_covered"], 7)
        self.assertEqual(s["by_agency"], {"ESA": 6, "JMA": 1, "NASA": 6, "NOAA": 1})
        self.assertEqual(s["by_orbit"], {"geostationary": 2, "low Earth": 3,
                                         "sun-synchronous": 9})
        self.assertEqual(s["by_variable"]["land"], 5)
        self.assertEqual(s["median_altitude_km"], 711.0)
        self.assertEqual(s["coverage_score"], 87.9)

    def test_oldest_newest_and_age(self):
        s = analyze(demo_missions())
        self.assertEqual(s["oldest"], {"name": "Terra", "launch_year": 1999, "age_years": 27})
        self.assertEqual(s["newest"], {"name": "Landsat 9", "launch_year": 2021, "age_years": 5})
        self.assertEqual(mission_age_years({"launch_year": 2020}), 6)

    def test_filters(self):
        ms = demo_missions()
        self.assertEqual([m["name"] for m in filter_missions(ms, variable="ocean")],
                         ["Sentinel-3", "Sentinel-6"])
        self.assertEqual(len(filter_missions(ms, agency="ESA")), 6)
        self.assertEqual(len(filter_missions(ms, orbit="geostationary")), 2)
        self.assertEqual([m["name"] for m in
                          filter_missions(ms, variable="land", agency="NASA")],
                         ["Terra", "Landsat 8", "Landsat 9"])
        self.assertEqual(filter_missions(ms, variable="land", agency="JMA"), [])

    def test_revisit_gaps(self):
        gaps = revisit_gaps(demo_missions())
        self.assertEqual([(g["variable"], g["fastest_revisit_days"]) for g in gaps],
                         [("ice", 91), ("gravity", 30), ("atmosphere", 16),
                          ("ocean", 10), ("land", 5)])
        self.assertEqual(gaps[0]["gap_days"], 88)
        only_land = [m for m in demo_missions() if m["variable"] == "land"]
        missing = [g for g in revisit_gaps(only_land) if g["reason"] == "no mission"]
        self.assertEqual(len(missing), 6)

    def test_coverage_score_formula(self):
        one = [{"name": "X", "agency": "ESA", "variable": "land",
                "orbit": "low Earth", "altitude_km": 500,
                "revisit_days": 1, "launch_year": 2020}]
        # 50/7 + 30 + 20 = 57.1
        self.assertEqual(coverage_score(one), 57.1)

    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze([])
        base = demo_missions()[0]
        for bad in (dict(base, variable="clouds"), dict(base, orbit="polar-ish"),
                    dict(base, altitude_km=0), dict(base, revisit_days=0),
                    dict(base, launch_year=2030), dict(base, agency="")):
            with self.assertRaises(ValueError):
                analyze([bad])
        with self.assertRaises(ValueError):
            analyze([base, dict(base)])

    def test_chart_deterministic(self):
        svg = chart_svg(demo_missions())
        self.assertEqual(svg, chart_svg(demo_missions()))
        for name in ("Landsat 9", "Sentinel-6", "GOES-16", "GRACE-FO"):
            self.assertIn(name, svg)
        self.assertIn("#4ade80", svg)

    def test_trilingual_page(self):
        for needle in ("en:{", "pt:{", "es:{", "localStorage", "ara1462-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "#4ade80"):
            self.assertIn(needle, PAGE)
        # Equivalent i18n key sets in the three dictionaries.
        dicts = {}
        for lang in ("en", "pt", "es"):
            m = re.search(lang + r":\{(.*?)\}(?:,|\};)", PAGE, re.S)
            self.assertIsNotNone(m, lang)
            dicts[lang] = set(re.findall(r'(?<![A-Za-z])(\w+):"', m.group(1)))
        self.assertEqual(dicts["en"], dicts["pt"])
        self.assertEqual(dicts["en"], dicts["es"])
        self.assertGreaterEqual(len(dicts["en"]), 25)

    def test_readmes(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg",
                         "127.0.0.1:14620"):
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/missoes.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh)["missions"])["count"], 14)

    def test_assets_exist(self):
        for f in ("assets/logo.svg", "assets/print.png", "assets/demo.gif",
                  "assets/grafico.svg"):
            self.assertTrue(os.path.getsize(os.path.join(ROOT, f)) > 0, f)
        with open(os.path.join(ROOT, "assets/grafico.svg"), encoding="utf-8") as fh:
            self.assertEqual(fh.read(), chart_svg(demo_missions()))


if __name__ == "__main__":
    unittest.main()
