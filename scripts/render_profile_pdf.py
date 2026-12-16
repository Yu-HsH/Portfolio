#!/usr/bin/env python3
"""Render separate one-page introduction and skills PDFs, plus a two-page bundle."""
from pathlib import Path
import re
from urllib.parse import urljoin

from pypdf import PdfReader, PdfWriter
from weasyprint import CSS, HTML

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'content' / 'profile'
DOCS = ROOT / 'docs'
LIVE = 'https://yu-hsh.github.io/Portfolio/'
PAGES = [
    ('overview.html', 'Introduction.pdf', '자기소개', 'introduction-page'),
    ('skills.html', 'Skills.pdf', '기술과 사용 경험', 'skills-page'),
]


def main():
    template = (SOURCE / 'print.html').read_text(encoding='utf-8')
    if template.count('{{PROFILE_CONTENT}}') != 1:
        raise RuntimeError('The print template must contain one content slot')
    candidates = []
    bundle = DOCS / 'Profile_Skills.pdf'
    bundle_candidate = bundle.with_name(bundle.stem + '.pending.pdf')
    try:
        writer = PdfWriter()
        for source_name, output_name, title, body_class in PAGES:
            content = (SOURCE / source_name).read_text(encoding='utf-8')
            content = re.sub(
                r'href="([^"]+)"',
                lambda match: f'href="{urljoin(LIVE, match.group(1))}"',
                content,
            )
            document = (template.replace('{{PROFILE_CONTENT}}', content)
                        .replace('{{PAGE_TITLE}}', title)
                        .replace('{{BODY_CLASS}}', body_class))
            output = DOCS / output_name
            candidate = output.with_name(output.stem + '.pending.pdf')
            candidates.append((candidate, output))
            HTML(string=document, base_url=str(DOCS) + '/').write_pdf(
                candidate, stylesheets=[CSS(filename=str(SOURCE / 'print.css'))],
                pdf_tags=True,
            )
            reader = PdfReader(str(candidate))
            if len(reader.pages) != 1:
                raise RuntimeError(f'{title} must fit one page; got {len(reader.pages)}')
            start = len(writer.pages)
            writer.append(reader, import_outline=False)
            writer.add_outline_item(title, start)
        writer.add_metadata({'/Title': '황성현 · 자기소개와 기술 경험', '/Author': '황성현'})
        with bundle_candidate.open('wb') as stream:
            writer.write(stream)
        if len(PdfReader(str(bundle_candidate)).pages) != 2:
            raise RuntimeError('The introduction and skills bundle must have two pages')
        for candidate, output in candidates:
            candidate.replace(output)
            print(f'Created {output}: 1 page, {output.stat().st_size:,} bytes')
        bundle_candidate.replace(bundle)
        print(f'Created {bundle}: 2 pages, {bundle.stat().st_size:,} bytes')
    finally:
        for candidate, _ in candidates:
            candidate.unlink(missing_ok=True)
        bundle_candidate.unlink(missing_ok=True)


if __name__ == '__main__':
    main()
