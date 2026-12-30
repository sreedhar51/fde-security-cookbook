"""Check published routes, fragments, repository file targets and learning navigation."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
from xml.etree import ElementTree as ET
import json
import re

ROOT = Path("site").resolve()
REPO_ROOT = Path(".").resolve()
BASE = "https://sreedhar51.github.io/fde-security-cookbook/"
REPO_PREFIX = "/sreedhar51/fde-security-cookbook/"
BASE_PATH = urlsplit(BASE).path

# These are the reviewed weekly assignments, not a guess based on the links present.
ENTRY_WEEKS = [(n,) for n in (1, 1, 2, 3, 4, 4, *range(5, 23))]
EXPERIENCED_WEEKS = [(4, 5), (6, 7), (8, 9), (10,), (11, 12), (13,),
                     (14, 15), (16,), (17, 18), (19,), (20, 21), (22,)]
LAB_ROUTES = ["local-ai/", "threat-model/", "policy-gateway/", "secure-rag/",
              "tool-broker/", "identity-control-plane/", "local-mcp-harness/"]

class Inspector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical = []
        self.description = []
        self.links = []
        self.ids = set()
        self.h2 = {}
        self.rows = []
        self.row = None
        self.cell = None
        self.link = None
        self.heading = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical.append(attrs.get("href"))
        if tag == "meta" and attrs.get("name") == "description":
            self.description.append(attrs.get("content"))
        if tag == "h2" and attrs.get("id"):
            self.heading = [attrs["id"], ""]
        if tag == "tr":
            self.row = {"cells": [], "links": []}
        if tag in ("td", "th") and self.row is not None:
            self.cell = ""
        if tag == "a":
            if attrs.get("name"):
                self.ids.add(attrs["name"])
            if attrs.get("href"):
                self.link = [attrs["href"], ""]
                self.links.append(attrs["href"])

    def handle_data(self, data):
        if self.cell is not None:
            self.cell += data
        if self.link is not None:
            self.link[1] += data
        if self.heading is not None:
            self.heading[1] += data

    def handle_endtag(self, tag):
        if tag == "a" and self.link is not None:
            if self.row is not None:
                self.row["links"].append(tuple(self.link))
            self.link = None
        if tag == "h2" and self.heading is not None:
            self.h2[self.heading[0]] = self.heading[1].strip()
            self.heading = None
        if tag in ("td", "th") and self.cell is not None:
            self.row["cells"].append(self.cell.strip())
            self.cell = None
        if tag == "tr" and self.row is not None:
            self.rows.append(self.row)
            self.row = None

def page_url(page):
    relative = page.parent.relative_to(ROOT).as_posix()
    return urljoin(BASE, relative + "/" if relative != "." else "")

def target_file(parsed):
    path = ROOT / unquote(parsed.path.removeprefix(BASE_PATH))
    assert path.resolve().is_relative_to(ROOT), ("path outside build", parsed.geturl())
    return path / "index.html" if path.is_dir() else path

def module_headings(parser, prefix, count):
    result = {}
    for anchor, text in parser.h2.items():
        match = re.match(rf"^{prefix}(\d{{2}}):\s", text)
        if match:
            n = int(match.group(1))
            assert n not in result, (prefix, "duplicate heading", n)
            # Enforce an ID derived from the heading, not just any existing anchor.
            assert anchor.startswith(f"{prefix.lower()}{n:02d}-"), (text, anchor)
            result[n] = anchor
    assert set(result) == set(range(1, count + 1)), (prefix, result)
    return result

def verify_weekly_schedule(parser, path, weeks, anchors):
    rows = [r for r in parser.rows if r["cells"] and r["cells"][0].isdigit()]
    assert len(rows) == len(weeks), (path, "wrong weekly row count", len(rows))
    count = 0
    for week, (row, expected) in enumerate(zip(rows, weeks), 1):
        assert row["cells"][0] == str(week), (path, "incorrect week", week)
        actual = []
        for href, text in row["links"]:
            match = re.match(r"^M(\d{2})\s", text.strip())
            if match:
                n = int(match.group(1))
                assert n in anchors, (path, week, text)
                assert urljoin(urljoin(BASE, path), href) == urljoin(BASE, "learning/materials/#" + anchors[n]), (path, week, text, href)
                actual.append(n)
        assert tuple(actual) == expected, (path, week, "missing or incorrect module links", actual, expected)
        count += len(actual)
    return count

def verify_catalog(parser, path, prefix, anchors):
    actual = []
    for row in parser.rows:
        for href, text in row["links"]:
            match = re.match(rf"^{prefix}(\d{{2}})\s", text.strip())
            if match:
                n = int(match.group(1))
                assert n in anchors
                assert urljoin(urljoin(BASE, path), href) == urljoin(BASE, path + "#" + anchors[n]), (path, text, href)
                actual.append(n)
    assert actual == list(anchors), (path, "missing or incorrect catalog links", actual)

def main():
    urls = {e.text for e in ET.parse(ROOT / "sitemap.xml").getroot().findall("{*}url/{*}loc")}
    pages = sorted(ROOT.rglob("index.html"))
    assert pages, "No HTML pages generated"
    parsed_pages = {}
    for page in pages:
        expected = page_url(page)
        parser = Inspector()
        parser.feed(page.read_text())
        parsed_pages[page] = parser
        assert parser.canonical == [expected], (page, parser.canonical, expected)
        assert any(parser.description), (page, "missing description")
        assert expected in urls, (page, "missing from sitemap")
    by_route = {page_url(page).removeprefix(BASE): parser for page, parser in parsed_pages.items()}
    fragment_count = 0
    repo_paths = set()
    for page, parser in list(parsed_pages.items()):
        for href in parser.links:
            parsed = urlsplit(urljoin(page_url(page), href))
            if parsed.scheme not in ("http", "https"):
                continue
            if parsed.netloc == "github.com" and parsed.path.startswith(REPO_PREFIX):
                # Source/edit links to this repository's main branch should exist
                # in the checkout. External references and GitHub UI URLs are not fetched.
                match = re.match(r"^(blob|tree|edit)/main/(.+)$", parsed.path.removeprefix(REPO_PREFIX))
                if match:
                    relative = unquote(match.group(2))
                    repo_target = REPO_ROOT / relative
                    assert repo_target.resolve().is_relative_to(REPO_ROOT) and repo_target.exists(), (page, href)
                    repo_paths.add(relative)
            if parsed.netloc != urlsplit(BASE).netloc:
                continue
            assert parsed.path.startswith(BASE_PATH), (page, "link escapes project base", href)
            target = target_file(parsed)
            assert target.is_file(), (page, "missing target", href)
            if parsed.fragment and target.suffix == ".html":
                if target not in parsed_pages:
                    other = Inspector()
                    other.feed(target.read_text())
                    parsed_pages[target] = other
                assert unquote(parsed.fragment) in parsed_pages[target].ids, (page, "missing anchor", href)
                fragment_count += 1
    search = json.loads((ROOT / "search/search_index.json").read_text())
    assert search["docs"], "Empty search index"
    modules = module_headings(by_route["learning/materials/"], "M", 22)
    entry_count = verify_weekly_schedule(by_route["learning/entry-level/"], "learning/entry-level/", ENTRY_WEEKS, modules)
    experienced_count = verify_weekly_schedule(by_route["learning/experienced-security/"], "learning/experienced-security/", EXPERIENCED_WEEKS, modules)
    build_track = by_route["learning/agent-build-track/"]
    assert {f"a{i}" for i in range(1, 8)} <= build_track.ids, "Missing applied build module anchors"
    portfolio = by_route["learning/security-project-portfolio/"]
    verify_catalog(portfolio, "learning/security-project-portfolio/", "P", module_headings(portfolio, "P", 15))
    lab_rows = [r for r in by_route["labs/"].rows if r["cells"] and re.match(r"^Lab \d{2}\b", r["cells"][0])]
    assert len(lab_rows) == len(LAB_ROUTES)
    for number, (row, route) in enumerate(zip(lab_rows, LAB_ROUTES), 1):
        assert row["cells"][0].startswith(f"Lab {number:02d} "), row
        assert urljoin(urljoin(BASE, "labs/"), row["links"][0][0]) == urljoin(BASE, "labs/" + route), row
        assert "labs/" + route in by_route
        assert any(href.startswith("https://github.com" + REPO_PREFIX + "blob/main/recipes/") for href, _ in row["links"]), row
    print(f"Verified {len(pages)} indexable HTML pages, canonical URLs, sitemap, descriptions, internal links, {fragment_count} fragment references, {len(repo_paths)} repository paths and {len(search['docs'])} search records.")
    print(f"Navigation verified: {entry_count} entry-level + {experienced_count} experienced weekly module links, 22 lesson targets, 7 applied build anchors, 15 portfolio links and 7 lab walkthroughs.")

if __name__ == "__main__":
    main()
