# -*- coding: utf-8 -*-
"""Builds ebook/12th.html: asks which stream, then links to that stream's PYQ book.
usage: py -I -X utf8 tools/build_12th_choose.py"""
import os, re, sys, html, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); REPO = os.path.dirname(HERE); EBOOK = os.path.join(REPO, 'ebook')
import site_chrome
SITE = 'https://classconnects.vercel.app'; E = html.escape
src = open(os.path.join(EBOOK, 'subjects', 'marathi.html'), encoding='utf-8').read().replace('\r\n', '\n')
STYLE = re.search(r'<style>.*?</style>', src, re.S).group(0)
EXTRA = '''<style>.streams{display:grid;grid-template-columns:repeat(auto-fit,minmax(16rem,1fr));gap:1.1rem;margin:1.5rem 0}
.sub{background:var(--card);border:1px solid var(--bd2);border-radius:1.375rem;box-shadow:0 1.125rem 2.75rem rgba(60,20,120,.09)}
.sub h3{font-family:'Unbounded',sans-serif}.sub p.desc{margin:0;font-size:.9375rem;line-height:1.55;color:var(--fd)}</style>'''
CARDS = [('Science', '/12th-science-maharashtra-board-pyq-book', 11, '3,738', 240, 'Physics, Chemistry, Maths and Statistics, Biology, Computer Science, Electronics, English, Hindi, Marathi.'),
         ('Commerce', '/12th-commerce-maharashtra-board-pyq-book', 8, '2,411', 260, 'Book-keeping and Accountancy, Economics, Organisation of Commerce and Management, Secretarial Practice, Maths and Statistics, English, Hindi, Marathi.'),
         ('Arts', '/12th-arts-maharashtra-board-pyq-book', 11, '3,218', 200, 'History, Geography, Political Science, Economics, Psychology, Sociology, Philosophy, Logic, English, Hindi, Marathi.')]
title = 'Class 12 Maharashtra Board PYQ Books: Choose Your Stream | ClassConnect'
desc = 'Free Class 12 Maharashtra Board previous-year question books. Choose Science, Commerce or Arts.'
cards = ''.join(f'<article class="sub"><h3>{n}</h3><p class="meta"><span><b>{k}</b>subjects</span><span><b>{q}</b>questions</span><span><b>{pg}</b>book pages</span></p><p class="desc">{E(t)}</p><div class="row"><a class="go" href="{u}">Open the {n} book →</a></div></article>' for n, u, k, q, pg, t in CARDS)
ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Class 12 PYQ Books', 'url': f'{SITE}/12th-maharashtra-board-pyq-book', 'isPartOf': {'@type': 'WebSite', 'url': f'{SITE}/'}}
out = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc, quote=True)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{SITE}/12th-maharashtra-board-pyq-book">
<link rel="icon" type="image/svg+xml" href="/assets/logo.svg">
<link rel="icon" href="/favicon.ico" sizes="any">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(',', ':'))}</script>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@700;900&family=Space+Mono:wght@400;700&family=Inter:wght@400;500;600&display=optional" rel="stylesheet">
{STYLE}
{EXTRA}
</head>
<body>
{site_chrome.header('')}
<main>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">ClassConnect</a> › Class 12 PYQ</nav>
  <h1><span class="o">Class 12</span> PYQ books</h1>
  <p>Which stream are you in? Pick one and we'll take you to its free Maharashtra Board previous-year question book.</p>
  <h2 class="sr-only">Choose your stream</h2><div class="streams">{cards}</div>
</main>
{site_chrome.footer()}
</body>
</html>
'''
open(os.path.join(EBOOK, '12th.html'), 'w', encoding='utf-8', newline='\n').write(out)
print('built 12th.html')
