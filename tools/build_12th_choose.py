# -*- coding: utf-8 -*-
"""Builds ebook/12th.html: asks which stream, then links to that stream's PYQ book.
usage: py -I -X utf8 tools/build_12th_choose.py"""
import os, re, sys, html, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); REPO = os.path.dirname(HERE); EBOOK = os.path.join(REPO, 'ebook')
import site_chrome
SITE = 'https://classconnect.madebygrads.me'; E = html.escape
src = open(os.path.join(EBOOK, 'subjects', 'marathi.html'), encoding='utf-8').read().replace('\r\n', '\n')
STYLE = re.search(r'<style>.*?</style>', src, re.S).group(0)
EXTRA = '''<style>.streams{display:grid;grid-template-columns:repeat(auto-fit,minmax(16rem,1fr));gap:clamp(1.5rem,4vw,3rem);margin:2.25rem 0 3rem}
.bk{display:flex;flex-direction:column;color:var(--fg);text-decoration:none}
.bk figure{margin:0 0 1.4rem;padding:1.6rem 1.6rem 0;border-radius:1.5rem;background:linear-gradient(160deg,rgba(124,58,237,.14),rgba(189,224,69,.16)),var(--card);border:1px solid var(--bd2);display:grid;place-items:end center;overflow:hidden;aspect-ratio:1/1.08}
.bk img{display:block;width:76%;height:auto;border-radius:.4rem .4rem 0 0;box-shadow:0 1.5rem 3rem rgba(40,15,90,.28);transform:translateY(.8rem) rotate(-2.5deg);transition:transform .35s cubic-bezier(.2,.7,.2,1)}
.bk:hover img,.bk:focus-visible img{transform:translateY(-.2rem) rotate(0) scale(1.04)}
.bk h3{margin:0 0 1rem;font:800 clamp(1.8rem,3vw,2.3rem)/1.05 Inter,sans-serif;letter-spacing:-.03em}
.bk .meta{margin-bottom:1rem!important}
.bk .sj{margin:0 0 1.1rem;font-size:.9375rem;line-height:1.6;color:var(--fd)}
.bk .go{margin-top:auto;display:inline-flex;align-items:center;gap:.6rem;align-self:flex-start;padding:.7rem 1.3rem;border-radius:2rem;background:var(--pm);color:#fff;font-weight:600;transition:gap .2s}
html[data-theme=dark] .bk .go{background:#7c3aed}
.bk:hover .go,.bk:focus-visible .go{gap:1rem}
.bk:focus-visible{outline:.2rem solid var(--pm);outline-offset:.5rem;border-radius:1rem}
.faq details{background:var(--card);border:1px solid var(--bd2);border-radius:1rem;padding:.9rem 1.2rem;margin:.6rem 0}.faq summary{cursor:pointer;font-weight:600}.faq p{margin:.6rem 0 0;color:var(--fd)}</style>'''
CARDS = [('Science', '/12th-science-maharashtra-board-pyq-book', 11, '3,738', 240, 'Physics, Chemistry, Maths and Statistics, Biology, Computer Science, Electronics, English, Hindi, Marathi.'),
         ('Commerce', '/12th-commerce-maharashtra-board-pyq-book', 8, '2,420', 260, 'Book-keeping and Accountancy, Economics, Organisation of Commerce and Management, Secretarial Practice, Maths and Statistics, English, Hindi, Marathi.'),
         ('Arts', '/12th-arts-maharashtra-board-pyq-book', 11, '3,061', 216, 'History, Geography, Political Science, Economics, Psychology, Sociology, Philosophy, Logic, English, Hindi, Marathi.')]
title = 'Class 12 Maharashtra Board PYQ Books: Choose Your Stream | ClassConnect'
desc = 'Free Class 12 Maharashtra Board previous-year question books. Choose Science, Commerce or Arts.'
COVER = {'Science': '/books/12th/cover.jpg', 'Commerce': '/books/12th-commerce/cover.jpg', 'Arts': '/books/12th-arts/cover.jpg'}
def card(n, u, k, q, pg, t):
    return (f'<a class="bk" href="{u}"><figure><img src="{COVER[n]}" width="909" height="1287" loading="lazy" alt="Cover of the Class 12 {n} PYQ Book 2027"></figure>'
            f'<h3>{n}</h3><p class="meta"><span><b>{k}</b>subjects</span><span><b>{q}</b>questions</span><span><b>{pg}</b>pages</span></p><p class="sj">{E(t)}</p>'
            f'<span class="go">Open the {n} book <span aria-hidden="true">→</span></span></a>')
cards = ''.join(card(*c) for c in CARDS)
FAQ = [
 ('Which Class 12 streams have a free Maharashtra Board PYQ book on ClassConnect?', 'Science, Commerce and Arts. Each stream has one free e-book with its board questions arranged chapter by chapter, plus a separate PDF for every subject.'),
 ('Are the Class 12 PYQ books free?', 'Yes. Every book and every subject PDF can be downloaded or read online for free, with no sign-up.'),
 ('Which years do the Class 12 PYQ books cover?', 'Board papers from March 2022 to June 2026 for Science and Arts. Commerce core subjects start in March 2024; only its language papers go back to 2022. A question that repeated is printed once with every year it appeared.'),
 ('Do the books include answers?', 'No. They contain questions only, grouped by chapter. They are not an answer key.'),
 ('Is this the official Maharashtra Board question paper?', 'No. These are independent study aids compiled by ClassConnect from past papers. They are not published or endorsed by the Maharashtra State Board of Secondary and Higher Secondary Education.'),
]
URL = f'{SITE}/12th-maharashtra-board-pyq-book'
ld = {'@context': 'https://schema.org', '@graph': [
  {'@type': 'CollectionPage', '@id': URL, 'dateModified': '2026-12-22', 'name': 'Class 12 Maharashtra Board PYQ Books', 'url': URL, 'inLanguage': 'en-IN', 'isPartOf': {'@type': 'WebSite', 'url': f'{SITE}/', 'name': 'ClassConnect'}, 'about': 'Maharashtra Board HSC previous-year question papers, Science, Commerce and Arts',
   'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': f'Class 12 {n} PYQ Book 2027', 'url': SITE + u} for i, (n, u, *_r) in enumerate(CARDS)]}},
  {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'ClassConnect', 'item': f'{SITE}/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Class 12 PYQ books', 'item': URL}]},
  {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}]}
faq_html = '<h2>Common questions</h2><div class="faq">' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ) + '</div>'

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
{site_chrome.og_block(title, desc, "/12th-maharashtra-board-pyq-book", "/books/og/12th-streams.jpg", "Class 12 Maharashtra Board PYQ books: Science, Commerce and Arts")}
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
  <p>ClassConnect publishes three free Class 12 Maharashtra Board PYQ books, one each for Science, Commerce and Arts: 9,219 HSC board questions from papers set between March 2022 and June 2026 (the Commerce core subjects start in March 2024), grouped chapter by chapter, with a separate PDF for every subject. The books contain questions only, with no answer key. Which stream are you in?</p>
  <h2 class="sr-only">Choose your stream</h2><div class="streams">{cards}</div>
  {faq_html}
</main>
{site_chrome.footer()}
</body>
</html>
'''
open(os.path.join(EBOOK, '12th.html'), 'w', encoding='utf-8', newline='\n').write(out)
print('built 12th.html')
