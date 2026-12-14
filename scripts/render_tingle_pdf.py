#!/usr/bin/env python3
"""Render the approved Tingle print layout as a separate two-page PDF."""
from pathlib import Path

from pypdf import PdfReader
from weasyprint import HTML


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "content" / "tingle" / "print.html"
OUTPUT = ROOT / "docs" / "Tingle_Portfolio.pdf"


def main():
    HTML(filename=str(SOURCE)).write_pdf(OUTPUT, pdf_tags=True)
    pages = len(PdfReader(str(OUTPUT)).pages)
    if pages != 2:
        raise RuntimeError(f"The approved Tingle layout must remain two pages; got {pages}")
    print(f"Created {OUTPUT}: {pages} pages, {OUTPUT.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
