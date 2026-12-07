"""Offline static validation for the bilingual MVP (stdlib only)."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET
import struct
import zlib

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
        self.meta = {}
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "h1":
            self.h1 += 1
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "meta" and ("property" in a or "name" in a):
            key = a.get("property", a.get("name"))
            assert key not in self.meta, f"Duplicate metadata: {key}"
            self.meta[key] = a.get("content")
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

def validate(path, language, canonical, expected=EXPECTED, is_home=True, pt_url='/pt-br/', en_url='/en/'):
    page = Document()
    page.feed(path.read_text(encoding="utf-8"))
    assert page.lang == language
    assert page.h1 == 1 and page.description
    assert expected <= set(page.ids)
    assert len(set(page.ids)) == len(page.ids), "Duplicate id"
    assert {"header", "nav", "main", "footer"} <= set(page.tags)
    if is_home:
        assert {"form", "label"} <= set(page.tags)
    assert page.canonical == [SITE + canonical]
    assert page.meta['og:url'] == SITE + canonical
    assert page.meta['og:image'] == page.meta['twitter:image'] == SITE + '/assets/brand/og-card.png'
    assert page.meta['og:image:width'] == '1200' and page.meta['og:image:height'] == '630'
    assert page.meta['og:image:alt'] and page.meta['twitter:image:alt']
    assert page.meta['twitter:card'] == 'summary_large_image'
    assert page.meta['og:title'] and page.meta['og:description']
    assert page.alternates == {"pt-BR": SITE + pt_url, "en": SITE + en_url, "x-default": SITE + pt_url}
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
                dest = dest / "index.html"
            if parsed.fragment and dest.suffix == ".html":
                target = Document()
                target.feed(dest.read_text(encoding="utf-8"))
                assert parsed.fragment in target.ids, f"Missing cross-page anchor: {ref}"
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
expected_locations = {SITE + "/pt-br/", SITE + "/en/"}
case_ids = {"problem", "current", "decision", "evidence", "limitations", "references"}
for slug in ["techmanage-test-isolation","productapi-update-contract","gerenciador-mvc-security","productapi-upstream-resilience"]:
    pt_url = f"/pt-br/case-studies/{slug}/"
    en_url = f"/en/case-studies/{slug}/"
    a = validate(ROOT / pt_url.lstrip("/") / "index.html", "pt-BR", pt_url, case_ids, False, pt_url, en_url)
    b = validate(ROOT / en_url.lstrip("/") / "index.html", "en", en_url, case_ids, False, pt_url, en_url)
    assert a == b
    expected_locations.update((SITE + pt_url, SITE + en_url))
pt_lab = "/pt-br/ai-lab/retrieval-baseline/"
en_lab = "/en/ai-lab/retrieval-baseline/"
assert validate(ROOT / pt_lab.lstrip("/") / "index.html", "pt-BR", pt_lab, case_ids, False, pt_lab, en_lab) == validate(ROOT / en_lab.lstrip("/") / "index.html", "en", en_lab, case_ids, False, pt_lab, en_lab)
expected_locations.update((SITE + pt_lab, SITE + en_lab))
assert locations == expected_locations
assert (ROOT / ".nojekyll").exists()
assert "Sitemap: " + SITE + "/sitemap.xml" in (ROOT / "robots.txt").read_text()
js = (ROOT / "js/site.js").read_text()
assert "innerHTML" not in js and "eval(" not in js and "new Function" not in js
print("PASS: 13 pages (3 home, 8 case studies, 2 lab pages), PT/EN anchor parity, local resources, cross-page anchors, canonical/hreflang, sitemap, terminal static safety checks")

# Decode PNG and verify chunk CRCs and image dimensions.
png = (ROOT / "assets/brand/og-card.png").read_bytes()
assert png[:8] == b"\x89PNG\r\n\x1a\n"
offset, compressed = 8, bytearray()
seen = []
while offset < len(png):
    size = struct.unpack(">I", png[offset:offset+4])[0]
    kind = png[offset+4:offset+8]
    data = png[offset+8:offset+8+size]
    crc = struct.unpack(">I", png[offset+8+size:offset+12+size])[0]
    assert zlib.crc32(kind + data) == crc
    seen.append(kind)
    if kind == b"IHDR":
        assert struct.unpack(">IIBBBBB", data) == (1200,630,2,3,0,0,0)
    if kind == b"IDAT":
        compressed.extend(data)
    offset += size + 12
assert offset == len(png) and seen[0] == b"IHDR" and seen[-1] == b"IEND" and b"PLTE" in seen
scanlines = zlib.decompress(compressed)
assert len(scanlines) == 630 * 301 and all(scanlines[i] == 0 for i in range(0,len(scanlines),301))
# Configured theme pair regression checks; not a WCAG conformance verdict.
def luminance(color):
    values = [int(color[i:i+2],16)/255 for i in (1,3,5)]
    rgb = [v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4 for v in values]
    return sum(v*w for v,w in zip(rgb,(0.2126,0.7152,0.0722)))
def contrast(a,b):
    l1,l2 = sorted((luminance(a),luminance(b)))
    return (l2+0.05)/(l1+0.05)
for fg,bg,minimum in [
    ("#e2e8f0","#0b1019",4.5),("#b5c2d4","#121c2b",4.5),
    ("#7dd3fc","#121c2b",4.5),("#ffffff","#2563eb",4.5),
    ("#0b1019","#f8fafc",4.5),("#475569","#ffffff",4.5),
    ("#1747a6","#ffffff",4.5),("#ffffff","#1d4ed8",4.5),
    ("#6483a3","#121c2b",3),("#64748b","#ffffff",3),
    ("#7dd3fc","#080d16",4.5),("#7a91ab","#0b1019",3)
]:
    assert contrast(fg,bg) >= minimum,(fg,bg,contrast(fg,bg))
print("PASS: 13 pages social metadata, 1200x630 PNG decoding and 12 contrast pairs (not a WCAG verdict)")
