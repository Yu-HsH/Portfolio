#!/usr/bin/env python3
"""Combine separate one-page introduction and skills with the project layouts."""
import argparse
import io
import http.server
from pathlib import Path
import threading
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
OUTPUT = DOCS / "Hwang_Seonghyeon_Web_Portfolio.pdf"
APPROVED_PDFS = {
    "about.html": (DOCS / "Introduction.pdf", 1),
    "skills.html": (DOCS / "Skills.pdf", 1),
    "tingle.html": (DOCS / "Tingle_Portfolio.pdf", 2),
    "wiki.html": (DOCS / "Wiki_Race_Portfolio.pdf", 3),
    "getout.html": (DOCS / "GetOut_Portfolio.pdf", 2),
    "melly.html": (DOCS / "Melly_Portfolio.pdf", 2),
    "campus.html": (DOCS / "Campus_Portfolio.pdf", 1),
}
LIVE = "https://yu-hsh.github.io/Portfolio/"
PAGES = [
    ("about.html", "자기소개"),
    ("skills.html", "기술과 사용 경험"),
    ("tingle.html", "Tingle"),
    ("wiki.html", "Wiki Race"),
    ("getout.html", "GetOut"),
    ("melly.html", "Melly"),
    ("campus.html", "캠퍼스 위치 탐색"),
]
# Recognize only the two published predecessor layouts when replacing the
# introduction and skills. Project ranges remain tied to their own bookmarks.
MERGED_PROFILE_PAGES = [
    ("skills.html", "자기소개 · 기술과 사용 경험"),
    ("tingle.html", "Tingle"),
    ("wiki.html", "Wiki Race"),
    ("getout.html", "GetOut"),
    ("melly.html", "Melly"),
    ("campus.html", "캠퍼스 위치 탐색"),
]
LEGACY_PAGES = [
    ("index.html", "소개 · 프로젝트 목록"),
    ("skills.html", "기술과 사용 경험"),
    ("tingle.html", "Tingle"),
    ("wiki.html", "Wiki Race"),
    ("getout.html", "GetOut"),
    ("melly.html", "Melly"),
    ("campus.html", "캠퍼스 위치 탐색"),
]
CSS = """
@page { size: A4; margin: 10mm 11mm 13mm; }
@media print {
  html, body { width:auto !important; max-width:none !important; overflow:visible !important;
    print-color-adjust:exact !important; -webkit-print-color-adjust:exact !important; }
  .site-header, .footer, .skip, .nav-toggle, .image-modal, .lightbox {display:none !important}
  .wrap, main.wrap {width:100% !important; max-width:100% !important;}
  .project-tile, .other-row, .skill-row, .project-hero, .system-map,
  .flow-strip, .branch, .screen-pair, figure, .case-heading {
    break-inside:avoid-page !important; page-break-inside:avoid !important;}
  .case, .section { break-inside:auto !important; }
  .video-print-link {display:block;}
  .video-print-link img {display:block;max-width:100%;height:auto}
  .video-print-link:after {content:"동영상은 웹 포트폴리오에서 재생";display:block;font-size:12px;margin-top:5px;}
}
"""
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DOCS), **kwargs)
    def log_message(self, format, *args):
        pass


def _pdf_links(reader, pages=None):
    """Collect active link targets to make sure optimization does not strip them."""
    urls = set()
    for page in reader.pages if pages is None else pages:
        for ref in page.get("/Annots", []) or []:
            try:
                annot = ref.get_object()
                action = annot.get("/A")
                if action:
                    action = action.get_object()
                    uri = action.get("/URI")
                    if uri:
                        urls.add(str(uri))
            except (TypeError, ValueError, KeyError):
                continue
    return urls


def _optimize_for_upload(path):
    """Recompress images in place. Keep vector text, hyperlinks and bookmarks."""
    import pymupdf

    original = PdfReader(str(path))
    source_pages = len(original.pages)
    source_outlines = len(original.outline)
    source_links = _pdf_links(original)
    source_text = "".join(p.extract_text() or "" for p in original.pages)
    budget = 9_850_000  # strictly below 10 MB in decimal and binary conventions
    if path.stat().st_size <= budget:
        return

    # Recompress only image streams, starting with settings close to print quality.
    settings = [
        (260, 240, 93),
        (220, 200, 90),
        (200, 180, 88),
        (None, 175, 87),
        (None, 150, 84),
    ]
    for threshold, dpi, quality in settings:
        candidate = path.with_name("portfolio_optimized_candidate.pdf")
        with pymupdf.open(str(path)) as document:
            document.rewrite_images(
                dpi_threshold=threshold, dpi_target=dpi, quality=quality,
                lossy=True, lossless=True, bitonal=False
            )
            document.save(
                str(candidate), garbage=4, deflate=True,
                deflate_images=True, deflate_fonts=True
            )
        reader = PdfReader(str(candidate))
        links = _pdf_links(reader)
        target_text = "".join(p.extract_text() or "" for p in reader.pages)
        valid = (
            len(reader.pages) == source_pages
            and len(reader.outline) == source_outlines
            and source_links.issubset(links)
            and target_text == source_text
        )
        size = candidate.stat().st_size
        print(f"Image recompression {dpi}dpi Q{quality}: {size:,} bytes; "
              f"pages={len(reader.pages)}, bookmarks={len(reader.outline)}, "
              f"links={len(links)}/{len(source_links)}, "
              f"searchable text unchanged={target_text == source_text}, "
              f"valid={valid}", flush=True)
        if valid and size <= budget:
            candidate.replace(path)
            print(f"Compressed PDF saved: {path.stat().st_size:,} bytes", flush=True)
            return
        candidate.unlink(missing_ok=True)
    raise RuntimeError("No image-only compression setting met the PDF size and quality checks")


def _approved_readers():
    readers = {}
    for name, (path, expected_pages) in APPROVED_PDFS.items():
        if not path.is_file():
            project = "profile" if name in {"about.html", "skills.html"} else name.removesuffix(".html")
            raise FileNotFoundError(
                f"Run python scripts/render_{project}_pdf.py before exporting the portfolio"
            )
        reader = PdfReader(str(path))
        if len(reader.pages) != expected_pages:
            raise RuntimeError(
                f"The approved {path.stem} PDF must have exactly {expected_pages} pages; "
                f"got {len(reader.pages)}"
            )
        readers[name] = reader
    return readers


def _save_portfolio(writer, bookmarks, expected_text=None, expected_links=None):
    for title, start, _ in bookmarks:
        writer.add_outline_item(title, start)
    writer.add_metadata({
        "/Title": "황성현 개발자 포트폴리오 - 게임 · 웹 · IoT",
        "/Author": "황성현",
        "/Subject": "자기소개 1쪽·기술 경험 1쪽과 프로젝트 5개 통합",
    })
    # Validate a temporary file before replacing the existing downloadable PDF.
    candidate = OUTPUT.with_name(OUTPUT.stem + ".pending.pdf")
    try:
        with candidate.open("wb") as stream:
            writer.write(stream)
        result = PdfReader(str(candidate))
        if len(result.pages) != sum(c for _, _, c in bookmarks):
            raise RuntimeError("PDF page count is incomplete")
        if len(result.outline) != len(PAGES):
            raise RuntimeError("PDF section bookmarks are incomplete")
        actual_bookmarks = [
            (str(item["/Title"]), result.get_destination_page_number(item))
            for item in result.outline
        ]
        if actual_bookmarks != [(title, start) for title, start, _ in bookmarks]:
            raise RuntimeError("PDF bookmark destinations do not match section boundaries")
        if expected_text is not None:
            actual_text = [page.extract_text() or "" for page in result.pages]
            if actual_text != expected_text:
                raise RuntimeError("Replacing approved sections changed retained page text")
        if expected_links is not None and not expected_links.issubset(_pdf_links(result)):
            raise RuntimeError("Replacing approved sections removed required hyperlinks")
        if candidate.stat().st_size < 25000:
            raise RuntimeError("PDF is unexpectedly small")
        _optimize_for_upload(candidate)
        candidate.replace(OUTPUT)
    finally:
        candidate.unlink(missing_ok=True)
    final = PdfReader(str(OUTPUT))
    print(f"Created {OUTPUT}: {len(final.pages)} pages, {OUTPUT.stat().st_size:,} bytes")


def replace_approved_sections(approved):
    """Replace bookmarked approved sections without re-rendering other projects."""
    if not OUTPUT.is_file():
        raise FileNotFoundError("A previously exported combined PDF is required")
    original = PdfReader(io.BytesIO(OUTPUT.read_bytes()))
    outline = original.outline
    if any(isinstance(item, list) for item in outline):
        raise RuntimeError("Expected one top-level bookmark for each portfolio section")
    actual_titles = [str(item["/Title"]) for item in outline]
    source_layout = next(
        (layout for layout in (PAGES, MERGED_PROFILE_PAGES, LEGACY_PAGES)
         if actual_titles == [title for _, title in layout]),
        None,
    )
    if source_layout is None:
        raise RuntimeError("The existing PDF section order does not match the portfolio")
    if source_layout is not PAGES and not {"about.html", "skills.html"}.issubset(approved):
        raise RuntimeError(
            "Replacing the previous profile layout requires both approved introduction and skills PDFs"
        )
    starts = [original.get_destination_page_number(item) for item in outline]
    if starts[0] != 0 or any(a >= b for a, b in zip(starts, starts[1:])):
        raise RuntimeError("Existing PDF section boundaries are invalid")
    if any(start < 0 or start >= len(original.pages) for start in starts):
        raise RuntimeError("An existing section bookmark points outside the PDF")
    ends = starts[1:] + [len(original.pages)]
    source_ranges = {
        name: (start, end)
        for (name, _), start, end in zip(source_layout, starts, ends)
    }
    writer = PdfWriter()
    bookmarks = []
    expected_text = []
    expected_links = set()
    for name, title in PAGES:
        if name in approved:
            reader = approved[name]
            pages = list(reader.pages)
            bookmarks.append((title, len(writer.pages), len(pages)))
            writer.append(reader, import_outline=False)
            mode = "approved print layout"
        else:
            reader = original
            start, end = source_ranges[name]
            pages = list(original.pages[start:end])
            bookmarks.append((title, len(writer.pages), len(pages)))
            writer.append(original, pages=(start, end), import_outline=False)
            mode = "retained existing pages"
        expected_text.extend(page.extract_text() or "" for page in pages)
        expected_links.update(_pdf_links(reader, pages))
        print(f"{name}: {len(pages)} pages ({mode})")
    _save_portfolio(writer, bookmarks, expected_text, expected_links)


def render_all_pages(approved):
    # Every current section has a reviewed A4 print layout. Combine those
    # originals directly, keeping page text, hyperlinks and bookmarks intact.
    if all(name in approved for name, _ in PAGES):
        writer = PdfWriter()
        bookmarks = []
        expected_text = []
        expected_links = set()
        for name, title in PAGES:
            reader = approved[name]
            pages = list(reader.pages)
            bookmarks.append((title, len(writer.pages), len(pages)))
            expected_text.extend(page.extract_text() or "" for page in pages)
            expected_links.update(_pdf_links(reader, pages))
            writer.append(reader, import_outline=False)
            print(f"{name}: {len(pages)} pages (approved print layout)")
        _save_portfolio(writer, bookmarks, expected_text, expected_links)
        return

    from playwright.sync_api import sync_playwright

    for name, _ in PAGES:
        if not (DOCS / name).is_file():
            raise FileNotFoundError(name)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), QuietHandler)
    runner = threading.Thread(target=srv.serve_forever, daemon=True)
    runner.start()
    origin = f"http://127.0.0.1:{srv.server_port}/"
    writer = PdfWriter()
    bookmarks = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True, args=["--no-sandbox"])
            context = browser.new_context(viewport={"width":1100,"height":850}, device_scale_factor=1)
            tab = context.new_page()
            for name, title in PAGES:
                if name in approved:
                    reader = approved[name]
                    bookmarks.append((title, len(writer.pages), len(reader.pages)))
                    writer.append(reader, import_outline=False)
                    print(f"{name}: {len(reader.pages)} pages (approved print layout)")
                    continue
                tab.goto(origin + name, wait_until="networkidle", timeout=60000)
                # PDF links point to the published website instead of localhost.
                tab.evaluate("""([base, filename]) => {
                  for (const a of document.querySelectorAll('a[href]')) {
                    const raw = a.getAttribute('href') || '';
                    if (!raw || /^(https?:|mailto:|tel:)/i.test(raw)) continue;
                    a.href = new URL(raw.startsWith('#') ? filename+raw : raw, base).href;
                  }
                  for (const v of [...document.querySelectorAll('video')]) {
                    const path = v.querySelector('source')?.getAttribute('src') || v.getAttribute('src');
                    const poster = v.getAttribute('poster') || 'assets/tingle-keyring.jpg';
                    const a = document.createElement('a');
                    a.className='video-print-link';
                    a.href = new URL(path || filename, base).href;
                    const img = document.createElement('img');
                    img.src = new URL(poster, document.baseURI).href;
                    img.alt = '동영상 미리보기 - 클릭하면 원본 영상 재생';
                    a.appendChild(img);
                    v.replaceWith(a);
                  }
                  for (const img of document.images) img.loading='eager';
                }""", [LIVE, name])
                tab.add_style_tag(content=CSS)
                tab.evaluate("""async () => {
                  await document.fonts.ready;
                  await Promise.all([...document.images].map(i => i.complete ?
                    Promise.resolve() : new Promise(ok=>{i.onload=ok;i.onerror=ok})));
                }""")
                broken=tab.evaluate("""() => [...document.images]
                  .filter(i => i.getAttribute('src') && (!i.complete || !i.naturalWidth)).map(i => i.src)""")
                if broken:
                    raise RuntimeError(f"Broken images on {name}: {broken[:5]}")
                data = tab.pdf(print_background=True, prefer_css_page_size=True)
                sub = PdfReader(io.BytesIO(data))
                if not sub.pages:
                    raise RuntimeError(f"No PDF pages generated for {name}")
                bookmarks.append((title, len(writer.pages), len(sub.pages)))
                writer.append(sub)
                print(f"{name}: {len(sub.pages)} pages")
            browser.close()
    finally:
        srv.shutdown()
        srv.server_close()
    _save_portfolio(writer, bookmarks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--replace-approved-sections", action="store_true",
        help="Update the separate introduction, skills and approved project sections; preserve other pages",
    )
    args = parser.parse_args()
    approved = _approved_readers()
    if args.replace_approved_sections:
        replace_approved_sections(approved)
    else:
        render_all_pages(approved)

if __name__ == "__main__":
    main()
