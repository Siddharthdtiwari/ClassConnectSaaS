# -*- coding: utf-8 -*-
"""Builds the Class 12 Commerce / Arts PYQ book page, the subject pages, the cover and the social cards, and copies the PDFs.
Run tools/extract_stream.py <stream> first (it writes tools/<stream>-data.json).
usage: py -I -X utf8 tools/build_stream.py commerce|arts"""
import os, re, json, html, shutil
import pymupdf
from PIL import Image, ImageDraw, ImageFont

import sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); REPO = os.path.dirname(HERE); EBOOK = os.path.join(REPO, 'ebook')
from stream_config import STREAMS
STREAM = sys.argv[1]; C = STREAMS[STREAM]; LAB = C['Label']
SITE = 'https://classconnect.madebygrads.me'
DATE = '2026-12-21'
BOOK_URL = C['book_url']
DIRN = C['dir']
BOOK_FILE = f'maharashtra-board-class-12-{STREAM}-pyq-2027.pdf'
BOOK_PDF = f'/books/{DIRN}/{BOOK_FILE}'
E = html.escape
D = json.load(open(os.path.join(HERE, f'{STREAM}-data.json'), encoding='utf-8'))
S = D['subjects']
TITLE = {s['slug']: s['name'] for s in S}
def sub_line(title, line):
    """Secondary label under a subject heading, without repeating the heading ("English" + "English (Yuvakbharati)" -> "(Yuvakbharati)")."""
    n = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
    if n(line) == n(title): return ''
    if line.lower().startswith(title.lower()): line = line[len(title):].strip(' ,-:')
    return line

def surl(s): return f'/solutions/{s["slug"]}-{C["suffix"]}'
def spdf(s): return f'/books/{DIRN}/{s["slug"]}-pyq-2027.pdf'
def num(n): return f'{n:,}'
TOTAL = D['total']; PAGES = D['pages']
PAPER_MIN = min(len(s['papers']) for s in S); PAPER_MAX = max(len(s['papers']) for s in S)
# the real span of the papers in this bank (Commerce starts in March 2024), never a fixed range
_ORD = {'M': 3, 'N': 6, 'J': 7}; _MN = {'M': 'March', 'N': 'June', 'J': 'July'}
_key = lambda t: (int(t[1:]), _ORD[t[0]])
_tags = sorted({t for s_ in S for t in s_['papers']}, key=_key)
# headline range = where most subjects start; subjects that go further back are named in EARLIER_NOTE
import collections as _c
_firsts = _c.Counter(min(s_['papers'], key=_key) for s_ in S)
_core = max(_firsts, key=lambda t: (_firsts[t], -_key(t)[0]))
_early = [s_ for s_ in S if _key(min(s_['papers'], key=_key)) < _key(_core)]
EARLIER_NOTE = (' Only the language subjects (' + ', '.join(TITLE[s_['slug']] for s_ in _early) + f') go further back, to {_MN[min(_tags, key=_key)[0]]} 20{min(_tags, key=_key)[1:]}.') if _early else ''
_tags = [t for t in _tags if _key(t) >= _key(_core)]
FIRST_TXT = f'{_MN[_tags[0][0]]} 20{_tags[0][1:]}'; LAST_TXT = f'{_MN[_tags[-1][0]]} 20{_tags[-1][1:]}'
RANGE_TXT = f'{FIRST_TXT} to {LAST_TXT}'; YEARS_TXT = f'20{_tags[0][1:]}–20{_tags[-1][1:]}'
LANG_SLUGS = ('english', 'hindi', 'marathi')
OTHERS = [(k, v) for k, v in STREAMS.items() if k != STREAM]

# ---------- shared pieces, taken from the existing restyled pages so the look stays identical ----------
src = open(os.path.join(EBOOK, 'subjects', 'marathi.html'), encoding='utf-8').read().replace('\r\n', '\n')
STYLE = re.search(r'<style>.*?</style>', src, re.S).group(0)
import site_chrome
def header(here): return site_chrome.header(BOOK_URL if here == 'book12' else '')
S10 = [('marathi', 'Marathi'), ('english', 'English'), ('hindi', 'Hindi'), ('mathematics-part-i', 'Algebra'), ('mathematics-part-ii', 'Geometry'), ('science-and-technology-part-i', 'Science 1'), ('science-and-technology-part-ii', 'Science 2'), ('history-and-political-science', 'History'), ('geography', 'Geography')]
def footer_links(): return ''

def head(title, desc, canon, og_img, ld, og_type='website'):
    t, d = E(title, quote=True), E(desc, quote=True)
    return f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{SITE}{canon}">
<link rel="icon" type="image/svg+xml" href="/assets/logo.svg">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="ClassConnect">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{t}">
<meta property="og:image" content="{SITE}{og_img}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{t}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}{og_img}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{SITE}{canon}">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(',', ':'))}</script>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@700;900&family=Space+Mono:wght@400;700&family=Inter:wght@400;500;600&display=optional" rel="stylesheet">
{STYLE}
</head>
<body>
'''
def faq_html(items): return '<div class="faq">' + ''.join(f'<details{" open" if i == 0 else ""}><summary>{E(q)}</summary><p>{E(a)}</p></details>' for i, (q, a) in enumerate(items)) + '</div>'
def faq_ld(items): return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}
def first_word(h1):
    m = re.match(r'(\S+)(.*)', h1); return f'<span class="o">{E(m.group(1))}</span>{E(m.group(2))}'
NOTE = 'Independent study aid. Not published or endorsed by the Maharashtra State Board of Secondary and Higher Secondary Education. Board question papers remain the property of their respective owners. No question is guaranteed to appear in any examination.'
BOOK_ID = f'{SITE}{BOOK_URL}#book'
ORG = {'@type': 'Organization', '@id': f'{SITE}/#organization', 'name': 'ClassConnect', 'url': f'{SITE}/', 'sameAs': ['https://www.instagram.com/classconnects/', 'https://www.youtube.com/@classconnects']}
PDF_MB = round(os.path.getsize(C['book_pdf']) / 1048576, 1)

# ---------- subject pages ----------
def subject_page(s):
    T = TITLE[s['slug']]; n = s['questions']; papers = len(s['papers']); lab = s['paperLabels']; chs = s['chapters']
    real = [c for c in chs if not c['name'].lower().startswith('other')] or chs   # a catch-all 'Other topics' bucket is not a chapter to start with
    top = sorted(real, key=lambda c: -c['questions'])[:3]
    topt = ', '.join(f'{c["name"]} ({c["questions"]})' for c in top)
    unit = 'section' if s['slug'] in ('english', 'hindi', 'marathi') else 'chapter'
    url = surl(s); lang = s['lang']; pdf = spdf(s)
    pr = f'{s["bookStart"]}–{s["bookEnd"]}'
    title = f'12th {T} ({LAB}) PYQ 2027 PDF – HSC Maharashtra Board'
    if len(title) > 62: title = title.replace(' PYQ 2027 PDF – HSC Maharashtra Board', ' PYQ 2027 | HSC Board')  # Google cuts titles near 60 characters
    desc = f'{T} PYQ for Maharashtra Board Class 12 {LAB} (2027): {n} past board questions, {unit}-wise question count and repeated questions. Free PDF.'
    kw = f'12th {T} PYQ, HSC {T} question bank, Maharashtra Board 12th {T} previous year question papers, {T} PYQ 2027'
    rep = [] if s['slug'] in ('english', 'hindi', 'marathi') else list(s['repeated'])   # language papers repeat fixed instruction lines, not useful questions
    faq = [
        (f'Where can I download the 12th {T} previous year question paper PDF for Maharashtra Board?', f'ClassConnect offers a free PDF of {n} {T} questions taken from HSC {LAB} board papers between {lab[0]} and {lab[-1]}. The questions are arranged {unit}-wise as a question bank; the original full question papers are not reproduced as separate papers.'),
        (f'What are the important {T} questions for the HSC 2027 board exam?', (f'Start with the questions that repeated in past papers, listed on this page, and the {unit}s with the most questions: {topt}. ' if len(rep) >= 2 else f'Start with the {unit}s that have the most questions in past papers: {topt}. ') + 'No question is guaranteed to appear in 2027.'),
        (f'Which {T} {unit} has the most questions in past papers?', f'In this question bank, {top[0]["name"]} has the most ({top[0]["questions"]}), followed by {top[1]["name"]} ({top[1]["questions"]}). The figures come from the past papers collected in the book; they are not an official marks distribution.'),
        (f'How many {T} previous year questions are in this PDF?', f'{n} board questions arranged {unit} by {unit}, from {papers} Maharashtra HSC {LAB} papers between {lab[0]} and {lab[-1]}.'),
        (f'Is this the official {T} marks weightage for 2027?', f'No. The counts show how often each {unit} appears in the past papers in this question bank. The official paper pattern and marks distribution are published by the Maharashtra State Board; confirm them with your college.'),
        (f'Are {T} questions from the 2026 and 2025 board papers included?', f'The papers covered are {", ".join(lab)}. Some sittings were not available.'),
        (f'Is the {T} PYQ PDF free, and does it have answers?', 'It is free to read or download from ClassConnect without signing up. It is a question bank without an answer key, so check answers with your textbook and teacher.'),
    ]
    other_books = ''.join(f'<li><a href="{v["book_url"]}">Class 12 {v["Label"]} PYQ Book</a></li>' for k, v in [('science', dict(book_url='/12th-science-maharashtra-board-pyq-book', Label='Science'))] + OTHERS)
    other = ''.join(f'<li><a href="{surl(o)}">{E(TITLE[o["slug"]])} PYQ</a></li>' for o in S if o['slug'] != s['slug'])
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'LearningResource', '@id': f'{SITE}{url}#resource', 'name': f'{T} Previous Year Question Bank 2027, Class 12 {LAB} Maharashtra Board', 'url': f'{SITE}{url}', 'description': desc, 'dateModified': DATE,
         'learningResourceType': 'Question bank', 'educationalLevel': f'Class 12 {LAB} (HSC)', 'about': T, 'isAccessibleForFree': True, 'inLanguage': lang, 'isPartOf': {'@type': 'Book', '@id': BOOK_ID, 'url': f'{SITE}{BOOK_URL}'},
         'encoding': {'@type': 'MediaObject', 'contentUrl': f'{SITE}{pdf}', 'encodingFormat': 'application/pdf'}, 'publisher': ORG},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'ClassConnect', 'item': f'{SITE}/'}, {'@type': 'ListItem', 'position': 2, 'name': f'Class 12 {LAB} PYQ Book 2027', 'item': f'{SITE}{BOOK_URL}'}, {'@type': 'ListItem', 'position': 3, 'name': f'{T} PYQ', 'item': f'{SITE}{url}'}]},
        faq_ld(faq)]}
    h1 = f'{T} PYQ 2027: Class 12 {LAB} Maharashtra Board'
    rows = ''.join(f'<tr><td lang="{lang}">{c["no"]}. {E(c["name"])}</td><td class="num">{c["questions"]}</td></tr>' for c in chs)
    reps = ''
    if len(rep) >= 2:
        reps = (f'<h2>Important and most repeated {E(T)} questions</h2>\n  <p>The most frequent one appeared in {rep[0]["times"]} of the covered papers. Practise them early, but no question is guaranteed to appear again.</p>\n  <ol class="rep">\n'
                + '\n'.join(f'    <li><span>Asked {r["times"]} times · {unit.capitalize()} {r["chapter"]}</span><div lang="{lang}">{E(r["q"])}</div></li>' for r in rep) + '\n  </ol>')
    body = f'''{header('subject')}
<main>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">ClassConnect</a> › <a href="{BOOK_URL}">Class 12 {LAB} PYQ Book 2027</a> › {E(T)}</nav>
  <h1>{first_word(h1)}</h1>
  <p>{n} previous year board questions for <strong>{E(s['line'])}</strong>, arranged {unit} by {unit} for the March 2027 HSC {LAB} exam. Taken from {papers} board papers between {lab[0]} and {lab[-1]}. Compiled by ClassConnect.</p>
  <p><strong>Quick answer:</strong> The 12th {E(T)} PYQ PDF for Maharashtra Board 2027 has {n} board questions from {papers} papers ({lab[0]} to {lab[-1]}), arranged {unit} by {unit}. The {unit}s with the most questions are {E(topt)}. It is free to download, without an answer key.</p>
  <div class="btns">
    <a class="btn main" href="{pdf}" download>Download {E(T)} PDF (free)</a>
    <a class="btn" href="{BOOK_PDF}#page={s['bookStart']}">Open in the full book</a>
  </div>

  <h2>{E(T)} {unit}-wise questions (Class 12 {LAB})</h2>
  <table>
    <thead><tr><th>{unit.capitalize()}</th><th class="num">Questions in book</th></tr></thead>
    <tbody>
      {rows}
    </tbody>
  </table>
  <p class="small">The figure is the number of different questions from that {unit} in the past papers this book covers. It is not an official Maharashtra Board marks distribution. Start with {E(top[0]['name'])} and {E(top[1]['name'])}, then work through the rest.</p>

  {reps}

  <h2>Board question papers covered</h2>
  <p>{", ".join(lab)}.</p>
  <p class="small">Also searched as: {E(kw)}.</p>

  <h2>Frequently asked questions</h2>
  {faq_html(faq)}

  <section class="sub" style="margin-top:40px">
    <h3>Run a coaching class?</h3>
    <p>ClassConnect also makes software for coaching and tuition classes: attendance, fees with PDF receipts, tests and a parent portal. Set up within a day.</p>
    <div class="row"><a href="/coaching-class-management-software">See the software</a><a href="https://wa.me/919324633166?text=Hi%2C%20I%20want%20a%20ClassConnect%20demo%20for%20my%20coaching%20class." rel="noopener">WhatsApp for a demo</a></div>
  </section>

  <h2>Other Class 12 {LAB} subjects</h2>
  <ul class="links">{other}<li><a href="{BOOK_URL}">Full 12th {LAB} book</a></li>{other_books}<li><a href="/10th-maharashtra-board-pyq-book">Class 10 PYQ Book</a></li></ul>

  <p class="small">{NOTE}</p>
</main>
{site_chrome.footer()}
</body>
</html>
'''
    return head(title, desc, url, f'/books/og/{DIRN}-{s["slug"]}.jpg', ld) + body

# ---------- book page ----------
def book_page():
    title = f'12th {LAB} Maharashtra Board PYQ Book PDF 2027 – Free Download'
    desc = f'Free HSC Class 12 {LAB} PYQ e-book for March 2027: {num(TOTAL)} Maharashtra Board questions from {RANGE_TXT}, chapter-wise, {len(S)} subjects. PDF download.'
    SUBJ_LIST = ', '.join(TITLE[x['slug']] for x in S if x['slug'] not in LANG_SLUGS)
    faq = [
        (f'Is this Class 12 {LAB} PYQ book free?', f'Yes. The full {PDF_MB} MB PDF can be read online or downloaded free from ClassConnect. No sign-up is needed.'),
        ('Which board and stream is the book for?', f'Maharashtra State Board (HSC), Standard 12, {LAB} stream, English medium. It covers {SUBJ_LIST}, plus the English, Hindi and Marathi language papers.'),
        ('Which years of board papers are covered?', f'Questions come from HSC {LAB} board papers from {RANGE_TXT}. The number of papers differs by subject ({PAPER_MIN} to {PAPER_MAX}), because some sittings were not available.{EARLIER_NOTE}'),
        ('Does the book include answers?', 'No. It is a question bank without an answer key. Check your answers with your textbook and your teacher.'),
        ('Is it the official board question paper?', 'No. It is an independent study aid. Questions are compiled by chapter from past papers and a repeated question is printed once with every year it appeared. The official papers belong to the Maharashtra State Board.'),
        ('Can I download a single subject?', 'Yes. Each subject has its own page and PDF, for example Physics, Chemistry, Maths and Biology. See the list on this page.'),
    ]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': ['Book', 'LearningResource'], '@id': BOOK_ID, 'name': f'Std XII {LAB} Previous Year Question Bank, March 2027 (Maharashtra State Board)', 'alternateName': [f'12th {LAB} Maharashtra Board PYQ Book', f'HSC {LAB} PYQ Question Bank 2027'],
         'url': f'{SITE}{BOOK_URL}', 'image': f'{SITE}/books/{DIRN}/cover.jpg', 'description': desc, 'bookEdition': 'Second Edition, December 2026', 'dateModified': '2026-12-22', 'bookFormat': 'https://schema.org/EBook', 'numberOfPages': PAGES,
         'inLanguage': ['en', 'mr', 'hi'], 'isAccessibleForFree': True, 'educationalLevel': f'Class 12 {LAB} (HSC)', 'learningResourceType': 'Question bank', 'about': [TITLE[s['slug']] for s in S],
         'author': ORG, 'publisher': ORG, 'encoding': {'@type': 'MediaObject', 'contentUrl': f'{SITE}{BOOK_PDF}', 'encodingFormat': 'application/pdf', 'contentSize': f'{PDF_MB} MB'},
         'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'INR', 'availability': 'https://schema.org/InStock', 'url': f'{SITE}{BOOK_URL}'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'ClassConnect', 'item': f'{SITE}/'}, {'@type': 'ListItem', 'position': 2, 'name': f'Class 12 {LAB} PYQ Book 2027', 'item': f'{SITE}{BOOK_URL}'}]},
        faq_ld(faq)]}
    cards = ''
    for s in S:
        unit = 'sections' if s['slug'] in ('english', 'hindi', 'marathi') else 'chapters'
        lst = ''.join(f'<li>{E(c["name"])}</li>' for c in s['chapters'])
        cards += f'''    <article class="sub" id="{s['slug']}">
      <h3>{E(TITLE[s['slug']])}{(' <span>' + E(sub_line(TITLE[s['slug']], s['line'])) + '</span>' if sub_line(TITLE[s['slug']], s['line']) else '')}</h3>
      <p class="meta"><span><b>{s['questions']}</b>questions</span><span><b>{len(s['papers'])}</b>papers</span><span><b>{s['bookStart']}–{s['bookEnd']}</b>pages</span></p>
      <details><summary>{len(s['chapters'])} {unit} covered</summary><ol lang="{s['lang']}">{lst}</ol></details>
      <div class="row"><a class="go" href="{surl(s)}">Questions by {unit[:-1]} →</a><a href="{BOOK_PDF}#page={s['bookStart']}">Open in full book</a></div>
    </article>
'''
    other_links = ''.join(f'<a href="{v["book_url"]}">Class 12 {v["Label"]} book</a>' for k, v in OTHERS)
    h1 = f'12th {LAB} Maharashtra Board PYQ Book 2027, Free PDF'
    body = f'''{header('book12')}
<main>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">ClassConnect</a> › <a href="/solutions">Solutions</a> › Class 12 {LAB} PYQ Book 2027</nav>
  <section class="hero">
    <div>
      <h1>{first_word(h1)}</h1>
      <p>The HSC <strong>Previous Year Question Bank for March 2027</strong>: {num(TOTAL)} board questions from {RANGE_TXT} papers, arranged chapter by chapter, for {len(S)} Standard 12 {LAB} subjects. Compiled by ClassConnect.</p>
      <div class="btns">
        <a class="btn main" href="{BOOK_PDF}" download>Download free e-book (PDF, {PDF_MB:g} MB)</a>
        <a class="btn" href="{BOOK_PDF}">Read online</a>
      </div>
      <ul class="facts"><li>{PAGES} pages</li><li>{num(TOTAL)} questions</li><li>{len(S)} subjects</li><li>{YEARS_TXT} papers</li><li>Year tags on every question</li></ul>
    </div>
    <figure style="margin:0"><a href="{BOOK_PDF}"><img src="/books/{DIRN}/cover.jpg" width="909" height="1287" alt="Cover of the Std XII {LAB} Previous Year Question Bank 2027, Maharashtra State Board, by ClassConnect"></a></figure>
  </section>

  <h2>Subject-wise HSC {LAB} PYQ with chapter list</h2>
  <div class="grid">
{cards}  </div>

  <section class="sub" style="margin-top:40px">
    <h3>Also free: more Maharashtra Board PYQ books</h3>
    <p>ClassConnect also has free question banks for Class 10 (all 9 subjects), Class 12 Science and the other Class 12 streams.</p>
    <div class="row"><a href="/10th-maharashtra-board-pyq-book">Class 10 book</a><a href="/12th-science-maharashtra-board-pyq-book">Class 12 Science book</a>{other_links}<a href="/coaching-class-management-software">Software for coaching classes</a></div>
  </section>

  <h2>What is inside</h2>
  <ul>
    <li><strong>Chapter-wise question counts</strong> on the first page of each subject.</li>
    <li><strong>Repeated questions</strong> printed once and tagged with every year they appeared.</li>
    <li>Questions grouped by chapter, with diagrams and figures that belong to them.</li>
    <li>A revision tracker at the back.</li>
  </ul>

  <h2>How to use it before the March 2027 exam</h2>
  <ol>
    <li>Open your subject and read its first page to see which chapters are asked most.</li>
    <li>Solve one chapter a day: write the answers, then check them with your textbook.</li>
    <li>Revisit questions that carry three or more year tags.</li>
    <li>In the last month, solve full papers against the clock.</li>
  </ol>

  <h2>Frequently asked questions</h2>
  {faq_html(faq)}

  <p class="small">{NOTE}</p>
</main>
{site_chrome.footer()}
</body>
</html>
'''
    return head(title, desc, BOOK_URL, f'/books/og/{DIRN}-pyq-book.jpg', ld, 'book') + body

# ---------- files ----------
def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, 'w', encoding='utf-8', newline='\n').write(text)
OUT = os.path.join(EBOOK, DIRN)
write(os.path.join(OUT, 'index.html'), book_page())
for s_ in S: write(os.path.join(OUT, 'subjects', s_['slug'] + '.html'), subject_page(s_))
shutil.copyfile(C['book_pdf'], os.path.join(OUT, BOOK_FILE))
for s_ in S: shutil.copyfile(os.path.join(C['pdfs'], '2. Subject PDFs', f'{s_["pdf"]} - PYQ 2027 (ClassConnect).pdf'), os.path.join(OUT, f'{s_["slug"]}-pyq-2027.pdf'))
book = pymupdf.open(os.path.join(OUT, BOOK_FILE))
pix = book[0].get_pixmap(matrix=pymupdf.Matrix(909 / book[0].rect.width, 909 / book[0].rect.width)); pix.pil_save(os.path.join(OUT, 'cover.jpg'), quality=88)

# ---------- social cards (1200 x 630) ----------
ASSETS = os.path.join(REPO, 'client', 'public', 'assets'); FONT = os.path.join(HERE, 'fonts')
def font(path, size, weight=None):
    f = ImageFont.truetype(path, size)
    if weight:
        try: f.set_variation_by_axes([weight])
        except Exception: pass
    return f
UNB = os.path.join(HERE, 'fonts', 'Unbounded.ttf'); INT = os.path.join(HERE, 'fonts', 'Inter.ttf')
def card(path, kicker, l1, l2, foot):
    im = Image.new('RGB', (1200, 630), (244, 240, 249)); d = ImageDraw.Draw(im, 'RGBA')
    for (cx, cy, r, col) in [(1050, 40, 420, (124, 58, 237, 52)), (60, 600, 380, (189, 224, 69, 70))]:
        for k in range(r, 0, -6): d.ellipse([cx - k, cy - k, cx + k, cy + k], fill=(col[0], col[1], col[2], max(1, int(col[3] * (1 - k / r) ** 2 * .35))))
    d.text((70, 70), kicker.upper(), font=font(INT, 28, 700), fill=(93, 58, 155))
    d.text((70, 150), l1.upper(), font=font(UNB, 78, 900), fill=(12, 12, 12))
    d.text((70, 250), l2.upper(), font=font(UNB, 78, 900), fill=(93, 58, 155))
    d.rounded_rectangle([70, 480, 1130, 560], 40, fill=(255, 255, 255, 235), outline=(215, 207, 232), width=2)
    d.text((110, 500), foot, font=font(INT, 32, 600), fill=(12, 12, 12))
    d.text((1130 - 20, 500), 'classconnect.madebygrads.me', font=font(INT, 30, 500), fill=(93, 58, 155), anchor='ra')
    im.save(path, quality=90)
OG = os.path.join(EBOOK, 'og')
card(os.path.join(OG, f'{DIRN}-pyq-book.jpg'), 'Maharashtra Board · HSC', f'12th {LAB}', 'PYQ Book 2027', f'{num(TOTAL)} questions · {len(S)} subjects · Free PDF')
SHORT = {'book-keeping-and-accountancy': 'Book-keeping', 'organisation-of-commerce-and-management': 'Commerce & Mgmt', 'secretarial-practice': 'Secretarial', 'mathematics-and-statistics': 'Maths & Stats', 'political-science': 'Pol. Science'}
for s_ in S:
    l1 = SHORT.get(s_['slug'], TITLE[s_['slug']])
    card(os.path.join(OG, f'{DIRN}-{s_["slug"]}.jpg'), f'12th {LAB} · PYQ 2027', l1, 'PYQ 2027', f'{s_["questions"]} questions · Free PDF')
print('built', len(S) + 1, 'pages;', os.path.getsize(os.path.join(OUT, 'cover.jpg')) // 1024, 'KB cover;', PDF_MB, 'MB book')
