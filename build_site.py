from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'docs'
SITE = 'https://yu-hsh.github.io/Portfolio'
GH = 'https://github.com/Yu-HsH'
PDF = GH + '/Portfolio/blob/main/Hwang_Seonghyeon_Portfolio_v1.6.pdf'
JIRA = 'https://ssafy.atlassian.net/browse/'
WIKI = GH + '/wiki'
WIKI_LOG = WIKI + '/blob/main/docs/ops/CUTOVER-LOG-2026-08-27.md'
WIKI_DB = WIKI + '/blob/main/docs/ops/S5-PR63-CLI-MIGRATION-REHEARSAL-2026-11-23.md'
MELLY_COMMIT = 'https://lab.ssafy.com/s15-webmobile1-sub1/S15P11E106/-/commit/422d2a027e0b5bfc9e07851b8e7ea408afba9224'
CAMPUS = GH + '/Yu-exploring-Game'
DIMENSIONS = {
    'tingle-keyring.jpg': (1056,720), 'tingle-reason.jpg': (877,544),
    'tingle-question.jpg': (878,565), 'wiki-home.jpg': (2048,1049),
    'wiki-play.jpg': (1739,1209), 'getout-play.jpg': (2048,1170),
    'getout-scene.jpg': (2048,1175), 'getout-presentation-cover.png': (1672,941), 'melly-queue.jpg': (2048,1298),
    'melly-call.jpg': (2048,1156), 'melly-landing.png': (1440,900), 'campus-map.jpg': (1080,2400),
    'campus-room.jpg': (1080,2400)
}
TECH_ICONS = {
    'Python': 'python', 'FastAPI': 'fastapi', 'C#': 'csharp',
    'Unity': 'unity', 'Unity 6': 'unity', 'Java': 'java', 'Spring Boot': 'spring',
    'Android': 'android', 'JavaScript': 'javascript', 'React': 'react',
    'Vite': 'vitejs', 'Supabase': 'supabase', 'PostgreSQL': 'postgresql',
    'Git': 'git', 'Jira': 'jira', 'Socket.IO': 'socketio',
    'Photon Fusion': 'photonengine',
}
LEVEL_NAMES = {3: '구현·검증', 2: '수정·연동', 1: '활용·운영'}

def tech_list(technologies):
    prefix = ''
    if technologies.startswith('팀 기술: '):
        prefix = '<span class="tech-context">팀 기술</span>'
        technologies = technologies.removeprefix('팀 기술: ')
    labels = []
    for name in technologies.split(' · '):
        icon = TECH_ICONS.get(name)
        image = f'<img src="assets/icons/{icon}.svg" width="28" height="28" alt="" aria-hidden="true">' if icon else ''
        labels.append(f'<span class="tech-label">{image}<span>{escape(name)}</span></span>')
    return prefix + '<span class="tech-list">' + ' '.join(labels) + '</span>'

def skill_level(level):
    if level is None:
        return '<span class="skill-level collaboration">협업·검증</span>'
    bars = ''.join(f'<i class="{ "filled" if part <= level else "" }"></i>' for part in range(1, 4))
    return f'<span class="skill-level"><span class="level-bars" aria-hidden="true">{bars}</span><span><b>Lv.{level}</b> {LEVEL_NAMES[level]}</span></span>'

def ext(url, text):
    return f'<a href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{escape(text)}</a>'

def sources(*items):
    return '<div class="source-links">' + ''.join(ext(url, label) for label, url in items) + '</div>'

def zoom(file, alt, cls=''):
    w,h = DIMENSIONS[file]
    return f'<button class="zoom-media {cls}" type="button" data-zoom="assets/{file}" data-caption="{escape(alt, quote=True)}" aria-label="{escape(alt, quote=True)} 크게 보기"><img src="assets/{file}" alt="{escape(alt, quote=True)}" width="{w}" height="{h}" loading="lazy"></button>'

def figure(file, alt, caption=None, cls=''):
    return f'<figure class="{cls}">{zoom(file,alt)}<figcaption>{caption or escape(alt)}</figcaption></figure>'

def case(title, body, *links):
    return f'<section class="case"><div class="case-heading"><h2>{title}</h2>{sources(*links)}</div>{body}</section>'

def page(filename, title, body, active='projects'):
    project_active = 'active' if active == 'projects' else ''
    skill_active = 'active' if active == 'skills' else ''
    project_slug = filename.removesuffix('.html')
    body_class = f'project-page project-{project_slug}' if project_slug in {'tingle','wiki','getout','melly','campus'} else ''
    html = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)} · 황성현</title><meta name="description" content="황성현의 게임·웹·IoT 프로젝트와 기술, 구현·운영·검증 경험을 소개합니다."><meta name="theme-color" content="#1c5a43"><link rel="canonical" href="{SITE}/{filename}"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="technologies.css"><link rel="stylesheet" href="project-backgrounds.css"><script src="site.js" defer></script></head>
<body class="{body_class}"><a class="skip" href="#main">본문으로 이동</a><header class="site-header"><div class="wrap header-inner"><a class="brand" href="index.html"><span class="brand-symbol" aria-hidden="true">HS</span>황성현</a><button type="button" class="nav-toggle" aria-expanded="false" aria-controls="main-nav">메뉴</button><nav class="nav" id="main-nav" aria-label="주요 메뉴"><a class="{project_active}" href="index.html#projects">프로젝트</a><a class="{skill_active}" href="skills.html">기술스택</a><a href="index.html#about">소개</a><a class="github" href="{GH}" target="_blank" rel="noopener noreferrer">GitHub</a></nav></div></header>
<main id="main" class="wrap">{body}</main>
<footer class="footer"><div class="wrap footer-inner"><span>황성현 · 개발자 포트폴리오</span><div class="footer-links">{ext(GH,'GitHub')}{ext(PDF,'기존 PDF')}</div></div></footer>
<dialog id="lightbox" class="lightbox" aria-label="프로젝트 이미지 크게 보기"><button class="close" type="button" autofocus>닫기</button><img alt=""><p></p></dialog></body></html>'''
    (OUT/filename).write_text(html,encoding='utf-8')

def project_hero(name, service, period, role, tech, ownership, media, extra=''):
    return f'''<div class="breadcrumb"><a href="index.html#projects">프로젝트 목록</a></div><section class="project-hero"><div><h1>{name}</h1><p class="service">{service}</p><dl class="project-meta"><div class="meta-row"><dt>기간</dt><dd>{period}</dd></div><div class="meta-row"><dt>담당</dt><dd>{role}</dd></div><div class="meta-row"><dt>기술</dt><dd>{tech_list(tech)}</dd></div></dl><p class="ownership">{ownership}</p>{extra}</div>{media}</section>'''

def next_project(filename, name):
    return f'<nav class="project-next" aria-label="다른 프로젝트"><a href="index.html#projects"><span class="next-label">전체 작업</span><span class="next-name">프로젝트 목록</span></a><a href="{filename}"><span class="next-label">다음 프로젝트</span><span class="next-name">{name}</span></a></nav>'

projects = [
    ('tingle','Tingle','tingle-keyring.jpg','설문 응답으로 성향이 맞는 사람을 찾고, 첫 대화까지 돕는 IoT 키링','AI 서버 · 계산 규칙 · 생성 결과 검증','Python · FastAPI · GMS'),
    ('wiki','Wiki Race','wiki-home.jpg','위키백과의 링크를 따라 목표 문서에 도달하는 경쟁 웹게임','개인 프로젝트 · 규칙 기획 · 운영·검증','React · Vite · Supabase'),
    ('getout','GetOut','getout-presentation-cover.png','집주인 1명과 도둑 4명이 금고를 두고 대결하는 온라인 파티게임','Player · Sound · 실기 검증','C# · Unity · Photon Fusion'),
]
tiles=''.join(f'''<a class="project-tile" href="{slug}.html"><div class="project-media {slug}"><img src="assets/{img}" alt="{name} 대표 이미지" loading="lazy"></div><h3>{name}</h3><p>{desc}</p><span class="role">{role}</span><span class="tech">{tech_list(tech)}</span><span class="open">프로젝트 보기</span></a>''' for slug,name,img,desc,role,tech in projects)
home=f'''<section class="hero"><div class="hero-copy"><div class="hero-main"><h1>황성현</h1><p class="fields">게임 · 웹 · IoT</p></div><p class="intro">키링의 매칭 계산부터 온라인 게임의 상태 관리,<br>개인 웹서비스의 운영까지 경험했습니다.</p><div class="actions"><a class="button" href="#projects">프로젝트 보기</a><a class="text-link" href="skills.html">기술과 사용 경험</a></div></div><img class="portrait" src="assets/portrait.jpg" alt="황성현 프로필 사진" width="204" height="270"></section>
<section id="projects" class="section"><div class="section-head"><h2>대표 프로젝트</h2><p>구현한 서비스와 문제를 해결한 과정</p></div><div class="project-grid">{tiles}</div></section>
<section class="section"><div class="section-head"><h2>함께 만든 서비스</h2></div><div class="other-projects"><a class="other-row" href="melly.html"><div class="media"><img class="melly-thumb" src="assets/melly-landing.png" alt="Melly 랜딩페이지" width="1440" height="900" loading="lazy"></div><div><h3>Melly</h3><p>팬과 인플루언서를 순서대로 연결하는 1:1 영상 팬미팅</p><p class="role">팀장·PM · 통합 QA · Java 백엔드 수정</p></div><span class="open">프로젝트 보기</span></a><a class="other-row" href="campus.html"><div class="media"><img class="campus-thumb" src="assets/campus-map.jpg" alt="캠퍼스 위치 탐색 지도 화면" loading="lazy"></div><div><h3>캠퍼스 위치 탐색</h3><p>목표 장소를 방문하며 점수를 모으는 Android 게임</p><p class="role">졸업작품 · 앱 구현과 서버 API 연동</p></div><span class="open">프로젝트 보기</span></a></div></section>
<section id="about" class="section"><div class="skill-invite"><p>사용한 기술과 프로젝트에서 맡은 일을 함께 정리했습니다.</p><a class="text-link" href="skills.html">기술스택 살펴보기</a></div><div class="section-head"><h2>소개</h2></div><div class="about-grid"><div><p>프로젝트에서 기능을 구현하고 연결한 뒤, 로그와 실제 사용 흐름을 보며 동작을 확인해 왔습니다.</p><p>AI 도구와 함께 개발하고 있습니다. 각 프로젝트에는 직접 맡은 작업과 협업 범위를 함께 적었습니다.</p></div><dl class="history"><div><dt>영남대학교</dt><dd>정보통신공학과 · Android 위치 게임 졸업작품</dd></div><div><dt>삼성 청년 SW·AI 아카데미 15기</dt><dd>Java·AI 과정 · 팀 프로젝트</dd></div><div><dt>정보처리기사</dt><dd>2024년 취득</dd></div></dl></div></section>'''
page('index.html','개발자 포트폴리오',home)

skill_rows=[
 ('Python · FastAPI',3,'성향 계산 API와 GMS 연동, 설명·질문 생성과 대체 처리를 구성했습니다. 계산 결과를 수치 비교와 테스트로 확인했습니다.','Tingle','tingle.html'),
 ('C# · Unity · Photon Fusion',3,'플레이어 계산과 네트워크 상태를 나누고, 이동 초기화와 씬별 사운드 연결 문제를 수정·검증했습니다.','GetOut','getout.html'),
 ('Java · Android',3,'위치 표시·득점·타이머·순위 조회를 앱에 구현·연결하고, 2인 시연으로 이동과 득점을 확인했습니다.','캠퍼스 위치 탐색','campus.html'),
 ('Spring Boot · Mockito',2,'자막 요청의 예외 처리 코드와 호출 상태를 검사하는 Mockito 기대값을 수정했습니다.','Melly','melly.html'),
 ('Naver Map · Volley · Socket.IO',2,'지도 SDK, 위치·점수·방의 HTTP API, 입퇴장 이벤트를 Android 앱에 연결했습니다.','캠퍼스 위치 탐색','campus.html'),
 ('JavaScript · React · Vite',1,'AI가 주로 구현한 경기 화면과 플레이 흐름을 배포하고, 장애를 재현하며 브라우저에서 동작을 검증했습니다.','Wiki Race','wiki.html'),
 ('Supabase · PostgreSQL',1,'인증·실시간 상태·서버 판정의 변경 범위를 정리하고, 운영 적용과 기록 보존 결과를 확인했습니다.','Wiki Race','wiki.html'),
 ('Git · Jira',None,'변경 내용과 MR을 검토하고, 재현 로그와 이슈를 바탕으로 통합 동작을 확인했습니다.','GetOut · Melly','getout.html'),
]
skills='''<header class="skills-head"><h1>기술과 사용 경험</h1><p>프로젝트에서 직접 맡은 작업 범위를 기준으로<br>기술별 경험 수준을 정리했습니다.</p></header><div class="skill-legend" aria-label="경험 수준 기준"><div><strong>Lv.3 구현·검증</strong><span>담당 기능을 만들고 동작 확인</span></div><div><strong>Lv.2 수정·연동</strong><span>기존 코드 수정 또는 외부 기능 연결</span></div><div><strong>Lv.1 활용·운영</strong><span>서비스에 활용하고 운영 결과 확인</span></div></div><div class="skill-table-head" aria-hidden="true"><span>기술 · 경험 수준</span><span>실제로 한 일</span><span>프로젝트</span></div><div class="skill-rows">'''
for tech,level,work,proj,url in skill_rows:
    link=(f'<span><a href="getout.html">GetOut</a><br><a href="melly.html">Melly</a></span>' if proj=='GetOut · Melly' else f'<a href="{url}">{proj}</a>')
    skills+=f'<section class="skill-row"><div class="skill-tech"><h2>{tech_list(tech)}</h2>{skill_level(level)}</div><p>{work}</p>{link}</section>'
skills+='''</div><p class="skills-note">AI 도구와 협업하며 개발했습니다. 레벨은 각 프로젝트에서 맡은 구현·수정·운영 범위를 기준으로 표시했습니다. Git·Jira는 협업과 검증에 사용한 도구로 따로 표시했습니다.</p><div class="skill-cross"><h2>실제 작업으로 이어서 보기</h2><a class="button" href="index.html#projects">프로젝트 목록</a></div>'''
page('skills.html','기술스택',skills,'skills')

tingle_media=figure('tingle-keyring.jpg','실제 Tingle 키링 시제품','팀에서 제작한 키링 시제품','hero-figure')
tingle=project_hero('Tingle','성향이 맞는 사람을 찾고,<br>첫 대화까지 돕는 IoT 키링','2026.10–11 · 6인 팀','AI 서버 · 계산 규칙 검증 · IoT 연동','Python · FastAPI · SSAFY GMS','AI 도구와 함께 계산/API와 GMS 연동을 개발했습니다. IoT 파트와 바이너리 구성과 설문 버전, 매칭 기대값을 맞췄으며, 키링 제작과 펌웨어는 IoT 파트가 맡았습니다.',tingle_media)
tingle+=case('키링의 매칭과 서버의 설명을 연결', '''<div class="system-map"><div class="system-part"><span class="actor">키링 · IoT 파트</span><h3>설문 교환과 매칭 계산</h3><p>BLE로 서로의 설문 응답을 교환합니다. 양방향 점수의 기하평균이 기준을 넘으면 매칭합니다.</p></div><div class="system-part owned"><span class="actor">AI 서버 · 담당 영역</span><h3>계산 API와 설명·질문</h3><p>Python·FastAPI 서버에서 계산 API와 GMS를 연결합니다. 매칭 근거를 설명하고 첫 대화를 위한 질문을 만듭니다.</p></div></div><div class="integration-line"><strong>함께 맞춘 연동 기준</strong><span>바이너리 구성</span><span>설문 버전</span><span>입력과 기대값</span></div>''',('연동 기록',JIRA+'S15P31E106-148'))
tingle+=case('같은 입력에 같은 계산 결과', '''<div class="two-col"><div><p class="number-label">JS·Python 계산 비교값</p><div class="proof-number">367,518</div><p class="proof-secondary">최대 절대오차 0.0</p></div><div><p>JavaScript에서 Python으로 옮긴 개인 성향 계산을 수치로 대조했습니다. 별도로 매칭·점수 부족·버전 불일치의 입력과 기대값을 고정해 확인했습니다.</p><dl class="result-list" style="margin-top:24px"><div><dt>Python 분석 코어</dt><dd>pytest 115개 통과</dd></div><div><dt>매칭 규칙</dt><dd>PC 고정 사례 37개 비교</dd></div></dl><p class="scope">367,518은 비교한 수치의 개수입니다. 37개는 PC 검증 사례이며 키링 실기 검증 수와 구분했습니다.</p></div></div>''',('계산 검증',JIRA+'S15P31E106-142'),('매칭 검증',JIRA+'S15P31E106-147'))
tingle+=case('매칭 근거 안에서 설명과 질문 생성', '''<div class="case-copy"><p>성향·매칭 점수는 알고리즘으로 계산합니다. 기본 설명을 만든 뒤 LLM으로 표현을 다듬고, 매칭 근거에 맞는 대화 시작 질문 3개를 생성합니다.</p></div><div class="flow-strip"><div class="flow-item"><h3>알고리즘</h3><p>매칭 점수와 근거로 기본 설명을 구성</p></div><div class="flow-item"><h3>GMS · LLM</h3><p>설명의 표현과 시작 질문을 생성</p></div><div class="flow-item"><h3>생성 결과 검사</h3><p>매칭 근거에 없는 내용이 포함됐는지 확인</p></div></div><div class="branch"><div><h3>검증 통과</h3><p>생성한 설명과 질문 사용</p></div><div><h3>생성·검증 실패</h3><p>기본 설명과 준비된 질문 사용</p></div></div><div class="screen-pair">'''+figure('tingle-reason.jpg','Tingle 실제 매칭 설명 화면','매칭 이유를 설명하는 실제 앱 화면')+figure('tingle-question.jpg','Tingle 실제 대화 시작 질문 화면','첫 대화를 위한 질문 3개')+'''</div>''',('설명 기록',JIRA+'S15P31E106-144'),('질문 기록',JIRA+'S15P31E106-47'))
video_path=OUT/'assets/tingle-demo-web.mp4'
if video_path.exists():
    tingle+=case('실물 키링 시연', '''<div class="two-col"><figure class="hero-figure video"><video controls playsinline preload="metadata" poster="assets/tingle-keyring.jpg" aria-label="실제 키링 시연 영상"><source src="assets/tingle-demo-web.mp4" type="video/mp4">브라우저에서 동영상을 재생할 수 없습니다. <a href="assets/tingle-demo-web.mp4">영상 파일 열기</a></video><figcaption>실제 키링 시연 · 약 29초</figcaption></figure><div><p>두 키링의 실제 동작을 담은 시연입니다. 영상 후반에는 매칭 알림의 녹색 LED 점등이 보입니다.</p><p>키링 제작·펌웨어는 IoT 파트의 작업이며, 이 프로젝트에서는 AI 서버와 계산·연동 규칙을 맡았습니다.</p></div></div>''')
tingle+=next_project('wiki.html','Wiki Race')
page('tingle.html','Tingle',tingle)

wiki=project_hero('Wiki Race','위키백과의 링크를 따라<br>목표 문서에 도달하는 경쟁 웹게임','2026.04–운영 중 · 개인 프로젝트','규칙 기획 · 운영 배포 · 장애 재현·검증','React · Vite · Supabase · PostgreSQL','코드 구현에는 AI를 주로 활용했습니다. 게임 규칙과 변경 범위를 정하고, 운영 배포와 장애 재현·검증을 맡았습니다.',figure('wiki-home.jpg','Wiki Race 실제 홈 화면','싱글 · 1:1 · 그룹 경기를 제공하는 서비스','hero-figure contain'),'<div class="actions">'+ext('https://wiki-dusky-one.vercel.app/','서비스 열기')+ext(WIKI,'코드 보기')+'</div>')
wiki+=case('4인 경기에서 반복되던 진입 문제', '''<div class="two-col"><figure><p class="number-label">게임 진입 요청 수</p><div class="bar-chart" role="img" aria-label="수정 전 244건, 수정 후 31건"><div class="bar-row"><span>수정 전</span><div class="bar-track"><div class="bar-fill" style="width:100%"></div></div><span class="bar-value">244</span></div><div class="bar-row"><span>수정 후</span><div class="bar-track"><div class="bar-fill after" style="width:12.7049%"></div></div><span class="bar-value">31</span></div></div><figcaption class="chart-caption">2026.09.02 · 동일한 4인 재현 조건의 요청 수 비교</figcaption></figure><div><p>문서 이동이 7~20초 지연되고 대기실 준비가 실패하는 흐름을 재현해 로그를 수집했습니다.</p><p>AI가 불필요한 조회를 줄이고 저장된 문서 스냅샷을 재사용하도록 수정했습니다.</p><p>4개 브라우저로 같은 경기 흐름을 다시 확인했으며, 해당 검증에서는 502 오류가 관측되지 않았습니다.</p></div></div>''',('장애·재검증 기록',WIKI_LOG))
wiki+=case('이동 요청과 확정된 경기 결과를 구분', '''<div class="process"><div class="process-item"><h3>플레이어의 요청</h3><p>React 화면에서 문서 이동을 요청합니다.</p></div><div class="process-item"><h3>서버의 판정</h3><p>PostgreSQL RPC에서 요청 ID·상태 버전과 조건을 확인하고 기록합니다.</p></div><div class="process-item"><h3>화면에 반영</h3><p>상태 조회와 Realtime으로 서버가 확정한 결과를 표시합니다.</p></div></div><p class="scope">RLS·권한으로 점수 직접 쓰기를 제한했습니다. AI와 변경·검증 범위를 정리하고, 운영 적용 뒤 로그인 상태의 플레이를 확인했습니다.</p>''',('판정 코드',WIKI+'/blob/main/supabase/migrations/20260814091000_server_authority_rpc_v2.sql'),('권한 설정',WIKI+'/blob/main/supabase/migrations/20260814093000_server_authority_cutover_v2.sql'))
wiki+=case('사용자가 플레이하는 흐름까지 확인', '''<div class="two-col wide-left">'''+figure('wiki-play.jpg','Wiki Race 기존 문서 탐색 플레이 화면','문서의 링크를 따라 이동하는 기존 플레이 화면','full-shot')+'''<div><p>문서를 탐색하고 목표까지 이동하는 실제 경기 흐름을 기준으로 화면과 규칙을 확인했습니다.</p><p>경쟁이 단조롭다는 의견은 아이템의 사용 시점과 대응 규칙을 정하는 데 반영했습니다.</p><p class="scope">당시 확인한 아이템 규칙과 검증 결과를 아래에 정리했습니다.</p></div></div><div class="details-group"><details><summary>아이템 규칙과 검증 범위</summary><div class="detail-body"><p>랜덤 지급과 경기 중 보급, 최대 2개 보유, 패링·보호의 상호작용을 정했습니다. AI와 구현한 뒤 2026.11.23 격리 검증 보고로 서버 판정을 확인했습니다.</p><p>기능 동작을 확인한 범위이며, 재미의 개선 효과는 측정하지 않았습니다.</p>'''+sources(('기능 검증 기록',WIKI_DB))+'''</div></details><details><summary>DB 변경 전, 기존 경기 기록 보존 확인</summary><div class="detail-body"><p>2026.11.23 운영 백업 복원본의 격리 환경에서 Codex가 적용·실패·재시도를 검증했습니다. 저는 보존 결과와 반복 요청 처리 결과, 남은 운영 적용 조건을 확인했습니다.</p><dl class="result-list" style="margin-top:24px"><div><dt>기존 사용자·경기 기록</dt><dd>원본 기록 보존</dd></div><div><dt>경험치 요청 817개 재처리</dt><dd>추가 지급 0건</dd></div></dl>'''+sources(('격리 검증 기록',WIKI_DB))+'''</div></details></div>''')
wiki+=next_project('getout.html','GetOut')
page('wiki.html','Wiki Race',wiki)

getout=project_hero('GetOut','집주인 1명과 도둑 4명이<br>금고를 두고 대결하는 온라인 파티게임','2026.08–09 · 5인 팀','Player · Sound · Unity 연결·실기 검증','C# · Unity 6 · Photon Fusion','AI 보조로 이동·상태·사운드를 구현했습니다. 후반에는 코드를 검토하고 Unity에 연결해 실제 플레이로 확인했습니다.',figure('getout-presentation-cover.png','GetOut 최종 발표 자료의 첫 대표 이미지','최종 발표 자료의 대표 이미지','hero-figure cover-art'))
getout+=case('첫 이동에서 시작된 낙하 오류', '''<div class="two-col"><div><p>생성 직후에는 정상 위치에 있던 캐릭터가 첫 이동에서 떨어졌습니다. AI 보조 계측 코드로 이동 전후의 좌표를 비교했습니다.</p><p>상태 권한이 없는 클라이언트의 <span class="code-name">CharacterController</span>를 재활성화해 현재 위치로 초기화하도록 조건을 좁혔습니다.</p></div><div><table class="data-table"><caption>당시 계측 로그 · 위치 (x, y, z)</caption><thead><tr><th>확인 시점</th><th>좌표</th></tr></thead><tbody><tr><td>생성 직후</td><td>(3.00, 1.04, 0.00)</td></tr><tr><td>첫 이동 직전</td><td>(3.00, 1.04, 0.00)</td></tr><tr class="changed"><td>첫 이동 직후</td><td>(-2.42, 0.00, -10.00)</td></tr></tbody></table><p class="scope">제 2인 실기에서는 낙하가 재현되지 않았습니다. 동료는 실제 2·5인 로비와 이탈·재입장을 추가 확인했습니다.</p></div></div>''',('오류 추적 기록',JIRA+'S15P21E101-295'))
getout+=case('계산과 네트워크 상태의 책임 분리', '''<div class="system-map"><div class="system-part"><h3 class="code-name">HealthCalculator</h3><p>피해·회복·상태·남은 시간을 계산합니다.</p></div><div class="system-part owned"><h3 class="code-name">PlayerHealthController</h3><p>네트워크 상태·권한·변경 이벤트를 관리합니다.</p></div></div><div class="two-col" style="margin-top:30px"><p>행동 불능·둔화 타이머를 나누고, 담당자와 피해 요청과 상태 조회 방식을 맞췄습니다.</p><div><p class="proof-secondary">순수 계산 EditMode 테스트 16종 통과</p><p class="scope">조건·타이머·부활 분기를 확인한 결과입니다. 실제 네트워크 플레이는 별도로 확인했습니다.</p></div></div>''',('계산 계층 검증',JIRA+'S15P21E101-92'))
getout+=case('씬이 바뀌어도 이어지는 사운드', '''<div class="two-col"><div><p>Fusion이 사운드 객체를 다른 씬으로 옮긴 뒤에도 볼륨 API가 이전 씬의 식별자로 대상을 찾는 문제가 있었습니다.</p><p>씬 이동 시 이전 등록을 정리하고 새 씬에 등록하도록 수정했습니다. 객체가 사라질 때는 실제 등록에 사용한 식별자로 정리했습니다.</p></div><dl class="result-list"><div><dt>씬 이동</dt><dd>이전 등록 정리 · 새 씬에 등록</dd></div><div><dt>객체 제거</dt><dd>실제 등록 키로 정리</dd></div><div><dt>확인한 결과</dt><dd>볼륨 0.1 적용·재조회 값 일치, 실제 소리 감소</dd></div></dl></div>''',('사운드 이슈',JIRA+'S15P21E101-390'))
getout+=case('실제 플레이 화면','<div class="screen-pair">'+figure('getout-play.jpg','GetOut 실제 온라인 플레이 화면','팀의 실제 온라인 플레이 화면')+figure('getout-scene.jpg','GetOut 집주인 시점의 실제 플레이 화면','집주인 시점의 실제 플레이 화면')+'</div>')
getout+=next_project('melly.html','Melly')
page('getout.html','GetOut',getout)

melly=project_hero('Melly','팬과 인플루언서를 순서대로 연결하는<br>1:1 영상 팬미팅 서비스','2026.07–08 · 6인 팀','팀장·PM · 통합 QA · Java 백엔드 수정','팀 기술: React · Spring Boot · Redis · LiveKit','화면·대기열·호출 전환·영상 통화가 이어지는 흐름을 확인했습니다. 자막 AI 요청의 Java 예외 처리와 Mockito 검사 항목을 직접 수정했습니다.',figure('melly-landing.png','Melly 랜딩페이지','Melly 랜딩페이지','hero-figure cover-art'))
melly+=case('자막 오류가 통화 호출을 깨뜨리지 않도록', '''<div class="two-col"><div><p>자막 요청에서 발생하는 <span class="code-name">RuntimeException</span>은 경고 로그로 남기고, 통화 호출 상태는 유지하도록 수정했습니다.</p><p>호출 응답·통화 세션 ID, CALLED 상태·호출 횟수, Redis 호출 선점에 대한 Mockito 기대값을 함께 변경했습니다.</p></div><dl class="result-list"><div><dt>자막 요청 예외</dt><dd>경고 로그</dd></div><div><dt>호출 응답·세션 ID</dt><dd>유지</dd></div><div><dt>호출 상태·횟수</dt><dd>유지</dd></div><div><dt>Redis 호출 선점</dt><dd>releaseClaim 호출하지 않음</dd></div></dl></div><p class="scope">이 사례는 예외 처리 코드와 Mockito 검사 항목의 변경까지 확인했습니다.</p>''',('수정 커밋',MELLY_COMMIT))
melly+=case('통화 종료부터 다음 호출까지 추적', '''<div class="process"><div class="process-item"><h3>통화 종료</h3><p>종료 후 인플루언서가 마이페이지로 이동</p></div><div class="process-item"><h3>연결 해제 알림</h3><p>종료 처리와 webhook의 흐름을 대조</p></div><div class="process-item"><h3>다음 팬 연결 실패</h3><p>다음 팬이 NO_SHOW로 처리되는 이슈 확인</p></div></div><p class="scope">종료 처리·연결 해제부터 다음 팬의 연결 실패까지 재현·조사했습니다. 동료가 종료 분기와 이동 경로를 수정했고, 저는 수정 코드를 기존 이슈와 대조했습니다.</p>''',('통화 종료 이슈',JIRA+'S15P11E106-363'))
melly+=case('영상 통화 시연 화면',figure('melly-call.jpg','Melly 팀 영상 통화 시연 화면','팀의 실제 영상 통화 시연 화면','full-shot'))
melly+=next_project('campus.html','캠퍼스 위치 탐색')
page('melly.html','Melly',melly)

campus_media='<figure><div class="phone-pair">'+zoom('campus-map.jpg','캠퍼스 위치 탐색의 실제 지도 화면')+zoom('campus-room.jpg','캠퍼스 위치 탐색의 실제 방 화면')+'</div><figcaption class="chart-caption">실제 Android 앱의 지도와 방 화면</figcaption></figure>'
campus=project_hero('캠퍼스 위치 탐색','목표 장소를 방문하며 점수를 모으고,<br>5분 뒤 순위를 확인하는 Android 게임','2023.09–2024.06 · 2인 졸업작품','Android 앱 · 서버 API 연동','Java · Naver Map · Volley · HTTP · Socket.IO','AI 코드를 검증·수정하며 앱과 API 연동을 주도했습니다. 팀원은 장소 데이터 관리와 테스트를 맡았습니다.',campus_media)
campus+=case('이동과 득점을 지도 위에 연결', '''<div class="process"><div class="process-item"><h3>현재 위치 표시</h3><p>Naver Map API로 위치와 목표 장소를 표시</p></div><div class="process-item"><h3>목표 장소 방문</h3><p>목표 50m 이내에 도착하면 득점</p></div><div class="process-item"><h3>5분 경기 종료</h3><p>점수를 저장하고 순위를 조회</p></div></div><p class="scope">외부 포트포워딩을 통한 접속을 확인하고, 2인 시연에서 이동·득점을 확인했습니다.</p>''',('앱 코드',CAMPUS+'/blob/master/app/src/main/java/com/example/test1/InGameActivity.java'))
campus+=case('위치 갱신과 방 상태의 통신을 구분', '''<table class="data-table"><thead><tr><th>데이터</th><th>통신</th><th>앱의 동작</th></tr></thead><tbody><tr><td>내 위치</td><td>위치 변경 시 PHP POST</td><td>위도·경도 저장 요청</td></tr><tr><td>다른 참가자 위치</td><td>5초마다 HTTP GET</td><td>ID별 지도 표시 갱신</td></tr><tr><td>입퇴장·게임 시작</td><td>Socket.IO 이벤트</td><td>참가 상태·시작 반영</td></tr><tr><td>방 만들기</td><td>HTTP POST /api/rooms</td><td>응답을 방 화면에 연결</td></tr></tbody></table><div class="details-group"><details><summary>당시 확인한 범위와 남은 작업</summary><div class="detail-body"><p>2인 시연에서 이동·득점을 확인했습니다. 참가자 중복 표시 문제와 사진·힌트 기능은 남은 작업이었습니다.</p></div></details></div>''',('위치 코드',CAMPUS+'/blob/master/app/src/main/java/com/example/test1/InGameActivity.java'),('방 코드',CAMPUS+'/blob/master/app/src/main/java/com/example/test1/RoomActivity.java'))
campus+=next_project('tingle.html','Tingle')
page('campus.html','캠퍼스 위치 탐색',campus)

print('Built:', ', '.join(p.name for p in OUT.glob('*.html')))
