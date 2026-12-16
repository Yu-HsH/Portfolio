#!/usr/bin/env python3
"""Fail when a displayed print-source link has no clickable PDF URI annotation."""
from __future__ import annotations

import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
DOCS = ROOT / "docs"
LIVE = "https://yu-hsh.github.io/Portfolio/"
# The standalone page order also defines the combined PDF section order.
SECTIONS = {
    "introduction": ("Introduction.pdf", "자기소개", 1),
    "skills": ("Skills.pdf", "기술과 사용 경험", 1),
    "tingle": ("Tingle_Portfolio.pdf", "Tingle", 2),
    "wiki": ("Wiki_Race_Portfolio.pdf", "Wiki Race", 3),
    "getout": ("GetOut_Portfolio.pdf", "GetOut", 2),
    "melly": ("Melly_Portfolio.pdf", "Melly", 2),
    "campus": ("Campus_Portfolio.pdf", "캠퍼스 위치 탐색", 1),
}


class PrintLinks(HTMLParser):
    """Collect anchors within the print sheets, not the site's hidden web UI."""

    def __init__(self, filename: str):
        super().__init__(convert_charrefs=True)
        self.filename = filename
        self.pages: list[Counter] = []
        self.outside: Counter = Counter()
        self.sheet_tag: str | None = None
        self.sheet_depth = 0

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if self.sheet_tag is None and "sheet" in attributes.get("class", "").split():
            self.sheet_tag = tag
            self.sheet_depth = 1
            self.pages.append(Counter())
        elif tag == self.sheet_tag:
            self.sheet_depth += 1
        if tag != "a":
            return
        href = attributes.get("href", "")
        # Local anchors are document navigation, not external source links.
        if not href or href.startswith("#"):
            return
        uri = urljoin(LIVE, href)
        if urlsplit(uri).scheme not in {"http", "https", "mailto", "tel"}:
            raise ValueError(f"{self.filename}: unsupported print link {href}")
        (self.pages[-1] if self.sheet_tag else self.outside)[uri] += 1

    def handle_endtag(self, tag):
        if tag == self.sheet_tag:
            self.sheet_depth -= 1
            if self.sheet_depth == 0:
                self.sheet_tag = None

    def finish(self) -> list[Counter]:
        self.close()
        if self.sheet_tag is not None:
            raise RuntimeError(f"{self.filename}: unterminated sheet")
        if self.pages and self.outside:
            raise RuntimeError(f"{self.filename}: links outside page sheets have ambiguous placement")
        return self.pages or [self.outside]


def expected_links(section: str) -> list[Counter]:
    if section in {"introduction", "skills"}:
        source = CONTENT / "profile" / ("overview.html" if section == "introduction" else "skills.html")
        template = (CONTENT / "profile" / "print.html").read_text(encoding="utf-8")
        html = template.replace("{{PROFILE_CONTENT}}", source.read_text(encoding="utf-8"))
    else:
        source = CONTENT / section / "print.html"
        html = source.read_text(encoding="utf-8")
    parser = PrintLinks(str(source.relative_to(ROOT)))
    parser.feed(html)
    return parser.finish()


def pdf_link_counts(reader: PdfReader, index: int, label: str) -> Counter:
    page = reader.pages[index]
    urls: Counter = Counter()
    box = page.mediabox
    for ref in page.get("/Annots", []) or []:
        annot = ref.get_object()
        if annot.get("/Subtype") != "/Link":
            continue
        link_action = annot.get("/A")
        if not link_action:
            continue
        uri = link_action.get_object().get("/URI")
        if not uri:
            continue
        uri = str(uri)
        bounds = [float(v) for v in annot["/Rect"]]
        x0, x1 = sorted([bounds[0], bounds[2]])
        y0, y1 = sorted([bounds[1], bounds[3]])
        if (
            x1 <= x0 or y1 <= y0
            or x0 < float(box.left) - 1 or y0 < float(box.bottom) - 1
            or x1 > float(box.right) + 1 or y1 > float(box.top) + 1
        ):
            raise RuntimeError(f"{label} page {index + 1}: invalid link rectangle for {uri}")
        urls[uri] += 1
    return urls


def check_source_links(section: str) -> list[Counter]:
    filename, _, count = SECTIONS[section]
    expected = expected_links(section)
    reader = PdfReader(DOCS / filename)
    if len(reader.pages) != count or len(expected) != count:
        raise RuntimeError(
            f"{filename}: expected {count} source/PDF pages, got "
            f"{len(expected)}/{len(reader.pages)}"
        )
    actual = []
    for index, page_links in enumerate(expected):
        pdf_links = pdf_link_counts(reader, index, filename)
        missing = page_links - pdf_links
        unexpected = set(pdf_links) - set(page_links)
        if missing or unexpected:
            raise RuntimeError(
                f"{filename} page {index + 1}: missing={dict(missing)}, "
                f"unexpected={sorted(unexpected)}"
            )
        # Wrapped link text may legitimately produce more than one annotation.
        actual.append(pdf_links)
        print(f"PASS {filename} page {index + 1}: "
              f"{sum(page_links.values())} displayed links, {sum(pdf_links.values())} annotations")
    return actual


def check_bundle(filename: str, sections, standalone: dict[str, list[Counter]]) -> None:
    reader = PdfReader(DOCS / filename)
    position = 0
    expected_bookmarks = []
    for section in sections:
        expected_bookmarks.append((SECTIONS[section][1], position))
        for links in standalone[section]:
            if position >= len(reader.pages):
                raise RuntimeError(f"{filename}: too few pages")
            actual = pdf_link_counts(reader, position, filename)
            if actual != links:
                raise RuntimeError(
                    f"{filename} page {position + 1}: combined annotations differ from "
                    f"{SECTIONS[section][0]}; missing={dict(links - actual)}, "
                    f"unexpected={dict(actual - links)}"
                )
            position += 1
    if position != len(reader.pages):
        raise RuntimeError(f"{filename}: expected {position} pages, got {len(reader.pages)}")
    if any(isinstance(item, list) for item in reader.outline):
        raise RuntimeError(f"{filename}: unexpected nested bookmarks")
    bookmarks = [(str(item["/Title"]), reader.get_destination_page_number(item)) for item in reader.outline]
    if bookmarks != expected_bookmarks:
        raise RuntimeError(f"{filename}: section bookmarks differ from standalone page boundaries")
    if filename == "Hwang_Seonghyeon_Web_Portfolio.pdf" and (DOCS / filename).stat().st_size >= 10_000_000:
        raise RuntimeError(f"{filename}: exceeds the 10 MB upload limit")
    print(f"PASS {filename}: {position} pages, {len(bookmarks)} bookmarks; all link annotations preserved")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", choices=SECTIONS, nargs="+", help="Check selected standalone sections")
    parser.add_argument("--combined", action="store_true", help="Also validate both assembled PDFs")
    args = parser.parse_args()
    if args.combined and args.only:
        parser.error("--combined requires checking all standalone sections")
    standalone = {section: check_source_links(section) for section in (args.only or SECTIONS)}
    if args.combined:
        check_bundle("Profile_Skills.pdf", ("introduction", "skills"), standalone)
        check_bundle("Hwang_Seonghyeon_Web_Portfolio.pdf", SECTIONS, standalone)


if __name__ == "__main__":
    main()
