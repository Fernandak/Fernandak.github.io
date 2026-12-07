"""Offline static validation for the bilingual MVP (stdlib only)."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://fernandak.github.io"
EXPECTED = {"about", "engineering", "architecture", "ai-lab", "projects", "insights", "terminal", "contact"}

class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.ids = []
        self.refs = []
        self.alternates = {}
        self.canonical = []
        self.lang = None
        self.h1 = 0
        self.description = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "h1":
            self.h1 += 1
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "meta" and a.get("name") == "description":
            self.description = bool(a.get("content"))
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical.append(a["href"])
        if tag == "link" and a.get("rel") == "alternate":
            self.alternates[a["hreflang"]] = a["href"]
        for key in ("href", "src"):
            if key in a:
                self.refs.append((tag, key, a[key]))
        assert not any(k.startswith("on") for k in a), "Inline event handler"
        if tag == "img":
            assert "alt" in a, "Image without alt text"

def validate(path, language, canonical):
    page = Document()
    page.feed(path.read_text(encoding="utf-8"))
    assert page.lang == language
    assert page.h1 == 1 and page.description
    assert EXPECTED <= set(page.ids)
    assert len(set(page.ids)) == len(page.ids), "Duplicate id"
    assert {"header", "nav", "main", "footer", "form", "label"} <= set(page.tags)
    assert page.canonical == [SITE + canonical]
    assert page.alternates == {"pt-BR": SITE + "/pt-br/", "en": SITE + "/en/", "x-default": SITE + "/pt-br/"}
    for tag, key, ref in page.refs:
        parsed = urlsplit(ref)
        assert parsed.scheme in ("", "https"), f"Unsafe URL: {ref}"
        if parsed.netloc:
            assert tag in ("a", "link") and parsed.netloc in ("github.com", "fernandak.github.io"), f"Unexpected remote resource: {ref}"
            continue
        if parsed.path.startswith("/"):
            dest = ROOT / parsed.path.lstrip("/")
            assert dest.exists(), f"Missing local path: {ref}"
            if dest.is_dir():
                assert (dest / "index.html").exists()
        elif not parsed.path and parsed.fragment:
            assert parsed.fragment in page.ids, f"Missing anchor: {ref}"
    return set(page.ids)

pt = validate(ROOT / "pt-br/index.html", "pt-BR", "/pt-br/")
en = validate(ROOT / "en/index.html", "en", "/en/")
root = validate(ROOT / "index.html", "pt-BR", "/pt-br/")
assert pt == en == root, "Language/anchor parity"
assert (ROOT / "index.html").read_bytes() == (ROOT / "pt-br/index.html").read_bytes()
ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
locations = {node.text for node in ET.parse(ROOT / "sitemap.xml").findall(".//s:loc", ns)}
assert locations == {SITE + "/pt-br/", SITE + "/en/"}
assert (ROOT / ".nojekyll").exists()
assert "Sitemap: " + SITE + "/sitemap.xml" in (ROOT / "robots.txt").read_text()
js = (ROOT / "js/site.js").read_text()
assert "innerHTML" not in js and "eval(" not in js and "new Function" not in js
print("PASS: 3 pages, PT/EN anchor parity, local resources, canonical/hreflang, sitemap, terminal static safety checks")
