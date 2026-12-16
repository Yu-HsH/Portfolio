# Melly 포트폴리오 확정 원본

2026-12-16에 원본 커밋과 Jira 기록을 대조해 정리한 Melly 페이지입니다.

- `page.html`: 웹 페이지 원본. `build_site.py`가 `docs/melly.html`로 복사합니다.
- `print.html`, `print.css`: 1쪽 인쇄 원본. 두 사례가 같은 페이지에서 끝나도록 구성합니다.
- `evidence.md`: 사례별 근거와 표현 범위.
- `../../docs/melly.css`, `../../docs/melly.js`: 반응형 웹 스타일과 이미지 확대.
- `../../docs/assets/melly/`: 한국어 웹 폰트와 라이선스.

## 생성

```bash
python build_site.py
python scripts/render_melly_pdf.py
python export_portfolio_pdf.py --replace-approved-sections
```

전용 PDF는 `docs/Melly_Portfolio.pdf`에 생성합니다. 통합본은 기존 프로젝트 순서와 책갈피를 유지하고 Melly 부분을 1쪽으로 교체합니다. GitHub Actions 전체 생성에도 같은 전용 인쇄 원본을 사용합니다. 렌더러와 통합 생성기는 Melly가 정확히 1쪽인지 검사합니다.

웹은 서비스·담당 역할과 두 사례를 한 페이지 분량으로 묶습니다. 넓은 화면에서는 두 사례를 나란히, 작은 화면에서는 순서대로 배치합니다. 고정 높이나 내용 숨김으로 분량을 제한하지 않습니다.

## 편집 원칙

- 서비스 흐름 → 직접 담당 범위 → 문제·판단·수정·확인 순서.
- 자막 사례는 **팬 호출 시 자막 에이전트 준비 요청**의 실패 처리 변경입니다.
- Mockito 기대값 변경을 실행 테스트 통과나 실제 통화 성공으로 확대하지 않습니다.
- 다음 팬 사례에서 직접 재현·조사·검토와 담당자의 코드 수정을 구분합니다.
- NO_SHOW 연쇄는 조사 가설입니다. 데이터 정정 완료나 재발 0건으로 표현하지 않습니다.
- 기존 랜딩·통화·대기열 화면 및 배경을 사용하고, 성과 수치를 새로 만들지 않습니다.

## 폰트

Noto Sans CJK KR Regular/Bold의 페이지 사용 문자 서브셋입니다. 문장을 크게 바꿀 때 새 글자가 웹 폰트에 포함되는지 확인합니다. 누락 시 한국어 시스템 폰트로 대체됩니다. 원본 라이선스는 `docs/assets/melly/FONT-LICENSE.txt`에 포함합니다.
