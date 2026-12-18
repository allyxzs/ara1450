import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import demo, plan
from .web import PAGE
PORT = 14500
def make_server(port=PORT):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def _send(self, code, body, ctype="application/json"):
            data = body.encode() if isinstance(body, str) else body
            self.send_response(code); self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data))); self.end_headers()
            self.wfile.write(data)
        def do_GET(self):
            if self.path == "/": self._send(200, PAGE, "text/html; charset=utf-8")
            elif self.path == "/api/health": self._send(200, json.dumps({"ok": True, "agente": "ara1450", "porta": PORT}))
            elif self.path == "/api/demo": self._send(200, json.dumps(demo()))
            else: self._send(404, json.dumps({"error": "not found"}))
        def do_POST(self):
            if self.path != "/api/plan": return self._send(404, json.dumps({"error": "not found"}))
            try:
                n = int(self.headers.get("Content-Length", 0))
                payload = json.loads(self.rfile.read(n) or b"{}")
                self._send(200, json.dumps(plan(payload)))
            except Exception as e:
                self._send(400, json.dumps({"error": str(e)}))
    return ThreadingHTTPServer(("127.0.0.1", port), H)
def serve():
    print(f"ARA 1450 at http://127.0.0.1:{PORT}")
    make_server().serve_forever()
