# Tingle 확정 원본

2026-12-14 승인한 v5의 설문 예시 → 양방향 매칭 → AI 설명 순서를 원래 포트폴리오에 반영했습니다.

- 웹 원본: `page.html` → `python build_site.py` → `docs/tingle.html`
- 웹 스타일·동작: `docs/tingle.css`, `docs/tingle.js`
- 기존 카페 배경: `docs/assets/backgrounds/tingle-cafe-background.webp`
- PDF 원본: `print.html`, `print.css` → `python scripts/render_tingle_pdf.py`
- 전용 PDF: `docs/Tingle_Portfolio.pdf` (2쪽)
- 통합 PDF: `export_portfolio_pdf.py`가 Tingle 위치에 전용 PDF를 삽입

승인된 검토안 소스 커밋은 `9e35ebbcd2a3aae11b19cf527929deb33c270db7`입니다. 통합 과정에서는 제목·파일 경로·프로젝트 이동·PDF 연결을 조정하고 기존 배경을 복원했습니다.

## 수치와 담당 범위

- 5,987개 테스트 입력에서 비교한 수치 367,518개가 모두 일치했습니다. 사용자·매칭 횟수가 아닙니다.
- 연락 빈도 예시는 한 항목의 선호 충족도(0~1)이며, 뒤의 100점 기준 매칭 사례와 구분합니다.
- 양방향 요약 점수는 조화평균입니다. 각 방향 점수·정보 충분도와 필수 조건을 별도로 확인합니다.
- 매칭 알고리즘은 팀 설계입니다. 본인 담당은 계산 규칙 정리·Python 이식·검증·설명 생성 서버입니다.
- 키링 제작과 펌웨어는 IoT 파트의 작업입니다.
- `contact.json`, `parity.json`, `counts.json`은 검토 과정에서 확인한 계산·검증 근거입니다. 이번 통합은 게임·서버 테스트를 새로 실행했다는 뜻이 아닙니다.
