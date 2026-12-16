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

[자기소개](https://yu-hsh.github.io/Portfolio/about.html) · [스킬과 경험 수준](https://yu-hsh.github.io/Portfolio/skills.html)

## 수정과 실행

- 공통 페이지 구성: `build_site.py`
- 자기소개 원고: `content/profile/overview.html` (홈페이지 상단·`about.html`·전용 PDF에서 공유)
- 스킬 원고: `content/profile/skills.html` (`skills.html`·전용 PDF에서 공유)
- 자기소개·스킬 디자인: `docs/profile.css`, `content/profile/print.css`
- GetOut 확정 원본: `content/getout/page.html` (빌드 시 기존 `getout.html` 주소로 반영)
- GetOut 디자인·동작: `docs/getout.css`, `docs/getout.js`
- Tingle 확정 원본: `content/tingle/page.html` (빌드 시 기존 `tingle.html` 주소로 반영)
- Tingle 디자인·동작: `docs/tingle.css`, `docs/tingle.js`
- Wiki Race 확정 원본: `content/wiki/page.html` (빌드 시 기존 `wiki.html` 주소로 반영)
- Wiki Race 디자인·동작: `docs/wiki.css`, `docs/wiki.js`
- Melly 확정 원본: `content/melly/page.html`
- 캠퍼스 위치 탐색 확정 원본: `content/campus/page.html` (전용 1쪽 인쇄 레이아웃과 함께 관리)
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

## 이전 PDF·발표자료 (참고·보관용, 최신 제출본 아님)

- [공통 포트폴리오 v1.6 PDF](Hwang_Seonghyeon_Portfolio_v1.6.pdf)
- [공통 포트폴리오 v1.6 PPTX](Hwang_Seonghyeon_Portfolio_v1.6.pptx)
- [넷마블 네오 포트폴리오](NetmarbleNeo_Portfolio_final.pdf)
- [현대오토에버 포트폴리오](황성현_현대오토에버_포트폴리오.pdf)

## 통합 웹 포트폴리오 PDF

[통합 PDF 다운로드](https://yu-hsh.github.io/Portfolio/Hwang_Seonghyeon_Web_Portfolio.pdf) · `docs/Hwang_Seonghyeon_Web_Portfolio.pdf`

`export_portfolio_pdf.py`와 GitHub Actions를 이용해 자기소개·스킬과 5개 프로젝트를 PDF로 연결합니다. 자기소개 1쪽·스킬 1쪽·Tingle 2쪽·Wiki Race 3쪽·GetOut 2쪽·Melly 2쪽·캠퍼스 위치 탐색 1쪽을 각각 전용 인쇄 레이아웃으로 구성해 통합 PDF 12쪽을 생성합니다. 자기소개와 스킬은 각각 공통 웹 원고를 사용하며 통합 PDF에서도 별도의 한 쪽으로 끝납니다. PDF 목차 북마크가 포함되어 있으며, 동영상은 클릭 가능한 미리보기 이미지와 웹 원본 링크로 표시됩니다.

전용 PDF는 다음 명령으로 생성합니다. Python 의존성은 `weasyprint==70.0`, `pypdf`이며 Noto Sans CJK KR 폰트를 사용합니다.

```sh
python scripts/render_profile_pdf.py
python scripts/render_tingle_pdf.py
python scripts/render_wiki_pdf.py
python scripts/render_getout_pdf.py
python scripts/render_melly_pdf.py
python scripts/render_campus_pdf.py
python export_portfolio_pdf.py
python scripts/check_pdf_links.py --combined
```

[자기소개 PDF 1쪽 보기](https://yu-hsh.github.io/Portfolio/Introduction.pdf) · [스킬 PDF 1쪽 보기](https://yu-hsh.github.io/Portfolio/Skills.pdf) · [Tingle PDF 2쪽 보기](https://yu-hsh.github.io/Portfolio/Tingle_Portfolio.pdf) · [Wiki Race PDF 3쪽 보기](https://yu-hsh.github.io/Portfolio/Wiki_Race_Portfolio.pdf) · [GetOut PDF 2쪽 보기](https://yu-hsh.github.io/Portfolio/GetOut_Portfolio.pdf) · [Melly PDF 2쪽 보기](https://yu-hsh.github.io/Portfolio/Melly_Portfolio.pdf) · [캠퍼스 위치 탐색 PDF 1쪽 보기](https://yu-hsh.github.io/Portfolio/Campus_Portfolio.pdf)

자기소개·스킬·Tingle·Wiki Race·GetOut·Melly·캠퍼스 위치 탐색의 인쇄 원본만 바뀌었을 때는 기존 통합 PDF의 해당 구간만 교체할 수 있습니다. 이 명령은 기존 PDF의 책갈피로 구간을 찾아 나머지 페이지와 링크를 보존합니다. 이전에 합쳐진 소개·스킬 1쪽 구성, 오래된 소개·스킬 5쪽 구성, 현재의 각 1쪽 구성 모두 지원합니다. 다른 프로젝트의 내용도 바뀌었다면 위의 전체 생성 명령을 사용합니다.

```sh
python export_portfolio_pdf.py --replace-approved-sections
```

2026-12-10에 확정한 GetOut 시안을 원래 포트폴리오에 통합했습니다. 대표 이미지, 공격 영상 두 개와 확대 범위, 본문 크기, 수정 전후 전환 도식을 유지했고, 원래 프로젝트 목록·Melly·통합 PDF 연결을 맞췄습니다. 다음 빌드에서도 확정본이 보존되도록 별도 HTML 원본을 사용합니다.

2026-12-14에 확정한 Tingle v5도 원래 페이지에 통합했습니다. 설문 질문·점수 예시를 먼저 보여 준 뒤 양방향 매칭과 AI 설명으로 이어지며, 전용 2쪽 구성은 통합 PDF에서도 유지합니다. 두 프로젝트의 웹 페이지에는 이전에 선택한 배경 이미지를 다시 적용했습니다.

2026-12-16에 확정한 Wiki Race 개조식 원고를 기존 `wiki.html`과 통합 PDF에 반영했습니다. 게임 소개·담당 역할·기능 선택·성능 개선·운영 검증을 3쪽으로 구성하며, 승인한 수치와 조건, 대표·배경 이미지와 아이템 이미지를 유지했습니다. 전용 PDF 생성과 GitHub Actions에도 Wiki Race를 등록해 이후 빌드에서 같은 구성을 사용합니다.

2026-12-16에 Melly 원본 커밋과 Jira 이슈를 대조해 사례를 개조식으로 정리했습니다. 자막 준비 요청의 실패 격리와 인플루언서 종료 흐름의 재현·수정 코드 대조를 중심으로 웹 페이지와 전용 2쪽 PDF를 유지합니다. Mockito 검사 기준과 코드 대조 범위를 명시하고, NO_SHOW 연쇄는 조사 가설로 구분했습니다.

2026-12-16에 자기소개와 스킬을 독립된 한 페이지로 각각 정리했습니다. 자기소개는 한 줄 소개와 프로젝트에서 드러난 강점·협업 방식·교육·자격을 담고, 스킬은 3단계 경험 수준의 기준과 수행 가능한 작업을 연결합니다. 두 페이지 모두 웹과 PDF가 같은 원고를 사용하며, 홈페이지의 자기소개 아래에는 기존 프로젝트 목록이 이어집니다.

2026-12-16 최종 검토를 반영하여 졸업작품의 앱 구현·통신 흐름·2인 시연 범위와 남은 개선점을 1쪽으로 정리했습니다. 자기소개·스킬의 경험 근거와 Tingle 합성 검증 입력을 명확히 하고, 비공개 증빙 접근 권한 안내·홈페이지 통합 PDF 링크를 추가했습니다. PDF 생성 시 실제 클릭 가능한 근거 링크와 통합본 페이지별 링크 보존을 검사합니다.
