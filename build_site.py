from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'docs'
SITE = 'https://yu-hsh.github.io/Portfolio'
GH = 'https://github.com/Yu-HsH'
PDF = SITE + '/Hwang_Seonghyeon_Web_Portfolio.pdf'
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
    about_active = 'active' if active == 'about' else ''
    project_slug = filename.removesuffix('.html')
    body_class = f'project-page project-{project_slug}' if project_slug in {'tingle','wiki','getout','melly','campus'} else ''
    profile_style = ''
    profile_download = ''
    if filename in {'index.html', 'about.html', 'skills.html'}:
        body_class = 'profile-page'
        profile_style = '<link rel="stylesheet" href="profile.css">'
        profile_download = ext(SITE + ('/Skills.pdf' if filename == 'skills.html' else '/Introduction.pdf'), '스킬 PDF' if filename == 'skills.html' else '자기소개 PDF')
    html = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)} · 황성현</title><meta name="description" content="황성현의 게임·웹·IoT 프로젝트와 기술, 구현·운영·검증 경험을 소개합니다."><meta name="theme-color" content="#1c5a43"><link rel="canonical" href="{SITE}/{filename}"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="technologies.css"><link rel="stylesheet" href="project-backgrounds.css">{profile_style}<script src="site.js" defer></script></head>
<body class="{body_class}"><a class="skip" href="#main">본문으로 이동</a><header class="site-header"><div class="wrap header-inner"><a class="brand" href="index.html"><span class="brand-symbol" aria-hidden="true">HS</span>황성현</a><button type="button" class="nav-toggle" aria-expanded="false" aria-controls="main-nav">메뉴</button><nav class="nav" id="main-nav" aria-label="주요 메뉴"><a class="{about_active}" href="about.html">자기소개</a><a class="{skill_active}" href="skills.html">스킬</a><a class="{project_active}" href="index.html#projects">프로젝트</a><a class="github" href="{GH}" target="_blank" rel="noopener noreferrer">GitHub</a></nav></div></header>
<main id="main" class="wrap">{body}</main>
<footer class="footer"><div class="wrap footer-inner"><span>황성현 · 개발자 포트폴리오</span><div class="footer-links">{profile_download}{ext(GH,'GitHub')}{ext(PDF,'PDF 다운로드')}</div></div></footer>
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
overview = (ROOT / 'content/profile/overview.html').read_text(encoding='utf-8')
home = overview + f'''<section id="projects" class="section"><div class="section-head"><h2>대표 프로젝트</h2><p>구현한 서비스와 문제를 해결한 과정</p></div><div class="project-grid">{tiles}</div></section>
<section class="section"><div class="section-head"><h2>함께 만든 서비스</h2></div><div class="other-projects"><a class="other-row" href="melly.html"><div class="media"><img class="melly-thumb" src="assets/melly-landing.png" alt="Melly 랜딩페이지" width="1440" height="900" loading="lazy"></div><div><h3>Melly</h3><p>팬과 인플루언서를 순서대로 연결하는 1:1 영상 팬미팅</p><p class="role">팀장·PM · 통합 QA · Java 백엔드 수정</p></div><span class="open">프로젝트 보기</span></a><a class="other-row" href="campus.html"><div class="media"><img class="campus-thumb" src="assets/campus-map.jpg" alt="캠퍼스 위치 탐색 지도 화면" loading="lazy"></div><div><h3>캠퍼스 위치 탐색</h3><p>목표 장소를 방문하며 점수를 모으는 Android 게임</p><p class="role">졸업작품 · 앱 구현과 서버 API 연동</p></div><span class="open">프로젝트 보기</span></a></div></section>
'''
page('index.html','개발자 포트폴리오',home,'about')

page('about.html','자기소개',overview,'about')
skills = (ROOT / 'content/profile/skills.html').read_text(encoding='utf-8')
page('skills.html','기술과 사용 경험',skills,'skills')

# Keep the approved survey -> matching -> explanation sequence as canonical source.
(OUT / 'tingle.html').write_text(
    (ROOT / 'content/tingle/page.html').read_text(encoding='utf-8'),
    encoding='utf-8',
)

# Keep the approved Wiki page and three-page print source across rebuilds.
(OUT / 'wiki.html').write_text(
    (ROOT / 'content/wiki/page.html').read_text(encoding='utf-8'),
    encoding='utf-8',
)

# Keep the approved GetOut page as its own source so rebuilds preserve its layout.
(OUT / 'getout.html').write_text(
    (ROOT / 'content/getout/page.html').read_text(encoding='utf-8'),
    encoding='utf-8',
)

# Keep the reviewed Melly cases and dedicated print source across rebuilds.
(OUT / 'melly.html').write_text(
    (ROOT / 'content/melly/page.html').read_text(encoding='utf-8'),
    encoding='utf-8',
)

campus_media='<figure><div class="phone-pair">'+zoom('campus-map.jpg','캠퍼스 위치 탐색의 실제 지도 화면')+zoom('campus-room.jpg','캠퍼스 위치 탐색의 실제 방 화면')+'</div><figcaption class="chart-caption">실제 Android 앱의 지도와 방 화면</figcaption></figure>'
campus=project_hero('캠퍼스 위치 탐색','목표 장소를 방문하며 점수를 모으고,<br>5분 뒤 순위를 확인하는 Android 게임','2023.09–2024.06 · 2인 졸업작품','Android 앱 · 서버 API 연동','Java · Naver Map · Volley · HTTP · Socket.IO','AI 코드를 검증·수정하며 앱과 API 연동을 주도했습니다. 팀원은 장소 데이터 관리와 테스트를 맡았습니다.',campus_media)
campus+=case('이동과 득점을 지도 위에 연결', '''<div class="process"><div class="process-item"><h3>현재 위치 표시</h3><p>Naver Map API로 위치와 목표 장소를 표시</p></div><div class="process-item"><h3>목표 장소 방문</h3><p>목표 50m 이내에 도착하면 득점</p></div><div class="process-item"><h3>5분 경기 종료</h3><p>점수를 저장하고 순위를 조회</p></div></div><p class="scope">외부 포트포워딩을 통한 접속을 확인하고, 2인 시연에서 이동·득점을 확인했습니다.</p>''',('앱 코드',CAMPUS+'/blob/master/app/src/main/java/com/example/test1/InGameActivity.java'))
campus+=case('위치 갱신과 방 상태의 통신을 구분', '''<table class="data-table"><thead><tr><th>데이터</th><th>통신</th><th>앱의 동작</th></tr></thead><tbody><tr><td>내 위치</td><td>위치 변경 시 PHP POST</td><td>위도·경도 저장 요청</td></tr><tr><td>다른 참가자 위치</td><td>5초마다 HTTP GET</td><td>ID별 지도 표시 갱신</td></tr><tr><td>입퇴장·게임 시작</td><td>Socket.IO 이벤트</td><td>참가 상태·시작 반영</td></tr><tr><td>방 만들기</td><td>HTTP POST /api/rooms</td><td>응답을 방 화면에 연결</td></tr></tbody></table><div class="details-group"><details><summary>당시 확인한 범위와 남은 작업</summary><div class="detail-body"><p>2인 시연에서 이동·득점을 확인했습니다. 참가자 중복 표시 문제와 사진·힌트 기능은 남은 작업이었습니다.</p></div></details></div>''',('위치 코드',CAMPUS+'/blob/master/app/src/main/java/com/example/test1/InGameActivity.java'),('방 코드',CAMPUS+'/blob/master/app/src/main/java/com/example/test1/RoomActivity.java'))
campus+=next_project('tingle.html','Tingle')
page('campus.html','캠퍼스 위치 탐색',campus)

print('Built:', ', '.join(p.name for p in OUT.glob('*.html')))
