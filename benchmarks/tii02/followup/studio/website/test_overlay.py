# SPDX-License-Identifier: Apache-2.0
"""Static and loopback HTTP checks; explicitly not browser rendering QA."""
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import hashlib
import json
from pathlib import Path
import re
import sys
import threading
from urllib.parse import urlsplit
from urllib.request import urlopen


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Html(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.tags, self.ids, self.csp = [], [], [], []
    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        for attr in ("href", "src"):
            if attr in a:
                self.links.append((tag, attr, a[attr]))
        if a.get("http-equiv", "").lower() == "content-security-policy":
            self.csp.append(a["content"])


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass


def check(out):
    manifest = {}
    for line in (out / "SHA256SUMS").read_text().splitlines():
        hash_, file = line.split("  ", 1)
        assert not file.startswith("/") and ".." not in Path(file).parts
        assert file not in manifest
        manifest[file] = hash_
        assert digest(out / file) == hash_
    assert set(manifest) == {p.relative_to(out).as_posix()
                             for p in out.rglob("*") if p.is_file()
                             and p.name != "SHA256SUMS"}
    site = out / "site"
    root = site / "e7q"
    expected = {"index.html", "style.css", "pilot/index.html", "studio/index.html"}
    assert {p.relative_to(root).as_posix() for p in root.rglob("*")
            if p.is_file()} == expected
    assert digest(root / "studio/index.html") == "4b210f405daa12c134b3223b9f7b9351260a473225de7a77a300f3a233646959"
    html = (root / "studio/index.html").read_text()
    data = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', html, re.S)[1])
    rows = [json.loads(c["packet"])["row"] for c in data["cases"]]
    for c in data["cases"]:
        assert hashlib.sha256(c["packet"].encode()).hexdigest() == c["packet_sha256"]
    assert abs(rows[0]["score"] - 0.94140625) < 1e-10
    assert abs(rows[1]["score"] - 0.90234375) < 1e-10
    assert rows[0]["score_published"] is not None
    assert rows[1]["score_published"] is None
    assert rows[2]["status"] == "BLOCKED" and rows[2].get("score") is None
    for name in ("index.html", "pilot/index.html", "studio/index.html"):
        p = root / name
        text = p.read_text()
        parser = Html()
        parser.feed(text)
        assert len(parser.ids) == len(set(parser.ids))
        assert not set(parser.tags) & {"form", "iframe", "object", "embed"}
        assert parser.csp and "connect-src 'none'" in parser.csp[0]
        if name != "studio/index.html":
            assert "script" not in parser.tags
            assert "7,500" not in text and "3,750" not in text and "EUR" not in text
        for tag, attr, href in parser.links:
            url = urlsplit(href)
            if url.scheme:
                assert tag == "a" and attr == "href" and url.scheme in {"https", "mailto"}
            elif url.path:
                dst = (p.parent / url.path).resolve()
                assert dst.is_relative_to(root.resolve()) and dst.is_file(), (name, href)
            elif url.fragment:
                assert url.fragment in parser.ids
    index = (root / "index.html").read_text()
    assert "0.9414" in index and "0.9023" in index and "20/20" in index
    assert "no greater detection power" in index and "independent-host reproduction remain open" in index
    pilot = (root / "pilot/index.html").read_text()
    assert "Up to 12" in pilot and "4 qubits / 2,048 operations" in pilot
    assert "Production integration is blocked" in pilot
    handler = lambda *a, **k: Quiet(*a, directory=str(site), **k)
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            for route, file, kind in [
                ("/e7q/", "index.html", "text/html"),
                ("/e7q/studio/", "studio/index.html", "text/html"),
                ("/e7q/pilot/", "pilot/index.html", "text/html"),
                ("/e7q/style.css", "style.css", "text/css"),
            ]:
                with urlopen(f"http://127.0.0.1:{server.server_port}{route}", timeout=5) as r:
                    assert r.status == 200 and r.headers.get_content_type() == kind
                    assert r.read() == (root / file).read_bytes()
        finally:
            server.shutdown()
            thread.join()
    print("PASS: complete manifest, strict overlay allowlist, exact 3 Studio extracts,"
          " 2 static pages, relative links and CSP, no active form/remote assets,"
          " scope assertions, 4 loopback routes with expected MIME/bytes."
          " Not browser rendering, semantic execution or deployed website QA.")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
