"""Check canonical URLs, sitemap, search index and generated internal links."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
from xml.etree import ElementTree as ET
import json

ROOT = Path("site").resolve()
BASE = "https://sreedhar51.github.io/fde-security-cookbook/"

class Inspector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical = []
        self.description = []
        self.links = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical.append(attrs.get("href"))
        if tag == "meta" and attrs.get("name") == "description":
            self.description.append(attrs.get("content"))
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])

urls = {e.text for e in ET.parse(ROOT / "sitemap.xml").getroot().findall("{*}url/{*}loc")}
pages = sorted(ROOT.rglob("index.html"))
assert pages, "No HTML pages generated"
for page in pages:
    relative = page.parent.relative_to(ROOT).as_posix()
    expected = urljoin(BASE, (relative + "/") if relative != "." else "")
    parser = Inspector()
    parser.feed(page.read_text())
    assert parser.canonical == [expected], (page, parser.canonical, expected)
    assert any(parser.description), (page, "missing description")
    assert expected in urls, (page, "missing from sitemap")
    for href in parser.links:
        if href.startswith(("#", "mailto:", "javascript:")):
            continue
        parsed = urlsplit(urljoin(expected, href))
        if parsed.netloc != urlsplit(BASE).netloc or not parsed.path.startswith(urlsplit(BASE).path):
            continue
        target = ROOT / unquote(parsed.path.removeprefix(urlsplit(BASE).path))
        if target.is_dir():
            target /= "index.html"
        assert target.is_file(), (page, href)
search = json.loads((ROOT / "search/search_index.json").read_text())
assert search["docs"], "Empty search index"
print(f"Verified {len(pages)} indexable HTML pages, canonical URLs, sitemap, descriptions, internal links and {len(search['docs'])} search records.")
