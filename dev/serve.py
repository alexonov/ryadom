"""Local test server: serves the page and forwards /api/* to Gemini with the key added here.

Run: python3 dev/serve.py   then open http://localhost:8787/?dev
The key never reaches the browser. Listens on this Mac only.
"""
import ssl
import urllib.error
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

KEY = (Path.home() / ".config/gemini/api_key").read_text().strip()
UPSTREAM = "https://generativelanguage.googleapis.com/v1beta/openai"
ROOT = Path(__file__).resolve().parent.parent
TLS = ssl.create_default_context(cafile="/etc/ssl/cert.pem")


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_POST(self) -> None:
        if self.path != "/api/chat/completions":
            return self.send_error(404)
        body = self.rfile.read(int(self.headers["Content-Length"]))
        request = urllib.request.Request(
            UPSTREAM + "/chat/completions", body,
            {"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"},
        )
        try:
            upstream = urllib.request.urlopen(request, timeout=60, context=TLS)
        except urllib.error.HTTPError as err:
            upstream = err
        self.send_response(upstream.status)
        self.send_header("Content-Type", upstream.headers.get("Content-Type", "text/plain"))
        self.end_headers()
        for line in upstream:
            self.wfile.write(line)
            self.wfile.flush()


ThreadingHTTPServer(("127.0.0.1", 8787), Handler).serve_forever()
