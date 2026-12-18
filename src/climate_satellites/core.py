"""Core of ARA 1462 Climate Satellites Atlas.

Educational atlas of well-known Earth-observing / climate missions.
Figures are rounded public-domain summaries (agency, main variable,
orbit type, nominal altitude, nominal revisit, launch year) for
learning and comparison -- not operational mission data.
Reference date is fixed at 2026-12-18 so the demo is deterministic.
"""
import html
import math
from collections import Counter
from statistics import median

REFERENCE_DATE = "2026-12-18"
REFERENCE_YEAR = 2026
VARIABLES = {"land", "ocean", "ice", "atmosphere", "gravity", "soil", "weather"}
ORBITS = {"sun-synchronous", "geostationary", "low Earth"}
# Target revisit (days) used only for the simple gap report below.
REVISIT_TARGET_DAYS = 3.0


def validate(missions):
    if not missions:
        raise ValueError("no missions")
    seen = set()
    for m in missions:
        name = m.get("name")
        if not name:
            raise ValueError("mission without name")
        if name in seen:
            raise ValueError(f"duplicate mission: {name}")
        seen.add(name)
        if not m.get("agency"):
            raise ValueError(f"mission without agency: {name}")
        if m.get("variable") not in VARIABLES:
            raise ValueError(f"unknown variable: {m.get('variable')}")
        if m.get("orbit") not in ORBITS:
            raise ValueError(f"unknown orbit: {m.get('orbit')}")
        if float(m["altitude_km"]) <= 0:
            raise ValueError(f"bad altitude: {name}")
        if float(m["revisit_days"]) <= 0:
            raise ValueError(f"bad revisit: {name}")
        year = int(m["launch_year"])
        if not (1957 <= year <= REFERENCE_YEAR):
            raise ValueError(f"bad launch year: {name}")


def mission_age_years(mission, reference_year=REFERENCE_YEAR):
    """Whole years between launch year and the fixed reference year.

    Only the launch year is catalogued, so this is an approximation
    (a mission launched late in its year may be almost a year younger).
    """
    return int(reference_year) - int(mission["launch_year"])


def filter_missions(missions, variable=None, agency=None, orbit=None):
    validate(missions)
    return [dict(m, age_years=mission_age_years(m))
            for m in sorted(missions, key=lambda x: (int(x["launch_year"]), x["name"]))
            if (not variable or m["variable"] == variable)
            and (not agency or m["agency"] == agency)
            and (not orbit or m["orbit"] == orbit)]


def revisit_gaps(missions, target_days=REVISIT_TARGET_DAYS):
    """Variables whose fastest mission still revisits slower than target.

    Returns one entry per such variable (plus variables with no mission
    at all, flagged with fastest_revisit_days=None), sorted by gap size.
    """
    validate(missions)
    gaps = []
    for var in sorted(VARIABLES):
        revisits = [float(m["revisit_days"]) for m in missions if m["variable"] == var]
        if not revisits:
            gaps.append({"variable": var, "fastest_revisit_days": None,
                         "target_days": target_days, "gap_days": None,
                         "reason": "no mission"})
        elif min(revisits) > target_days:
            gaps.append({"variable": var, "fastest_revisit_days": min(revisits),
                         "target_days": target_days,
                         "gap_days": round(min(revisits) - target_days, 2),
                         "reason": "slow revisit"})
    gaps.sort(key=lambda g: (g["gap_days"] is not None, -(g["gap_days"] or 0), g["variable"]))
    return gaps


def coverage_score(missions):
    """Simple documented coverage score, 0-100 (educational, not official).

    score = 50 * (distinct canonical variables covered / 7)
          + 30 * (share of missions launched in 2010 or later)
          + 20 * (share of missions revisiting in 16 days or less)
    """
    validate(missions)
    n = len(missions)
    variables = len({m["variable"] for m in missions}) / len(VARIABLES)
    fresh = sum(1 for m in missions if int(m["launch_year"]) >= 2010) / n
    frequent = sum(1 for m in missions if float(m["revisit_days"]) <= 16) / n
    return round(50 * variables + 30 * fresh + 20 * frequent, 1)


def analyze(missions):
    validate(missions)
    ordered = filter_missions(missions)
    by_variable = dict(sorted(Counter(m["variable"] for m in missions).items()))
    by_agency = dict(sorted(Counter(m["agency"] for m in missions).items()))
    by_orbit = dict(sorted(Counter(m["orbit"] for m in missions).items()))
    oldest = min(ordered, key=lambda m: (int(m["launch_year"]), m["name"]))
    newest = max(ordered, key=lambda m: (int(m["launch_year"]), m["name"]))
    return {
        "agent": "ara1462",
        "reference_date": REFERENCE_DATE,
        "count": len(missions),
        "by_variable": by_variable,
        "by_agency": by_agency,
        "by_orbit": by_orbit,
        "variables_covered": len(by_variable),
        "variables_total": len(VARIABLES),
        "median_altitude_km": median([float(m["altitude_km"]) for m in missions]),
        "oldest": {"name": oldest["name"], "launch_year": int(oldest["launch_year"]),
                   "age_years": oldest["age_years"]},
        "newest": {"name": newest["name"], "launch_year": int(newest["launch_year"]),
                   "age_years": newest["age_years"]},
        "coverage_score": coverage_score(missions),
        "revisit_gaps": revisit_gaps(missions),
        "missions": ordered,
    }


def demo_missions():
    """Well-known real missions; rounded nominal figures, launch year only.

    Geostationary weather satellites image the full disk in minutes, so
    their nominal revisit is shown as 0.01 days (~15 minutes).
    """
    rows = [
        ("Terra", "NASA", "land", "sun-synchronous", 705, 16, 1999),
        ("Aqua", "NASA", "atmosphere", "sun-synchronous", 705, 16, 2002),
        ("SMOS", "ESA", "soil", "sun-synchronous", 758, 3, 2009),
        ("CryoSat-2", "ESA", "ice", "sun-synchronous", 717, 369, 2010),
        ("Landsat 8", "NASA", "land", "sun-synchronous", 705, 16, 2013),
        ("Sentinel-1", "ESA", "land", "sun-synchronous", 693, 12, 2014),
        ("Sentinel-2", "ESA", "land", "sun-synchronous", 786, 5, 2015),
        ("Sentinel-3", "ESA", "ocean", "sun-synchronous", 815, 27, 2016),
        ("GOES-16", "NOAA", "weather", "geostationary", 35786, 0.01, 2016),
        ("Himawari-9", "JMA", "weather", "geostationary", 35786, 0.01, 2016),
        ("ICESat-2", "NASA", "ice", "low Earth", 496, 91, 2018),
        ("GRACE-FO", "NASA", "gravity", "low Earth", 490, 30, 2018),
        ("Sentinel-6", "ESA", "ocean", "low Earth", 1336, 10, 2020),
        ("Landsat 9", "NASA", "land", "sun-synchronous", 705, 16, 2021),
    ]
    return [{"name": n, "agency": a, "variable": v, "orbit": o,
             "altitude_km": alt, "revisit_days": rev, "launch_year": y}
            for n, a, v, o, alt, rev, y in rows]


def chart_svg(missions):
    """Deterministic scatter: launch year (x) vs altitude km, log scale (y)."""
    s = analyze(missions)
    ordered = s["missions"]
    years = [int(m["launch_year"]) for m in ordered]
    y0, y1 = min(years) - 2, max(years) + 2
    lo, hi = math.log10(400), math.log10(40000)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" '
           'aria-label="Climate missions by launch year and altitude">',
           '<rect width="880" height="460" fill="#04140b"/>',
           '<text x="40" y="46" font-family="monospace" font-size="23" font-weight="700" '
           'fill="#ecfdf5">ARA 1462 — Orbiting sentinels: launch year vs altitude</text>',
           '<text x="40" y="72" font-family="monospace" font-size="13" fill="#86efac">'
           'altitude km (log scale) · reference 2026-12-18 · educational atlas</text>']
    for alt in (500, 1000, 10000, 35786):
        y = 400 - (math.log10(alt) - lo) / (hi - lo) * 300
        out.append(f'<line x1="80" y1="{y:.1f}" x2="840" y2="{y:.1f}" stroke="#14532d" stroke-width="1"/>')
        out.append(f'<text x="8" y="{y + 4:.1f}" font-family="monospace" font-size="12" fill="#86efac">{alt}</text>')
    for i, m in enumerate(ordered):
        x = 90 + (int(m["launch_year"]) - y0) / (y1 - y0) * 730
        y = 400 - (math.log10(float(m["altitude_km"])) - lo) / (hi - lo) * 300
        # deterministic label side to reduce overlap at the 705 km band
        dy = -14 if i % 2 == 0 else 24
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#4ade80" stroke="#ffffff" stroke-width="2"/>')
        out.append(f'<text x="{x - 34:.1f}" y="{y + dy:.1f}" font-family="monospace" font-size="12" '
                   f'fill="#bbf7d0">{html.escape(m["name"])}</text>')
        out.append(f'<text x="{x - 16:.1f}" y="432" font-family="monospace" font-size="12" '
                   f'fill="#86efac">{int(m["launch_year"])}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
