import argparse
import json
import sys

from .core import analyze, chart_svg, demo_missions
from .server import serve

TITLES = {
    "en": "ARA 1462 — Climate Satellites Atlas (demo, reference 2026-12-18)",
    "pt": "ARA 1462 — Atlas de Satélites do Clima (demo, referência 2026-12-18)",
    "es": "ARA 1462 — Atlas de Satélites del Clima (demo, referencia 2026-12-18)",
}
SUMMARY = {
    "en": "{count} missions · {variables_covered}/{variables_total} variables · "
          "coverage score {coverage_score}/100 · median altitude {median_altitude_km} km",
    "pt": "{count} missões · {variables_covered}/{variables_total} variáveis · "
          "pontuação de cobertura {coverage_score}/100 · altitude mediana {median_altitude_km} km",
    "es": "{count} misiones · {variables_covered}/{variables_total} variables · "
          "puntuación de cobertura {coverage_score}/100 · altitud mediana {median_altitude_km} km",
}


def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for m in summary["missions"]:
        print(f"- {m['name']:<12} {m['agency']:<5} {m['variable']:<11} {m['orbit']:<17} "
              f"{float(m['altitude_km']):>7.0f} km  revisit {float(m['revisit_days']):>6g} d  "
              f"{int(m['launch_year'])}  age {m['age_years']} y")
    print(SUMMARY.get(lang, SUMMARY["en"]).format(**summary))
    gaps = ", ".join(f"{g['variable']} ({g['fastest_revisit_days']} d)"
                     for g in summary["revisit_gaps"])
    print(f"revisit gaps vs {3:g} d target: {gaps or 'none'}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1462 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1462")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "atlas", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_missions()), a.lang)
        return 0
    if a.cmd == "atlas":
        if not a.arg:
            print("usage: ara1462 atlas exemplo/missoes.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["missions"]), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_missions()))
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
