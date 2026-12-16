# Wiki Race — 게임·선택·역할 근거

검토일: 2026-12-14 (Asia/Seoul). 게임 저장소 기준: `e16028f4fdf6ab328bd10c7b0c5484f618330054`. 아래의 ‘현재’는 해당 소스 기준이며 새 운영 플레이나 성능 측정을 뜻하지 않는다.

## 1. 게임과 현재 기능

**소개 원고**

> 위키백과의 본문 링크를 따라 목표 문서에 먼저 도착하는 경쟁 웹게임.

- **싱글·오늘의 탐험:** 목표를 고르거나 하루의 공통 시작·목표 코스에 도전. 시간과 이동 횟수를 기록한다.
- **1:1·3–8인 대전:** 같은 코스에서 경쟁하고 상대의 진행 상황과 경기 결과를 확인한다.
- **아이템 선택:** 최대 두 개를 보유하며 탐색·방해·방어·복귀 도구를 상황에 맞게 사용한다.
- **누적 기록:** XP·레벨, 최근 탐험 기록, 업적 보상, 프로필 장착 요소를 제공한다.

**현재 코드 근거**

- [게임 정의·싱글·온라인·일일 랭킹 — MainPage.jsx L681–708](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/pages/MainPage.jsx#L681-L708)
- [XP·레벨·전적·랭킹 — MainPage.jsx L515–574](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/pages/MainPage.jsx#L515-L574)
- [17종 아이템의 역할 — MultiplayerPage.jsx L18–40](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/pages/MultiplayerPage.jsx#L18-L40)
- [1:1 시작 규칙·아이템 2칸 — MultiplayerPage.jsx L52–58](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/pages/MultiplayerPage.jsx#L52-L58)
- [1:1·3–8인 모드 — MultiplayerPage.jsx L201–206](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/pages/MultiplayerPage.jsx#L201-L206)

대표 아이템 예시: 먹물(문서 일부 가림), 역링크패링(공격 경고 후 대응), 링크만 보기(현재 문서의 이동 가능한 링크 목록), 책갈피(문서 표시·복귀). ‘17종’만 크게 내세우기보다 이 행동을 먼저 설명한다. 현재 이름은 [s5UiContract.js L3–10](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/components/group-items-jungle/s5UiContract.js#L3-L10)에서 확인된다.

## 2. 사용자의 선택 이유가 명시된 사례

### 우선 추천 A — 빠른 링크를 필요할 때 쓰는 탐색 도구로 전환

**포트폴리오용 짧은 원고**

- **상황:** 본문이 잘려 링크가 보이지 않던 문제를 빠른 링크 목록으로 보완.
- **판단:** 본문 전체가 표시된 뒤에는 기본 목록을 계속 둘 이유가 줄어듦.
- **변경:** 기본 빠른 링크를 제거하고 ‘링크만 보기’ 아이템으로 전환.
- **선택 이유:** 생각나는 단어를 입력하는 검색과, 갈 곳이 떠오르지 않을 때 목록을 훑는 탐색을 다른 도구로 구분.
- **결과:** 본문 링크로 이동하는 기본 행동과, 필요할 때 보조 도구를 사용하는 선택을 분리.

`[사용자 결정, 2026-09-30]`가 명시돼 있다. 이 결과는 기능 구성의 변화이며 재미·몰입도 개선율을 측정한 것은 아니다.

- [결정과 이유 — 01-CONFIRMED-SPEC.md L16](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/wiki-race-2.0-handoff/01-CONFIRMED-SPEC.md#L16)
- [기본 빠른 링크 제거 — 같은 문서 L63–65](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/wiki-race-2.0-handoff/01-CONFIRMED-SPEC.md#L63-L65)
- [현재 탐색 아이템 — MultiplayerPage.jsx L35–37](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/pages/MultiplayerPage.jsx#L35-L37)

### 우선 추천 B — 1:1 대기실을 공통 목표 규칙에 맞춤

**포트폴리오용 짧은 원고**

- **문제:** 화면의 ‘상대가 풀 목표’ 안내와 서버의 공통 목표 검사가 어긋남.
- **판단:** 두 사람이 같은 코스를 경쟁한다는 규칙에 맞게 목표 결정 주체와 시작 조건을 단순화.
- **변경:** 방장이 공통 목표를 선택하고 두 사람이 같은 시작·목표로 출발. 개별 제출·일치 확인과 READY 단계를 제거.
- **결과:** 목표 선택→두 명 입장→방장 시작으로 대기실 행동과 경기 규칙을 맞춤.

`[사용자 결정, 2026-10-01]`가 명시돼 있다. 당시 명세는 구현 전 기록이므로 아래 현재 코드·10월 6일 운영 검증을 함께 참조한다.

- [문제·사용자 결정 — 01-CONFIRMED-SPEC.md L18](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/wiki-race-2.0-handoff/01-CONFIRMED-SPEC.md#L18)
- [현재 대기실 규칙 — MultiplayerPage.jsx L52–53](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/pages/MultiplayerPage.jsx#L52-L53)
- [운영 공통 목표·동일 시작·결과 복구 확인 — RELEASE-2026-10-06.md L25–31](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/RELEASE-2026-10-06.md#L25-L31)

### 보조 선택 — 보상 분류 정리

- **문제:** 배지는 칭호와 의미가 겹치고, 그림은 아이콘과 겹침.
- **결정:** 아이콘·칭호·프레임·배경으로 구분하고 기존 배지 보상은 아이콘·칭호로 전환.
- **이유:** 획득한 보상을 랭킹에서도 보여주고 각 장착 요소의 역할을 구분.

- [사용자 결정 2026-10-03 — 확정명세 L17](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/wiki-race-2.0-handoff/01-CONFIRMED-SPEC.md#L17)
- [후속 구현·보상 미리보기·장착·공개 카드 — REWARD-DISCOVERY-IDENTITY-2026-11-30.md L8–16](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/qa/REWARD-DISCOVERY-IDENTITY-2026-11-30.md#L8-L16)

### 하루 한 코스를 유지한 이유

- 하루 세 코스 전환은 일일 코스 UNIQUE·발급 함수·게스트 권한 경로를 함께 바꾸는 작업이었다.
- 사용자는 비용 대비 기능 가치가 낮다고 보고 하루 한 코스를 유지하며 진행을 우선했다.
- **공정성이나 재미 때문에 한 코스를 골랐다고 쓰면 근거를 넘는다.** 확인된 이유는 변경 비용과 범위 조절이다.

- [사용자 결정 2026-09-28 — 확정명세 L15](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/wiki-race-2.0-handoff/01-CONFIRMED-SPEC.md#L15)

최대 두 개 보유와 패링 기능의 현재 구현은 확인했지만, ‘왜 하필 두 개인가’라는 비교·선택 이유는 이번 조사에서 별도로 확인하지 못했다. 임의로 ‘인지 부하 감소’ 등의 이유를 추가하지 않는다.

## 3. 이미지 출처와 쓰임

| 파일 | 권장 쓰임 | 확인 범위 |
|---|---|---|
| `wiki-source/docs/ops/assets/pr71-production-play-20261129.jpg` | 첫 장의 모드 소개 | 2026-11-29 운영 배포 후 실제 PLAY 화면. 세 모드 카드·버튼이 보임 |
| `portfolio-main/docs/assets/wiki-play.jpg` | 핵심 플레이 설명 | 기존 포트폴리오의 문서 탐색 화면. 알레르기→넷플릭스의 시작·목표 표시. 중간 경로·완주 결과는 만들지 않음 |
| `portfolio-main/docs/assets/wiki-home.jpg` | 홈·일일 코스·기록 소개 | 기존 포트폴리오 실제 홈 화면 |
| `portfolio-main/docs/assets/backgrounds/wiki-netmarble-background.jpg` | 기존 배경 스타일 유지 | 게임 플레이 증거를 대신하지 않는 장식 배경 |
| `wiki-source/docs/qa/reward-discovery-2026-11-30/profile-390.jpg` | 보상 미리보기·장착 UI | 실제 컴포넌트+통제 fixture의 브라우저 캡처 |
| 같은 폴더 `ranking-desktop.jpg`, `lobby-390.jpg` | 공개 프로필·모바일 배치 보조 예시 | 실제 운영 멀티플레이 세션 캡처는 아님 |
| 같은 폴더 `items-search-320.jpg`, `items-parry-390.jpg` | 모바일 탐색·공격 대응 UI 검토 | 상단에 fixture 제어판이 포함돼 있음. 메인 실제 플레이 사진으로 쓰기에는 덜 적합 |

- [운영 PLAY 사진과 확인 범위 — PR71-PRODUCTION-RELEASE-2026-11-29.md L87–102](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/PR71-PRODUCTION-RELEASE-2026-11-29.md#L87-L102)
- [운영 PLAY 이미지 원본](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/assets/pr71-production-play-20261129.jpg)
- [fixture 범위 — REWARD-DISCOVERY-IDENTITY-2026-11-30.md L18–38](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/qa/REWARD-DISCOVERY-IDENTITY-2026-11-30.md#L18-L38)
- [fixture 이미지 목록 — 같은 문서 L66–74](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/qa/REWARD-DISCOVERY-IDENTITY-2026-11-30.md#L66-L74)

## 4. 역할 범위

기존 포트폴리오의 명시 범위를 유지한다.

> 코드 구현에는 AI를 주로 활용했습니다. 게임 규칙과 변경 범위를 정하고, 운영 배포와 장애 재현·검증을 맡았습니다.

- **사용자:** 규칙·변경 범위 결정, 실제 플레이 제보와 재현, 운영 적용 판단, 수정·검증 결과 확인.
- **AI 협업:** 코드 구현, 자동화된 검증, 문서·검증 결과 정리.
- 코드 전체를 직접 작성했다거나 모든 자동화 테스트를 사용자가 직접 설계·구현했다는 서술로 확대하지 않는다.
- [기존 역할 문구 — Portfolio/docs/wiki.html, 기준 e52e58b](https://github.com/Yu-HsH/Portfolio/blob/e52e58b05fcac7aea60ff25ccf588e3966771b09/docs/wiki.html)

## 5. 현재 소스와 옛 문서의 차이

- `docs/agent/CURRENT.md`는 2026-11-30 기준으로 현재 main보다 뒤처져 있다.
- 옛 확정명세의 ‘그룹에 아이템 없음’은 이후 S5 구현으로 현재 기능과 다르다.
- `MultiplayerPage.jsx:55`의 ‘아이템전은 정해진 코스’ 안내도 오래된 문구다. 현재 새 그룹 아이템 방은 자유 Wikipedia 이동 경로를 사용한다.
- 자유 탐색 근거: [S5-FREE-WIKIPEDIA-NAVIGATION.md L3–13](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/design/S5-FREE-WIKIPEDIA-NAVIGATION.md#L3-L13), [ProductGroupItemsRoute.jsx L524–550](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/components/group-items-jungle/ProductGroupItemsRoute.jsx#L524-L550).
- 2026-11-29 방어 아이템 한 개 제한 문서는 당시 제안이다. 최종 운영 적용 여부는 이 조사로 확정하지 않았다.
- 격리·fixture 검증 결과와 운영 실측 효과를 같은 성과로 합치지 않는다.
