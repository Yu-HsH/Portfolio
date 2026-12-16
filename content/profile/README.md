# 자기소개 1쪽 · 스킬 1쪽

자기소개와 스킬을 독립된 웹 화면과 A4 한 쪽으로 각각 구성합니다.

- `overview.html`: 자기소개 원고. 홈페이지 상단·`about.html`·`Introduction.pdf`에서 공유합니다.
- `skills.html`: 스킬 원고. `skills.html`·`Skills.pdf`에서 공유합니다.
- `print.html`, `print.css`: 두 원고를 각각 한 쪽으로 출력하는 공통 템플릿과 인쇄 스타일.
- `../../docs/profile.css`: 반응형 웹 스타일.
- `../../docs/assets/profile/`: Noto Sans CJK KR 페이지 문자 서브셋과 라이선스.

## 자기소개

한 줄 소개는 ‘기능을 구현하고, 실제 사용에서 드러난 문제를 개선하는 개발자’입니다. GetOut의 Player·Sound 구현, Tingle의 계산·연동 기준 정리, Wiki Race의 운영 개선 판단을 근거로 연결합니다. Melly의 PM·검토 역할과 AI 활용 범위, 교육·자격을 함께 표시합니다.

## 스킬 수준 기준

- Lv.3 기능 구현·검증: 담당 기능을 구성하고 결과와 동작을 검증한 경험.
- Lv.2 수정·연동: 기존 코드를 수정하거나 외부 기능을 연결한 경험.
- Lv.1 활용·운영: 서비스에 활용하고 운영 동작·변경 결과를 확인한 경험.

문서·AI 도구를 참고한 작업을 포함한 프로젝트 수행 범위입니다. 기술 전체에 대한 시험 점수나 독립 구현 능력을 뜻하지 않습니다. C#·Unity와 Photon Fusion을 나누어 Player 구현과 네트워크 연동 범위를 구분합니다. Git·Jira는 협업 도구 사용 경험으로 따로 표시합니다.

## 생성

```sh
python build_site.py
python scripts/render_profile_pdf.py
python export_portfolio_pdf.py --replace-approved-sections
```

렌더러는 `docs/Introduction.pdf`와 `docs/Skills.pdf`가 각각 1쪽인지 검사한 뒤, 이전 링크를 위한 `docs/Profile_Skills.pdf` 2쪽 묶음도 생성합니다. 통합본은 자기소개 1쪽 → 스킬 1쪽 → 프로젝트 상세 순서입니다. 기존에 소개·스킬이 합쳐진 PDF와 오래된 분리 PDF도 책갈피 기준으로 교체할 수 있습니다. 홈페이지의 프로젝트 목록은 자기소개 블록 아래에 유지합니다.
