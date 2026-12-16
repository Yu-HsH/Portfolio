#!/usr/bin/env python3
"""Render the approved Wiki Race print layout as a separate three-page PDF."""
from pathlib import Path

from pypdf import PdfReader
from weasyprint import HTML


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "content" / "wiki" / "print.html"
OUTPUT = ROOT / "docs" / "Wiki_Race_Portfolio.pdf"


def main():
    HTML(filename=str(SOURCE)).write_pdf(OUTPUT, pdf_tags=True)
    pages = len(PdfReader(str(OUTPUT)).pages)
    if pages != 3:
        raise RuntimeError(f"The approved Wiki Race layout must remain three pages; got {pages}")
    print(f"Created {OUTPUT}: {pages} pages, {OUTPUT.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
