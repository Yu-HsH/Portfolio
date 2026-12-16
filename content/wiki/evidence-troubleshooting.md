# Wiki Race — 검색·요청 감축·보상 보존 근거

검토일: **2026-12-14 KST**. 포트폴리오에 넣은 수치, 결정, 역할의 범위를 확인하기 위한 참고 문서다. 저장소의 기존 코드·측정 보고서·운영 기록을 읽어 확인했다. 이번 포트폴리오 작업에서 게임, 성능 시험, CI, 운영 DB 검증을 새로 실행하지 않았다.

읽은 게임 저장소 main: **`e16028f4fdf6ab328bd10c7b0c5484f618330054`**, 2026-12-09, `fix(group): align start countdowns and remove duplicate item start cards (#89)`.

이 문서의 게임 저장소 링크는 위 확인 커밋에 고정했다. 과거 측정값의 기준 커밋·날짜는 별도로 적는다. main에 코드가 존재하는 사실과 현재 운영에서 같은 성능이 재현된다는 주장은 구분한다.

## 1. 검색 아이템 — 75회 중 성공 68회에서 75회로

### 검증 기준

- 측정일: **2026-11-03 KST**.
- 이전 코드: 보안 보완 `fdd7190`, 2026-11-02.
- 이후 코드: **`96fec9b4c7d1adb5cc4a9d8df54a2896914633c1` + 당시 미커밋 후보**.
- 이후 제품 소스 fingerprint: **`a449f156fd3e92f56098fa79e174d37d7ad7780d16584f9b8c075697cfafff62`**.
- 실제 한국어 위키백과 5개 문서의 동일 page/revision을 사용했다. 문서별 검색 정제 캐시가 없는 준비 5회와 재사용 10회, 합계 75회다.
- 두 비교군 모두 원본 링크 그래프는 이미 준비된 상태였다. Wikipedia CDN·네트워크를 통제하지 않았으며 모든 요청에서 isolate를 강제 재시작한 시험도 아니다.
- 최초 측정 보고서 당시 판정은 로컬 성능 게이트 통과, Production HOLD였다.

### 문제·대안·수정

- 큰 HTML을 검색용으로 정제하는 동안 반복 class 검사·배열 생성, 문단·목록·링크의 하위 텍스트 재귀 결합, href와 제목의 반복 정규화가 비용을 만들었다.
- 텍스트 유무를 아래에서 위로 한 번 계산해 렌더에 재사용하고, 출력 배열과 같은 링크의 목적지 계산을 재사용했다.
- 파싱을 모두 한 AST로 합치는 방법은 HTML5 구조 보정, `pre`의 선행 줄바꿈, 텍스트 노드 경계를 바꿀 수 있어 제외했다. HTML·텍스트·링크와 검색 결과의 동등성을 유지했다.
- 모든 문서를 경기 전에 미리 준비하는 방법은 시작 지연과 불필요한 외부 요청·CPU 비용이 생길 수 있어 선행 조건으로 넣지 않았다. 입장 후 비동기 준비는 추가 소유권·취소·동시성·용량 설계가 필요한 미구현 대안으로 남겼다.
- 문서 바이트 크기만으로 CPU 비용을 보장할 수 없으므로 큰 문서를 일괄 금지하는 방식도 추가하지 않았다.

### 결과와 15초의 의미

| 구분 | 수정 전 | 수정 후 |
|---|---:|---:|
| 같은 75회 검증의 성공 | 68회 | 75회 |
| 실행 한도 초과 실패 | 7회 | 0회 |

추가로 약 **5,696,443bytes(약 5.7MB)** 문서를 매 요청 전 검색 정제 캐시를 삭제한 상태에서 20회 준비했다. 20회 모두 성공했고, 전체 응답 시간의 p50/p95/max는 **3,328 / 3,796 / 3,918ms**였다.

검색 제한 시간은 활성화부터 원래 **15초**이며 문서 준비 시간도 그 안에 포함된다. 추가 20회에서 준비 응답 후 최소 잔여 시간은 **11,082ms(약 11.1초)**다. 이것은 서버 준비 응답 기준의 잔여 시간이며 실제 화면 노출 지연까지 포함한 UI 사용 시간을 직접 뜻하지 않는다. 별도 UI 20회 검증의 큰 문서 최초 준비 최소 잔여는 11,195ms로 다른 표본이다.

권장 표현:

> 같은 문서·판본의 75회 검증에서 성공 68 → 75회, 실행 한도 초과 7 → 0회. 약 5.7MB 문서 최초 준비 20회도 모두 성공했으며, 준비 응답 후 제한시간이 최소 약 11.1초 남았습니다.

필수 범위:

> 2026.11.03 · 격리 환경 · 5개 문서 × 최초 준비 5회·재사용 10회.

운영 성공률 100%, 현재 전체 검색 지연 개선율, 모든 문서의 처리 보장으로 확대하지 않는다. 11.1초는 자동 환급·시간 연장으로 얻은 값이 아니다.

### 현재 main과 후속 릴리즈 연결

현재 main의 `document.mjs`, `index.ts`, `handler.mjs`는 줄바꿈을 제외하면 당시 보고서에 기록된 SHA-256과 일치한다. `singleflight.mjs`는 바이트 단위로 동일하다. 비교는 파일을 읽어 메모리에서 해시를 계산한 것이며 코드 수정은 하지 않았다.

| 파일 | 현재 LF SHA-256 | 당시 기록과의 대조 |
|---|---|---|
| `supabase/functions/duel-search/document.mjs` | `b2a36faa026febae1cdca32bbe2844f0580d69dde61e8e74aedf1bfaba6a8ada` | CRLF 환산 시 당시 `7d98e93f7d5edea96c096c3f85dc7595d5d8265b67491edab16f09c4ff274edb`와 일치 |
| `supabase/functions/duel-search/index.ts` | `82bbcdc2200a4febb642bd4e3d5b0593efef6401f733d95d82284ee874c381dc` | CRLF 환산 시 당시 `ecbcaeeae3f15702124e80d24f446e01401e79da7ad806db5a32499a7f626989`와 일치 |
| `supabase/functions/duel-search/handler.mjs` | `3aa9ce957bcaee4658224877b3da4800ce3332828a5be42d0ecf4c76b2b69fcc` | CRLF 환산 시 당시 `70945311ae15f2b536fb6550f93c89bcb3000a5ba274d5ec243e84724bb50bd3`와 일치 |
| `supabase/functions/duel-search/singleflight.mjs` | `26748e23d1e3e432d6a48fc9a130b7d449108f7321145f8619e1dfc16ee630cc` | 당시 바이트와 동일 |

후속 `duel-search-v4/index.ts`도 같은 `buildSearchDocument`와 single-flight 함수를 import하고 사용한다.

- 11월 3일 후속 UI hotfix 보고서는 과거 CURRENT의 HOLD와 달리 실제 Production 기준이 `90b3fa49f4313d4ef973c5911824b9c50b041707`임을 기록한다.
- 11월 9일 운영 읽기 기록에 `entry_open=true`, `search_enabled=true`, `required_protocol=search-authority-v1`이 있다.
- 11월 26일 일반 공개 준비 기록은 운영 `duel-search-v4`가 ACTIVE임을 읽기 확인했다.
- 현재 운영 Edge 번들의 해시를 이번 포트폴리오 작업에서 조회한 것은 아니다. 숫자는 계속 11월 3일 격리 검증으로 표기한다.

### 고정 근거

- [변경 이유·조건·75회 및 추가 20회·UI 검증 — SEARCH-CPU-2026-11-03.md 3–75행](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/SEARCH-CPU-2026-11-03.md#L3-L75)
- [prewarm·문서 크기 제한 대안 — JUNGLE65-SEARCH-CUTOVER-2026-11-03.md 102–113행](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/JUNGLE65-SEARCH-CUTOVER-2026-11-03.md#L102-L113)
- [당시 소스 해시 — SEARCH-CPU-2026-11-03.json 2–16행](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/SEARCH-CPU-2026-11-03.json#L2-L16)
- [최종 후보 Edge 4개 파일 해시](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/JUNGLE65-FINAL-CANDIDATE-2026-11-03.json#L99-L115)
- [현재 정제기 코드](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/supabase/functions/duel-search/document.mjs#L12-L70)
- [후속 v4에서 정제기 재사용](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/supabase/functions/duel-search-v4/index.ts#L1-L61)
- [HOLD 이후 Production 기준 정정](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/JUNGLE65-UI-HOTFIX-2026-11-03.md#L79-L83)
- [11월 9일 운영 읽기 확인](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/RELEASE-2.0X-STABILIZATION-PREP-2026-11-09.md#L25-L29)
- [11월 26일 v4 Edge ACTIVE 기록](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/WIKI-RACE-PUBLIC-LAUNCH-2026-11-26.md#L19-L23)

## 2. 4인 그룹 — Wikipedia 요청 244건에서 31건으로

### 문제·판단·수정

2026-08-28 4인 그룹 검증에서 준비 버튼이 11회 연속 실패했다. 참가자마다 문서를 준비하며 상류 Wikipedia 요청이 누적됐다.

2026-08-29 분석에서 대기실과 게임 진입을 구분했다. 대기실에서는 모두 다른 문서를 제출하므로 기존 결과 재사용만으로 준비 오류를 해결할 수 없었다. 모든 최초 준비에 적용되는 불필요한 목적지 판본 조회 제거를 먼저 수행하고, 같은 시작 문서를 사용하는 게임 진입에는 스냅샷 재사용을 적용했다. 관전은 본문 HTML이 필요하므로 별도 요청 플래그를 사용했다.

### 숫자의 정확한 의미

- 계측 기준: before **`aa58bac`**, after **`0ad3cde`**, 2026-09-02.
- 측정 대상: **`wiki-snapshot` 함수가 보내는 Wikipedia 요청**. 브라우저 전체 API 요청, CPU 시간, 로딩 시간은 아니다.
- 방법: 실제 함수 소스를 그대로 불러와 fetch를 계측한다. 실제 문서 HTML 1건을 캐시하고 Wikipedia 응답과 Supabase를 스텁으로 구성한다.
- 아래 4인 합계는 최초 준비·재사용 시나리오에서 센 요청 수의 **환산**이다.

| 시나리오 | 수정 전 | 수정 후 |
|---|---:|---:|
| 문서 identity가 있는 최초 준비 | 61 | 31 |
| 같은 문서 재사용, 본문 불필요 | 61 | 0 |
| 같은 문서 재사용, 관전 본문 필요 | 61 | 1 |
| 제목만 있는 최초 준비 | 62 | 32 |
| 같은 시작 문서로 4인 게임 진입 | 61 + 3×61 = 244 | 31 + 3×0 = 31 |
| 서로 다른 문서를 제출한 4인 대기실 준비 | 4×61 = 244 | 4×31 = 124 |

### 실제 운영 재확인

2026-09-02 프론트 → `wiki-snapshot` Edge 순서로 배포한 후 사용자가 4인 그룹을 다시 진행했다. 준비 버튼의 502 오류 0건, 문서 이동 정상, 관전 본문 정상 렌더가 기록됐다. 수치의 계측 환산과 실제 운영 검증은 서로 다른 증거로 표시한다.

당시 4인 단발 검증에서 요청 감축만으로 통과하여 추가 429 백오프를 넣지 않았다. 여러 방이 동시에 사용하거나 rate limit 조건이 달라져도 통과한다는 뜻은 아니다. 기록에는 동시 그룹 증가 후 오류가 다시 보이면 재검토한다고 명시돼 있다.

운영 로그 최종 갱신 기준은 **`48e3f2d` / 2026-09-02**, 구현 기준은 **`0ad3cde`**다.

### 고정 근거

- [요청량·실패와 수정 우선순위 판단](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/CUTOVER-LOG-2026-08-27.md#L853-L870)
- [배포 순서와 관전 보존](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/CUTOVER-LOG-2026-08-27.md#L553-L572)
- [사용자가 진행한 4인 운영 재확인](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/CUTOVER-LOG-2026-08-27.md#L647-L669)
- [비교 커밋과 측정 출처](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/agent/CURRENT.md#L1846-L1848)
- [시나리오별 요청 수와 4인 환산](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/agent/CURRENT.md#L2964-L2988)
- [백오프 판단과 단발 검증의 한계](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/agent/CURRENT.md#L3017-L3036)
- [계측 스크립트의 실제 HTML·스텁 사용 설명](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/scripts/wikiSnapshotRequestCount.mjs#L1-L15)
- [4인 합계 계산 코드](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/scripts/wikiSnapshotRequestCount.mjs#L329-L343)

## 3. XP 요청 817개 재생 — 추가 지급 0건

### 기준과 의미

- 확인일: **2026-11-23 KST**.
- 기준: **`6b336c10abafc2fe4a1c25e74e2f5fadd97792a4` + 승인된 미적용 후보 5개 수정이 포함된 격리 작업 트리**.
- 환경: 운영 백업을 복원한 격리 DB. 이 보고서 자체는 운영 적용·배포 결과가 아니다.
- 기존 XP 요청 817개를 재생했을 때 추가 지급이 0건이었다. 보상 중복에 대한 회귀 검증이며 817건의 기존 중복 지급 버그를 고쳤다는 의미가 아니다.
- 기존 사용자·XP·업적·경기 행은 행 수뿐 아니라 정렬된 row JSON 해시와 같은 해시의 중복 개수까지 비교했다. 합성 테스트 데이터 추가가 원본 변경·삭제를 가리지 않도록 했다.
- 같은 검증은 DB 변경 중 이력 INSERT 실패, 파일 중간 실패, 재개와 완료 후 재실행을 포함한다. 5개 파일 전체가 하나의 트랜잭션인 것은 아니다.

권장 표현:

> 이미 처리된 XP 요청 817개를 다시 보내도 추가 지급 0건. 2026.11.23 운영 백업 복원본의 회귀 검증.

사용자에게 직접 귀속할 수 있는 결정은 미적용 후보 5개에만 수정 예외를 허용하고 이미 운영 적용된 59개 파일을 보존한 범위 결정이다. 자동화·SQL 작성·벤치마크 실행을 전부 사용자가 직접 수행했다고 해석하지 않는다.

### 고정 근거

- [기준·로컬 판정·보존·XP 검증](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/S5-PR63-CLI-MIGRATION-REHEARSAL-2026-11-23.md#L3-L35)
- [미적용 5개로 제한한 사용자 결정](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/S5-PR63-CLI-MIGRATION-REHEARSAL-2026-11-23.md#L72-L93)
- [원본 기록의 비교 방법](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/docs/ops/S5-PR63-CLI-MIGRATION-REHEARSAL-2026-11-23.md#L102-L120)
- [817개·추가 지급 0 수치의 JSON 요약](https://github.com/Yu-HsH/wiki/blob/e16028f4fdf6ab328bd10c7b0c5484f618330054/server-proposals/pr63-cli-path-20261123/verification-results.json#L474-L483)

## 4. 사용자 역할과 공개 원고의 표현

다음은 저장소에 명시적으로 사용자 결정·실행으로 기록돼 있다.

- 빠른 링크 기본 UI를 탐색 아이템으로 옮기고 검색과 구분한 결정: `wiki-race-2.0-handoff/01-CONFIRMED-SPEC.md:16`, 2026-09-30.
- 배지·칭호·아이콘의 중복 의미를 정리한 결정: 같은 파일 `:17`, 2026-10-03.
- 1:1 목표 결정 절차를 방장 공통 목표 선택으로 정리한 결정: 같은 파일 `:18`, 2026-10-01.
- 2026-09-02 운영 조작과 4인 재검증: `CUTOVER-LOG-2026-08-27.md:35,647–669`.
- 2026-11-23 미적용 DB 후보 5개로 수정 범위를 제한한 결정: 위 리허설 보고서 `:72–74`.

구현·검증에 AI를 주로 사용한 프로젝트 설명과 위 사용자 역할을 함께 제시하는 방식은 적절하다. 개인 프로젝트라는 표기가 모든 코드를 직접 작성했다는 의미로 읽히지 않도록 개발 방식 설명을 유지한다. 특히 파서 최적화 구현·자동 시험 전체를 사용자의 단독 작성·실행으로 바꾸지 않는다.

## 5. 초안 검토 당시 필요한 문장 조정

`source/index.html`을 2026-12-14에 읽어 대조했다. HTML 자체는 이 검토에서 수정하지 않았다.

- 검색 결과의 “최소 11.1초 사용 가능”은 **“문서 준비 응답 후 제한시간 최소 약 11.1초 남음”**으로 표현하면 직접 측정한 범위와 일치한다.
- “약 5.7MB 문서 추가 20회”는 **“약 5.7MB 문서 최초 준비 20회”**로 쓰면 캐시를 비운 시험임이 선명하다.
- 대안 설명의 “미리 준비하면 시작 대기·외부 요청 증가”는 측정 결과가 아닌 예상 단점이므로 **“시작 대기·외부 요청이 늘 수 있음”**이 더 정확하다.
- 244→31은 함수 계측 환산과 대기실 244→124, 사용자 운영 재검증을 분리한 현재 구성이 적절하다.
- 817→0은 복원본의 회귀 검증이라는 현재 표기가 적절하다.
- 룰렛 원자료·후속 조사 범위는 별도 `evidence-latest.md`를 기준으로 한다. 표에 반올림한 정수와 개선율에 사용한 원시 소수값이 다른 점을 보존한다.

