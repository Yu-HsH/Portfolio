# Wiki Race 확정 원고

2026-12-16 사용자 승인으로 원 포트폴리오에 반영. 2026-12-15 개조식 수정본의 내용·수치·검증 조건·이미지·3쪽 구성을 유지합니다.

- `page.html`: 기존 `docs/wiki.html`로 복사하는 웹 원고
- `print.html`, `print.css`: 전용 A4 3쪽 원고
- `docs/wiki.css`, `docs/wiki.js`: 승인된 디자인과 이미지 확대 동작
- `docs/assets/wiki/`: 승인 시안의 이미지·아이템·한글 글꼴·라이선스
- `scripts/render_wiki_pdf.py`: `docs/Wiki_Race_Portfolio.pdf` 생성
- `export_portfolio_pdf.py --replace-approved-sections`: 기존 통합 PDF의 승인 프로젝트 구간 교체

웹 상단·하단에 원 포트폴리오, 다음 프로젝트(GetOut), 전용·통합 PDF를 연결했습니다. 인쇄본의 페이지 하단에는 공개 Wiki 페이지 링크를 추가했습니다. 측정 날짜와 고정 커밋 근거는 기존 승인본을 유지합니다.

## 근거

`evidence-gameplay.md`, `evidence-troubleshooting.md`, `evidence-latest.md`에 원문과 각 수치의 검증 범위를 기록했습니다. AI 활용과 직접 맡은 범위는 본문에서도 구분합니다. 포트폴리오 반영 과정에서 게임 코드·DB·운영 측정은 변경하지 않았습니다.
