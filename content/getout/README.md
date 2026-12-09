# GetOut 확정 원본

2026-12-10 사용자 승인에 따라 기존 포트폴리오의 `getout.html`에 통합한 시안입니다.

- 웹 원본: `page.html` → `python build_site.py` → `docs/getout.html`
- 웹 스타일과 동작: `docs/getout.css`, `docs/getout.js`
- 이미지·영상·웹 폰트: `docs/assets/getout/`
- PDF 원본: `print.html`, `print.css` → `python scripts/render_getout_pdf.py`
- 전용 PDF: `docs/GetOut_Portfolio.pdf` (2쪽)
- 통합 PDF: `export_portfolio_pdf.py`가 GetOut 위치에 전용 PDF를 삽입

미리보기 소스 커밋 `f3b04353258c126e0917960fe0ddb6380d87c38d`의 승인 디자인·본문을 유지했습니다. 통합 과정에서는 파일 경로, 프로젝트 간 이동, 전체 PDF 링크만 맞췄습니다.

## 근거

- 공격 모션: https://ssafy.atlassian.net/browse/S15P21E101-414
- 공용 입력 수명주기: https://ssafy.atlassian.net/browse/S15P21E101-306
- AudioSource 풀: https://ssafy.atlassian.net/browse/S15P21E101-389

공격 승인 신호는 Interaction 팀원, Player 애니메이션 연결은 본인의 담당입니다. 영상 두 개는 서로 다른 시연이며 동기화된 캡처로 설명하지 않습니다. 약 2.19배속은 애니메이션 설정값이며 성능 개선율이 아닙니다. 사운드 풀 16개는 초기 설계값으로 표기합니다. 실기·테스트 결과는 프로젝트 당시 기록이며 이번 포트폴리오 통합에서 게임 테스트를 다시 실행한 것이 아닙니다.
