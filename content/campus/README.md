# 캠퍼스 위치 탐색 원본

- `page.html`: 공개 웹 페이지 원본. 빌드 시 `docs/campus.html`로 게시.
- `print.html`, `print.css`: 전용 A4 1쪽 PDF 레이아웃.
- `../../docs/campus.css`: 웹 페이지 전용 스타일.
- `../../scripts/render_campus_pdf.py`: 1쪽 분량 확인 후 Campus_Portfolio.pdf 생성.

공개 Android Java 원본의 GPS, 득점, 경기 타이머, HTTP API·Socket.IO 연동(Fetch/POST·이벤트)을 대조해 수정했습니다. 당시 시연에서 확인한 범위와 현재 미검증 범위를 구분합니다. 기존 시연 화면은 지도 UI와 방 UI를 보여주며, 점수·순위나 다인 동작의 별도 증빙으로 사용하지 않습니다.
