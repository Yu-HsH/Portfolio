#!/usr/bin/env python3
"""Build this preview's two-page PDF and one-file offline HTML.

All output stays beside this script. This script does not modify the portfolio's
main sources, publish a site, or run the historical Tingle project tests.
"""
from __future__ import annotations

import base64
import hashlib
import json
import mimetypes
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
QA = ROOT / "qa"
ASSETS = ROOT / "assets"
PDF_NAME = "Tingle_Portfolio_Preview_v2.pdf"
HTML_NAME = "Tingle_Preview_v2.html"


def load_weasyprint():
    """Use an installed WeasyPrint, or the already available GetOut dependency."""
    try:
        from weasyprint import HTML
    except ModuleNotFoundError:
        configured = os.environ.get("WEASYPRINT_DEPS")
        local = ROOT.parents[2] / "getout-preview/.sites-checkout/qa/pdf/python-deps"
        dependencies = Path(configured) if configured else local
        if not dependencies.is_dir():
            raise SystemExit("Install weasyprint, or set WEASYPRINT_DEPS to its package directory.")
        sys.path.insert(0, str(dependencies))
        from weasyprint import HTML
    return HTML


def subset_fonts() -> None:
    from fontTools import subset
    from fontTools.ttLib import TTFont

    source_text = "\n".join((ROOT / name).read_text(encoding="utf-8")
                             for name in ["index.html", "styles.css", "app.js", "print.html"])
    source_text += "\n0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ↔→–·% /"
    font_root = Path(os.environ.get("NOTO_CJK_FONT_DIR", "/usr/share/fonts/opentype/noto"))
    for weight, out in [("Regular", "tingle-kr.woff"), ("Bold", "tingle-kr-bold.woff")]:
        source = font_root / f"NotoSansCJK-{weight}.ttc"
        if not source.is_file():
            raise SystemExit(f"Required Korean font was not found: {source}")
        options = subset.Options()
        options.retain_gids = True
        options.notdef_glyph = True
        options.notdef_outline = True
        options.recommended_glyphs = True
        font = TTFont(str(source), fontNumber=1)
        font.flavor = "woff"
        subsetter = subset.Subsetter(options=options)
        subsetter.populate(text=source_text)
        subsetter.subset(font)
        font.save(ASSETS / out)
        font.close()


def data_uri(relative: str) -> str:
    file = (ROOT / relative).resolve()
    if not file.is_relative_to(ROOT):
        raise ValueError("Asset must be inside this preview directory.")
    mime = mimetypes.guess_type(str(file))[0] or "application/octet-stream"
    if file.suffix == ".woff":
        mime = "font/woff"
    return f"data:{mime};base64," + base64.b64encode(file.read_bytes()).decode("ascii")


def build_single_html() -> None:
    css = (ROOT / "styles.css").read_text(encoding="utf-8")
    css = re.sub(r"url\(['\"]?(assets/[^)'\"]+)['\"]?\)",
                 lambda m: f'url("{data_uri(m.group(1))}")', css)
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    license_text = (ASSETS / "FONT-LICENSE.txt").read_text(encoding="utf-8")
    html = html.replace("</body>", f'<script type="text/plain" id="font-license">{license_text}</script>\n</body>')
    license_text = (ASSETS / "FONT-LICENSE.txt").read_text(encoding="utf-8")
    html = html.replace("</head>", f'<script id="font-license" type="text/plain">{license_text}</script>\n</head>')
    html = html.replace('<link rel="stylesheet" href="styles.css">', f"<style>\n{css}\n</style>")
    html = re.sub(r'(?P<attr>src|poster)="(?P<file>assets/[^\"]+)"',
                  lambda m: f'{m.group("attr")}="{data_uri(m.group("file"))}"', html)
    html = html.replace(f'href="{PDF_NAME}"', 'href="#"')
    pdf_data = base64.b64encode((ROOT / PDF_NAME).read_bytes()).decode("ascii")
    pdf_bootstrap = r"""
(() => {
  const source = document.getElementById('embedded-pdf');
  const bytes = Uint8Array.from(atob(source.textContent.trim()), char => char.charCodeAt(0));
  const url = URL.createObjectURL(new Blob([bytes], {type: 'application/pdf'}));
  document.querySelectorAll('.pdf-download').forEach(link => {
    link.href = url;
    link.download = 'Tingle_Portfolio_Preview_v2.pdf';
  });
})();
"""
    scripts = (ROOT / "app.js").read_text(encoding="utf-8") + pdf_bootstrap
    inline = (f'<script id="embedded-pdf" type="application/octet-stream">{pdf_data}</script>'
              f"\n<script>\n{scripts}\n</script>")
    html = html.replace('<script src="app.js"></script>', inline)
    (ROOT / HTML_NAME).write_text(html, encoding="utf-8")


def inspect_pdf() -> dict:
    import fitz

    path = ROOT / PDF_NAME
    document = fitz.open(path)
    if len(document) != 2:
        raise SystemExit(f"Expected exactly 2 PDF pages; found {len(document)}.")
    page_reports = []
    combined_text = []
    all_links = []
    for number, page in enumerate(document, 1):
        page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False).save(QA / f"page-{number}.png")
        text = page.get_text()
        combined_text.append(text)
        all_links.extend(link.get("uri", "") for link in page.get_links())
        words = page.get_text("words")
        outside = [w[:5] for w in words if w[0] < -0.5 or w[1] < -0.5
                   or w[2] > page.rect.width + 0.5 or w[3] > page.rect.height + 0.5]
        if outside:
            raise SystemExit(f"PDF text outside page {number}: {outside[:3]}")
        page_reports.append({"page": number, "width_pt": round(page.rect.width, 2),
                             "height_pt": round(page.rect.height, 2),
                             "link_count": len(page.get_links()), "image_count": len(page.get_images()),
                             "replacement_characters": text.count("\ufffd")})
    document.close()
    full_text = "\n".join(combined_text)
    required = ["조화평균", "33.33", "약 50", "367,518", "0.0", "115", "37", "황성현"]
    missing = [term for term in required if term not in full_text]
    if missing:
        raise SystemExit(f"PDF text extraction is missing: {missing}")
    expected_links = ["https://yu-hsh.github.io/Portfolio/assets/tingle-demo-web.mp4",
                      "https://yu-hsh.github.io/Portfolio/tingle.html"]
    if any(uri not in all_links for uri in expected_links):
        raise SystemExit("A required public video or portfolio PDF link is missing.")
    (QA / "pdf-text.txt").write_text(full_text, encoding="utf-8")
    return {"pages": page_reports, "required_text_present": True,
            "public_video_and_portfolio_links_present": True}


def main() -> None:
    QA.mkdir(exist_ok=True)
    ASSETS.mkdir(exist_ok=True)
    subset_fonts()
    HTML = load_weasyprint()
    HTML(filename=str(ROOT / "print.html"), base_url=str(ROOT)).write_pdf(str(ROOT / PDF_NAME))
    pdf_report = inspect_pdf()
    build_single_html()
    html_text = (ROOT / HTML_NAME).read_text(encoding="utf-8")
    unresolved = re.findall(r'(?:src|poster)="(?!data:)([^\"]+)"', html_text)
    if unresolved:
        raise SystemExit(f"Standalone HTML still has non-embedded assets: {unresolved}")
    files = ["assets/tingle-keyring.jpg", "assets/tingle-reason.jpg", "assets/tingle-question.jpg",
             "assets/tingle-demo-web.mp4", PDF_NAME, HTML_NAME]
    report = {"pdf": pdf_report, "standalone_html": {"unresolved_assets": unresolved,
              "contains_inline_pdf": 'id="embedded-pdf"' in html_text},
              "files": {name: {"bytes": (ROOT / name).stat().st_size,
                      "sha256": hashlib.sha256((ROOT / name).read_bytes()).hexdigest()}
                      for name in files},
              "historical_project_tests_rerun": False}
    (QA / "build-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Built {HTML_NAME} ({(ROOT / HTML_NAME).stat().st_size:,} bytes)")
    print(f"Built {PDF_NAME} ({(ROOT / PDF_NAME).stat().st_size:,} bytes; 2 pages)")
    print("Review qa/page-1.png and qa/page-2.png before accepting the layout.")


if __name__ == "__main__":
    main()
