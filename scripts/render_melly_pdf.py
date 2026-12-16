#!/usr/bin/env python3
"""Render the Melly print layout as a separate two-page PDF."""
from pathlib import Path

from pypdf import PdfReader
from weasyprint import HTML


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "content" / "melly" / "print.html"
OUTPUT = ROOT / "docs" / "Melly_Portfolio.pdf"


def main():
    candidate = OUTPUT.with_name(OUTPUT.stem + ".pending.pdf")
    try:
        HTML(filename=str(SOURCE)).write_pdf(candidate, pdf_tags=True)
        pages = len(PdfReader(str(candidate)).pages)
        if pages != 2:
            raise RuntimeError(f"The Melly layout must remain two pages; got {pages}")
        candidate.replace(OUTPUT)
    finally:
        candidate.unlink(missing_ok=True)
    print(f"Created {OUTPUT}: {pages} pages, {OUTPUT.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
