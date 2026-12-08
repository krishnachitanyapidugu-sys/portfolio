# Rebuild the pages after editing: python build.py
EMAIL="v.krishna.chaitanya.pidugu@gmail.com"
LINKEDIN="https://www.linkedin.com/in/pidugu-venkata-krishna-chaitanya-b55690319/"
GITHUB="https://github.com/krishnachitanyapidugu-sys"
DSA="https://takeuforward.org/profile/chaitanya2001pidugu"
NAME="Krishna Chaitanya"

def page(file,title,body):
    cur=lambda f:' aria-current="page"' if (file==f or (f=="blog.html" and file.startswith("blog-"))) else ''
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>
<nav><a href="index.html"{cur("index.html")}>Portfolio</a><a href="things.html"{cur("things.html")}>Things I build</a><a href="case-studies.html"{cur("case-studies.html")}>Case studies</a><a href="blog.html"{cur("blog.html")}>Blog</a><a href="research.html"{cur("research.html")}>Research</a><a href="experiments.html"{cur("experiments.html")}>Experiments</a></nav>
<main>
{body}
</main>
<footer><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{LINKEDIN}">LinkedIn</a> · <a href="{GITHUB}">GitHub</a> · <a href="{DSA}">DSA profile</a></footer>
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};</script>
<script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
'''
    open(file,"w",encoding="utf-8").write(html)

def items(rows):
    return "<ul>"+"".join(f"<li><strong>{a}:</strong> {b}</li>" for a,b in rows)+"</ul>"

page("index.html",f"{NAME} · AI Software Engineer",f'''
<div class="hero"><div>
<h1>{NAME}</h1>
<p class="lead">I’m a full-stack AI engineer. I build <strong>LLM agents</strong>, <strong>RAG applications</strong> and the web platforms around them. If you’re hiring:</p>
<a class="button" href="mailto:{EMAIL}">Let’s talk</a>
</div><img src="character.png" alt="Pixel art portrait of Krishna" width="145" height="368"></div>

<h2 id="work">Work</h2>
<p class="note">Built at SpurTree Technologies, 2024 to present.</p>
'''+items([
("Traccer","A multi-agent QA platform used by 25+ enterprises. LLM agents plan test scenarios and drive a real browser with Playwright, automating up to 90% of manual QA."),
("ADIS","An agentic site reliability system that monitors AI infrastructure, investigates issues and runs automated fixes. It reduced downtime by 15–18%."),
("Legal Document RAG","An assistant that lets law firms search and question their documents, with answers grounded in retrieved passages."),
("JRNL.com","End-to-end features for a web application with 100,000+ users: APIs, React UI, query tuning and caching."),
("Ankohia","Investment analytics for mutual fund managers, with real-time and batch market data pipelines."),
("CTHZ View","Secure APIs and live monitoring for a security camera admin panel."),
])+'''
<h2>Open source</h2>
'''+items([
('<a href="https://github.com/remotion-dev/remotion/pull/10474">Remotion: OpenTimelineIO export</a>',"A merged pull request that exports Remotion compositions to editors such as DaVinci Resolve and Premiere."),
])+'''
<h2>Toolkit</h2>
'''+items([
("AI","Azure OpenAI, OpenAI, LangChain, LangGraph, MCP, pgvector, LangSmith, Langfuse"),
("Backend","Python, FastAPI, Django, Celery, PostgreSQL, Redis"),
("Frontend","React, TypeScript, JavaScript"),
("Data and cloud","Kafka, PySpark, AWS, Azure, Docker, Kubernetes"),
])+'''
<h2>Problem solving</h2>
<p>I practise data structures and algorithms regularly, with 390+ problems solved. You can see my progress and consistency on <a href="https://takeuforward.org/profile/chaitanya2001pidugu">takeUforward</a>.</p>
<h2>About me</h2>
<p>Hey, I’m Krishna, an engineer based in Hyderabad. I like taking a product from requirements and system design through to deployment and support.</p>
<p>I hold an M.Tech in AI and Machine Learning from VIT Vellore and a B.Tech in Computer Science from JNTUH. I’m also a Microsoft Certified Azure AI Fundamentals (AI-900).</p>
''')

# (file, title, summary, paragraphs)
POSTS=[
("blog-qa-agents.html","Building agents that test software","How a multi-agent QA system is put together.",[
"Traccer is a QA platform where LLM agents plan test scenarios and edge cases, then use tool calling to drive Playwright through real user workflows.",
"The model is only one part. Multi-step workflows built with LangGraph keep state between steps. Output is validated against Pydantic schemas, and retries and fallbacks handle an agent that fails.",
"Every run is traced, with screenshots and failure artifacts, so a problem can be debugged from evidence. Celery and Redis run jobs in parallel inside isolated Docker containers."]),
("blog-legal-rag.html","Grounding answers in legal documents","The parts of a RAG pipeline for law firms.",[
"A law firm needs answers it can trace back to its own documents. Retrieval-augmented generation fits that need.",
"The pipeline splits documents into chunks, creates embeddings, searches them with pgvector in PostgreSQL, and manages what goes into the model’s context.",
"Answers are grounded in the retrieved passages instead of relying on what the model remembers."]),
("blog-remotion.html","My merged pull request to Remotion","Exporting code-made video to editing software.",[
"Remotion lets you make videos with React. I added export of its compositions to OpenTimelineIO, a format used to move timelines into editors such as DaVinci Resolve and Premiere.",
"The work maps media clips onto the timeline and handles unsupported elements explicitly.",
"The core maintainers reviewed and merged it, and I packaged it as a reusable skill."]),
]
for f,t,s,ps in POSTS:
    page(f,f"{t} · {NAME}",f'<p><a href="blog.html">← All posts</a></p><h1>{t}</h1>'+"".join(f"<p>{p}</p>" for p in ps))
page("blog.html",f"Blog · {NAME}",'<h1>Blog</h1><p class="lead">Notes on things I’ve built.</p>'+"".join(f'<article><h3><a href="{f}">{t}</a></h3><p>{s}</p></article>' for f,t,s,_ in POSTS))

# (name, play id, icon, one line, details)
APPS=[
("Nemu: Reels & Shorts Limiter","io.github.krishnachitanyapidugusys.reelsblocker",
"https://play-lh.googleusercontent.com/_FuR3kqAYUejLDUV3M05v-FVFrFMPG2jamc0Tt-NVfpdxb5HB61VgYmLAN_fjTOkE-nDL1MKYQ-aTo5oYlBC=s160",
"An Android app that helps you stop doomscrolling Instagram Reels and YouTube Shorts.",
["Live counter over the feed, with daily and weekly stats","Friends leaderboard","Premium: Reel limits, break screen and app timers"]),
("PikaDecks","com.nameisrk.pikadecks",
"https://play-lh.googleusercontent.com/IILx4xKi6KjhhJZ7OQ6XTC84EHgjYMe9uZ-lILKs3SNnWIty-Xec8L2z_V-C2gjOYo5Grf3K7brnsahjzYEX7g=s160",
"AI-powered flashcards that turn your notes into study decks.",
["Generates cards from notes and learning material","Spaced repetition to help you remember longer","Study streaks and progress tracking"]),
]
page("things.html",f"Things I build · {NAME}",'<h1>Things I build</h1><p class="lead">Apps and games I’ve made.</p>'
'<article class="app"><img src="geomind.png" alt="" width="72" height="72"><div><h3>GeoMind</h3>'
'<p>A daily geography game inside a Reddit post: read a clue, drop a pin on the map and compare scores. Built for Reddit’s Game of the Day Hackathon.</p>'
'<ul><li>Five new places every day, with streaks and leaderboards</li><li>150+ endless levels and community-made quizzes</li><li>Built with TypeScript, React, d3-geo and Devvit</li></ul>'
'<a class="button" href="https://www.reddit.com/r/geomindgame_dev/">Play on Reddit</a></div></article>'
'<article class="app"><img src="daily-depot.png" alt="" width="72" height="72"><div><h3>Daily Depot</h3>'
'<p>A 3D parking puzzle inside a Reddit post, with a new lot every day. Submitted to Reddit’s Game of the Day Hackathon, December 2026.</p>'
'<ul><li>The same daily puzzle for everyone, always solvable</li><li>Daily leaderboard and streaks</li><li>Built with TypeScript, Three.js, React and Devvit</li></ul>'
'<a class="button" href="https://www.reddit.com/r/bus_parking_schoo_dev/s/EmaJpCCdNo">Play on Reddit</a> '
'<a href="https://youtube.com/shorts/3DNCECL0qK0">Watch the demo</a></div></article>'+"".join(
f'''<article class="app"><img src="{icon}" alt="" width="72" height="72"><div><h3>{n.replace("&","&amp;")}</h3><p>{line}</p><ul>{"".join(f"<li>{d}</li>" for d in ds)}</ul><a class="button" href="https://play.google.com/store/apps/details?id={i}">Get it on Google Play</a></div></article>'''
for n,i,icon,line,ds in APPS))

import content
content.build(page, NAME, POSTS)
