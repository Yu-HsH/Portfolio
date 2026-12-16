# 자기소개 · 기술과 사용 경험

자기소개와 스킬을 합쳐 웹·PDF 한 페이지 분량으로 구성합니다.

- `overview.html`: 공통 본문. 홈페이지 상단과 `skills.html`, 전용 PDF에서 함께 사용합니다.
- `print.html`: 공통 본문을 넣는 인쇄 템플릿. `{{PROFILE_CONTENT}}` 위치에 렌더러가 본문을 삽입합니다.
- `print.css`: A4 한 쪽 인쇄 스타일.
- `../../docs/profile.css`: 웹 스타일. 기술 아이콘과 경험 범위를 유지하며 좁은 화면에서는 세로로 배치합니다.
- `../../docs/assets/profile/`: Noto Sans CJK KR 페이지 문자 서브셋. 라이선스 포함.

기존 기술 8행은 Android 연동 기술과 Wiki Race의 프런트엔드·DB 경험을 합쳐 6행으로 정리했습니다. 경험 범위는 기존 구현·검증 / 수정·연동 / 활용·운영 / 협업·검증 분류를 유지합니다. Wiki Race의 AI 구현 활용과 Melly의 Mockito 기대값 수정 범위를 명시합니다.

```sh
python build_site.py
python scripts/render_profile_pdf.py
python export_portfolio_pdf.py --replace-approved-sections
```

`docs/Profile_Skills.pdf`는 정확히 1쪽이어야 합니다. 통합 PDF의 이전 소개·스킬 구간을 이 한 쪽으로 교체하며, 대표 프로젝트 상세는 다음 쪽부터 이어집니다. 웹 홈페이지의 프로젝트 목록은 소개·스킬 블록 아래에 유지합니다.
