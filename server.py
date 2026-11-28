#!/usr/bin/env python3
"""Lokale server: serveert deze map en laat de bewerkmodus routes.js opslaan.

Alleen bedoeld voor lokaal gebruik (zie compose.yaml). Online draait de app als
statische site en bestaat /save niet.
"""
import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
ROUTES = os.path.join(ROOT, "routes.js")
MAX_BYTES = 1_000_000


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def end_headers(self):
        # Nooit cachen, zodat een opgeslagen routes.js direct zichtbaar is.
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_POST(self):
        if self.path != "/save":
            return self.send_error(404)
        # application/json dwingt bij andere websites een CORS-preflight af, die
        # hier niet beantwoord wordt: alleen de eigen pagina kan dus opslaan.
        if self.headers.get("Content-Type", "").split(";")[0].strip() != "application/json":
            return self.send_error(415)
        length = int(self.headers.get("Content-Length") or 0)
        if not 0 < length <= MAX_BYTES:
            return self.send_error(413)
        try:
            data = json.loads(self.rfile.read(length))
            if not isinstance(data.get("home"), list) or not isinstance(data.get("routes"), list):
                raise ValueError
        except (ValueError, AttributeError):
            return self.send_error(400, "Ongeldige routegegevens")
        # Bestaand bestand overschrijven (niet vervangen), zodat de eigenaar gelijk blijft.
        with open(ROUTES, "w", encoding="utf-8") as f:
            f.write("window.ROUTE_DATA = " + json.dumps(data, indent=2, ensure_ascii=False) + ";\n")
        self.send_response(204)
        self.end_headers()


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
