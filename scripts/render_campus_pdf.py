#!/usr/bin/env python3
"""Render the campus graduation-project print layout as a one-page PDF."""
from pathlib import Path

from pypdf import PdfReader
from weasyprint import HTML


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "content" / "campus" / "print.html"
OUTPUT = ROOT / "docs" / "Campus_Portfolio.pdf"


def main():
    candidate = OUTPUT.with_name(OUTPUT.stem + ".pending.pdf")
    try:
        HTML(filename=str(SOURCE)).write_pdf(candidate, pdf_tags=True)
        reader = PdfReader(str(candidate))
        pages = len(reader.pages)
        if pages != 1:
            raise RuntimeError(f"The campus layout must remain one page; got {pages}")
        candidate.replace(OUTPUT)
    finally:
        candidate.unlink(missing_ok=True)
    print(f"Created {OUTPUT}: {pages} page, {OUTPUT.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
