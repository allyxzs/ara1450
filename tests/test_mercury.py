import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from datetime import date, timedelta
from mercury_sun.core import mercury_state, plan, demo, kepler_E, next_transit
from mercury_sun.web import PAGE
from mercury_sun.server import make_server
ROOT = os.path.join(os.path.dirname(__file__), "..")
class Core(unittest.TestCase):
    def test_kepler_residual(self):
        import math
        for m in (0.1, 1.0, 3.0, 5.5):
            E = kepler_E(m); self.assertAlmostEqual(E - 0.20563593*math.sin(E), m, places=9)
    def test_elongation_never_exceeds_max(self):
        for i in range(0, 400, 7):
            s = mercury_state(date(2026,1,1)+timedelta(days=i))
            self.assertLessEqual(s["elongation_deg"], 28.5)
            self.assertTrue(0 <= s["phase_pct"] <= 100)
            self.assertTrue(0.30 < s["distance_au"] < 0.47)
    def test_next_transit(self):
        self.assertEqual(next_transit(date(2026,12,18)), "2032-11-13")
    def test_plan_and_demo(self):
        r = demo(); self.assertIn(r["verdict"], ("glare","morning","evening","excellent"))
        self.assertIn("next_elongation", r)
        with self.assertRaises(ValueError): plan({"date":"2026-12-18","days":9999})
    def test_i18n_parity(self):
        m = re.search(r"const I18N = (\{.*?\});", PAGE, re.S)
        d = json.loads(m.group(1))
        self.assertEqual(set(d), {"en","pt","es"})
        self.assertEqual(set(d["en"]), set(d["pt"])); self.assertEqual(set(d["en"]), set(d["es"]))
        self.assertIn('data-lang="pt"', PAGE); self.assertIn("localStorage", PAGE)
    def test_readmes_link(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            txt = open(os.path.join(ROOT,f),encoding="utf-8").read()
            self.assertIn("assets/demo.gif", txt)
        self.assertIn("README.pt-BR.md", open(os.path.join(ROOT,"README.md"),encoding="utf-8").read())
    def test_health(self):
        srv = make_server(0); t = threading.Thread(target=srv.serve_forever, daemon=True); t.start()
        try:
            port = srv.server_address[1]
            data = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health", timeout=5))
            self.assertEqual(data, {"ok": True, "agente": "ara1450", "porta": 14500})
        finally: srv.shutdown()
if __name__ == "__main__": unittest.main()
