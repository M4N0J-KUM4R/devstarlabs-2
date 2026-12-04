"""Check generated pages, local links, and sitemap consistency."""
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / "site-config.json").read_text())["site_url"].rstrip("/")


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.links = []
        self.canonical = None
        self.noindex = False
        self.h1 = 0
        self.forbidden = ("@loopsiiapp", "meridian retail", "app for freelancers",
                          "14-day free trial", "gem-empanelled", "dpiit-registered",
                          "yourdomain.example", "24 teams")
        source = path.read_text()
        for fragment in self.forbidden:
            assert fragment not in source.lower(), (path, fragment)
        assert not re.search(r"\$[0-9]", source), path
        self.feed(source)

    def handle_starttag(self, tag, pairs):
        a = dict(pairs)
        if a.get("id"):
            assert a["id"] not in self.ids, (self.path, a["id"])
            self.ids.add(a["id"])
        self.h1 += tag == "h1"
        if a.get("rel") == "canonical":
            self.canonical = a["href"]
        elif a.get("name") == "robots":
            self.noindex = "noindex" in a["content"]
        elif a.get("property") == "og:image":
            assert a["content"] == BASE + "/assets/share.png"
            assert (ROOT / "assets/share.png").is_file()
        for attr in ("href", "src"):
            if attr in a and a[attr]:
                self.links.append(a[attr])


pages = {p.name: Page(p) for p in ROOT.glob("*.html")}
assert set(pages) >= {"index.html", "training.html", "pilot.html", "contact.html"}
for name, p in pages.items():
    assert p.h1 == 1, name
    assert p.canonical and p.canonical.startswith(BASE + "/"), name
    for src in p.links:
        u = urlsplit(src)
        if u.scheme or u.netloc:
            continue
        target = u.path.lstrip("/") or name
        assert (ROOT / target).is_file(), (name, src)
        if u.fragment:
            assert target in pages and u.fragment in pages[target].ids, (name, src)
expected = {p.canonical for p in pages.values() if not p.noindex}
tree = ET.parse(ROOT / "sitemap.xml")
actual = [e.text for e in tree.findall(".//{*}loc")]
assert len(actual) == len(set(actual)) and set(actual) == expected
assert f"Sitemap: {BASE}/sitemap.xml" in (ROOT / "robots.txt").read_text()
print(f"Checked {len(pages)} pages, their local links and {len(actual)} sitemap URLs.")
