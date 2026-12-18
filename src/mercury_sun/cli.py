import json, sys
from . import __version__
from .core import demo, plan, grafico_svg
LABELS = {
 "en": ["Mercury and the Sun", "elongation", "phase", "next greatest elongation", "next transit"],
 "pt": ["Mercúrio e o Sol", "elongação", "fase", "próxima maior elongação", "próximo trânsito"],
 "es": ["Mercurio y el Sol", "elongación", "fase", "próxima mayor elongación", "próximo tránsito"],
}
def show(r, lang="en"):
    L = LABELS.get(lang, LABELS["en"])
    print(f"ARA 1450 · {L[0]} — {r['date']}")
    print(f"  {L[1]}: {r['elongation_deg']}° ({r['side']}) · {L[2]}: {r['phase_pct']}%")
    print(f"  Sun {r['distance_au']} AU · Earth {r['earth_distance_au']} AU · disc {r['angular_diameter_arcsec']} arcsec")
    print(f"  {L[3]}: {r['next_elongation']}")
    print(f"  {L[4]}: {r['next_transit']}")
def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in argv:
        i = argv.index("--lang"); lang = argv[i+1]; del argv[i:i+2]
    cmd = argv[0] if argv else "demo"
    if cmd == "--version": print(__version__); return 0
    if cmd == "demo": show(demo(), lang); return 0
    if cmd == "plan":
        with open(argv[1], encoding="utf-8") as f: show(plan(json.load(f)), lang)
        return 0
    if cmd == "grafico":
        path = argv[1] if len(argv) > 1 else "assets/grafico.svg"
        with open(path, "w", encoding="utf-8") as f: f.write(grafico_svg())
        print(path); return 0
    if cmd == "serve":
        from .server import serve; serve(); return 0
    print("usage: ara1450 [demo|plan FILE|grafico [PATH]|serve|--version] [--lang en|pt|es]", file=sys.stderr)
    return 2
