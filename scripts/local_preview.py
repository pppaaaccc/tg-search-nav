#!/usr/bin/env python3
"""Zero-dependency local preview server for tg-search-nav (static site + /go/[slug] redirect simulation)."""

import http.server
import json
import os
import pathlib
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUBLIC_DIR = ROOT / "public"
TOOLS_PATH = PUBLIC_DIR / "data" / "tools.json"
PORT = int(os.environ.get("PORT", "18788"))


class PreviewHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PUBLIC_DIR), **kwargs)

    def do_GET(self):
        parsed = urllib.parse.urlsplit(self.path)
        if parsed.path.startswith("/go/"):
            self._handle_go(parsed)
            return
        super().do_GET()

    def _handle_go(self, parsed):
        slug = urllib.parse.unquote(parsed.path[len("/go/"):]).strip().lower()
        qs = urllib.parse.parse_qs(parsed.query)
        src = (qs.get("src") or ["direct"])[0]

        tools_data = json.loads(TOOLS_PATH.read_text(encoding="utf-8"))
        tool = next(
            (t for t in tools_data.get("tools", []) if str(t.get("slug", "")).lower() == slug),
            None,
        )

        if not tool or tool.get("status") == "down":
            self._redirect("/?notice=unavailable")
            return

        target = tool.get("targetUrl", "")
        if not target or "REPLACE_WITH_YOUR_" in target:
            self._redirect("/?notice=unconfigured")
            return

        print(json.dumps({"event": "local_affiliate_redirect", "slug": slug, "src": src, "target": target}, ensure_ascii=False))
        self._redirect(target)

    def _redirect(self, location: str):
        self.send_response(302)
        self.send_header("Location", location)
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Robots-Tag", "noindex, nofollow")
        self.end_headers()


def main():
    with http.server.ThreadingHTTPServer(("127.0.0.1", PORT), PreviewHandler) as httpd:
        print(f"Local preview running at http://127.0.0.1:{PORT}", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
