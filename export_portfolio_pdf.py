#!/usr/bin/env python3
"""Combine the seven HTML portfolio pages into one searchable, bookmarked PDF."""
import io
import http.server
from pathlib import Path
import threading
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
OUTPUT = DOCS / "Hwang_Seonghyeon_Web_Portfolio.pdf"
LIVE = "https://yu-hsh.github.io/Portfolio/"
PAGES = [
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

def main():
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
    for title, start, count in bookmarks:
        writer.add_outline_item(title, start)
    writer.add_metadata({
        "/Title": "황성현 개발자 포트폴리오 - 게임 · 웹 · IoT",
        "/Author": "황성현",
        "/Subject": "웹 포트폴리오 7개 화면 통합",
    })
    with OUTPUT.open("wb") as stream:
        writer.write(stream)
    result=PdfReader(str(OUTPUT))
    if len(result.pages)!=sum(c for _,_,c in bookmarks) or len(result.outline)!=7:
        raise RuntimeError("PDF is incomplete")
    if OUTPUT.stat().st_size < 25000:
        raise RuntimeError("PDF is unexpectedly small")
    print(f"Created {OUTPUT}: {len(result.pages)} pages, {OUTPUT.stat().st_size} bytes")

if __name__ == "__main__":
    main()
