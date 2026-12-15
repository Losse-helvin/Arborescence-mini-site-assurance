#!/usr/bin/env python3
"""Preview server for the four validation pages.

Unbuilt routes from the source tree get a temporary, noindex explanation so
navigation can be explored without generating the remaining 107 pages before
editorial/design approval.
"""
from __future__ import annotations

import argparse
from html import escape
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from build import BY_ID, BY_URL, DATA, PAGES, ROOT, page_path


DEMO_IDS = (
    "accueil",
    "assurances",
    "assurances-multirisque-pro-locaux-professionnels-local-commercial",
    "contact-diagnostic-assurances",
)


class PreviewHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        path = urlsplit(self.path).path
        page = BY_URL.get(path)
        if page:
            target = page_path(page)
            if target.is_file():
                self.send_page_file(target)
            else:
                self.send_preview_placeholder(page)
            return
        # The workbook URLs are exact and have no trailing slash except "/".
        # Do not let SimpleHTTPRequestHandler redirect a folder URL to a new slug.
        route = path.rstrip("/") or "/"
        if path != route and route in BY_URL:
            self.send_error(404, "URL non présente dans la colonne E")
            return
        super().do_GET()

    def do_HEAD(self):
        path = urlsplit(self.path).path
        page = BY_URL.get(path)
        if page:
            target = page_path(page)
            if not target.is_file():
                self.send_response(404)
                self.end_headers()
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(target.stat().st_size))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            return
        super().do_HEAD()

    def send_page_file(self, target):
        payload = target.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(payload)

    def send_preview_placeholder(self, page):
        label = page.get(f'l{page["depth"]}') or page.get("l4") or page.get("l3") or page.get("l2") or page.get("l1")
        link_rows = []
        for pid in DEMO_IDS:
            target = BY_ID[pid]
            target_label = target.get("l" + str(target["depth"])) or target["l4"] or target["l3"] or target["l2"] or target["l1"]
            link_rows.append(
                f'<li><a href="{escape(target["url"], quote=True)}">{escape(target_label)}</a></li>'
            )
        links = "".join(link_rows)
        html = (
            '<!doctype html><html lang="fr"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<meta name="robots" content="noindex,nofollow">'
            '<title>Maquette à valider — Comparateur Pro</title>'
            '<link rel="stylesheet" href="/css/tokens.css"><link rel="stylesheet" href="/css/base.css">'
            '<link rel="stylesheet" href="/css/components.css"></head><body>'
            '<header class="site-header"><div class="wrap header__inner">'
            f'<a class="brand" href="{escape(BY_ID["accueil"]["url"], quote=True)}"><img src="/img/logo-comparateur-pro.png" alt="Comparateur Pro" width="168" height="36"></a>'
            '</div></header><main class="wrap" style="padding-block:4rem">'
            '<p class="section-kicker">Aperçu de validation · navigation de démonstration</p>'
            f'<h1>{escape(label)}</h1>'
            '<div class="note" style="margin-block:2rem"><span class="note__label">Page non générée</span>'
            '<p>Cette URL appartient bien à l’arborescence source. Son contenu sera produit après validation des quatre pages de démonstration.</p>'
            '<p style="margin-top:1rem">La page temporaire ne remplace pas l’URL et ne fait pas partie du livrable final.</p></div>'
            '<h2>Revenir aux maquettes</h2><ul class="index-list">' + links + '</ul>'
            '</main></body></html>'
        ).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(html)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(html)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), PreviewHandler)
    print(f"Preview: http://{args.host}:{args.port} — 4 pages générées")
    server.serve_forever()


if __name__ == "__main__":
    main()
