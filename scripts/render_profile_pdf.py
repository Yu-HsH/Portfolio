#!/usr/bin/env python3
"""Render the shared introduction and skills overview as exactly one PDF page."""
from pathlib import Path
import re
from urllib.parse import urljoin

from pypdf import PdfReader
from weasyprint import CSS, HTML


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "content" / "profile"
DOCS = ROOT / "docs"
OUTPUT = DOCS / "Profile_Skills.pdf"
LIVE = "https://yu-hsh.github.io/Portfolio/"


def main():
    content = (SOURCE / "overview.html").read_text(encoding="utf-8")
    # Printed project links open the published pages; images remain local assets.
    content = re.sub(
        r'href="([^"]+)"',
        lambda match: f'href="{urljoin(LIVE, match.group(1))}"',
        content,
    )
    template = (SOURCE / "print.html").read_text(encoding="utf-8")
    if template.count("{{PROFILE_CONTENT}}") != 1:
        raise RuntimeError("The profile print template must contain one content slot")
    candidate = OUTPUT.with_name(OUTPUT.stem + ".pending.pdf")
    try:
        HTML(
            string=template.replace("{{PROFILE_CONTENT}}", content),
            base_url=str(DOCS) + "/",
        ).write_pdf(
            candidate,
            stylesheets=[CSS(filename=str(SOURCE / "print.css"))],
            pdf_tags=True,
        )
        pages = len(PdfReader(str(candidate)).pages)
        if pages != 1:
            raise RuntimeError(f"Introduction and skills must fit one page; got {pages}")
        candidate.replace(OUTPUT)
    finally:
        candidate.unlink(missing_ok=True)
    print(f"Created {OUTPUT}: {pages} page, {OUTPUT.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
