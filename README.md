# 황성현 개발자 포트폴리오

**[웹 포트폴리오 보기](https://yu-hsh.github.io/Portfolio/)** · **[통합 PDF 다운로드](https://yu-hsh.github.io/Portfolio/Hwang_Seonghyeon_Web_Portfolio.pdf)**

게임·웹·IoT 프로젝트에서 맡은 역할과 구현·운영·검증 경험을 정리했습니다.

## 프로젝트

| 프로젝트 | 서비스 | 주요 담당 |
| --- | --- | --- |
| [Tingle](https://yu-hsh.github.io/Portfolio/tingle.html) | 성향 매칭 IoT 키링 | AI 서버 · 계산 규칙 검증 · IoT 연동 |
| [Wiki Race](https://yu-hsh.github.io/Portfolio/wiki.html) | 문서 탐색 경쟁 웹게임 | 개인 프로젝트 · 규칙 기획 · 운영·검증 |
| [GetOut](https://yu-hsh.github.io/Portfolio/getout.html) | 1대4 온라인 파티게임 | Player · Sound · Unity 연결·실기 검증 |
| [Melly](https://yu-hsh.github.io/Portfolio/melly.html) | 1:1 영상 팬미팅 | 팀장·PM · 통합 QA · Java 백엔드 수정 |
| [캠퍼스 위치 탐색](https://yu-hsh.github.io/Portfolio/campus.html) | 위치 기반 Android 게임 | 앱 구현과 서버 API 연동 |

[기술스택과 사용 경험](https://yu-hsh.github.io/Portfolio/skills.html)

## 수정과 실행

- 본문과 페이지 구성: `build_site.py`
- GetOut 확정 원본: `content/getout/page.html` (빌드 시 기존 `getout.html` 주소로 반영)
- GetOut 디자인·동작: `docs/getout.css`, `docs/getout.js`
- 디자인: `docs/styles.css`, `docs/project-backgrounds.css`
- 기술 아이콘과 레벨: `docs/technologies.css`
- 메뉴·이미지 확대: `docs/site.js`
- 이미지·영상: `docs/assets/`

Python 3.9 이상에서 다음 명령으로 HTML을 갱신하고 로컬에서 확인할 수 있습니다.

```sh
python3 build_site.py
python3 -m http.server 8000 --directory docs
```

GitHub Pages 게시 경로는 `main` 브랜치의 `/docs`입니다.

## 이미지와 자료

- GetOut 대표 이미지: 최종 발표 자료 첫 슬라이드
- Melly 대표 이미지: 랜딩페이지 원본 캡처
- Tingle 배경: 선택한 카페·키링 이미지
- 프로젝트 배경: 기존 넷마블 포트폴리오의 원본 일러스트
- 기술 아이콘: Devicon. 출처와 라이선스는 `docs/assets/icons/`에 포함

프로젝트별 AI 활용과 팀원 작업, 직접 맡은 범위를 구분해 작성했습니다. 기술 레벨은 프로젝트에서 확인된 사용 범위를 나타냅니다.

## 이전 PDF·발표자료

- [공통 포트폴리오 v1.6 PDF](Hwang_Seonghyeon_Portfolio_v1.6.pdf)
- [공통 포트폴리오 v1.6 PPTX](Hwang_Seonghyeon_Portfolio_v1.6.pptx)
- [넷마블 네오 포트폴리오](NetmarbleNeo_Portfolio_final.pdf)
- [현대오토에버 포트폴리오](황성현_현대오토에버_포트폴리오.pdf)

## 통합 웹 포트폴리오 PDF

[통합 PDF 다운로드](https://yu-hsh.github.io/Portfolio/Hwang_Seonghyeon_Web_Portfolio.pdf) · `docs/Hwang_Seonghyeon_Web_Portfolio.pdf`

`export_portfolio_pdf.py`와 GitHub Actions를 이용해 웹사이트 7개 화면을 차례대로 PDF로 연결합니다. GetOut은 `content/getout/print.html`과 `print.css`로 만든 전용 2쪽을 삽입하고, 나머지 화면은 기존 방식으로 출력합니다. PDF 목차 북마크가 포함되어 있으며, 동영상은 클릭 가능한 미리보기 이미지와 웹 원본 링크로 표시됩니다.

GetOut 전용 PDF는 `python scripts/render_getout_pdf.py`로 생성합니다. Python 의존성은 `weasyprint==70.0`이며 Noto Sans CJK KR 폰트를 사용합니다. [GetOut PDF 2쪽 보기](https://yu-hsh.github.io/Portfolio/GetOut_Portfolio.pdf)

2026-12-10에 확정한 GetOut 시안을 원래 포트폴리오에 통합했습니다. 대표 이미지, 공격 영상 두 개와 확대 범위, 본문 크기, 수정 전후 전환 도식을 유지했고, 원래 프로젝트 목록·Melly·통합 PDF 연결을 맞췄습니다. 다음 빌드에서도 확정본이 보존되도록 별도 HTML 원본을 사용합니다.
