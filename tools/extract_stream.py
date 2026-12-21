# -*- coding: utf-8 -*-
"""Reads the Class 12 Commerce / Arts PYQ source banks and PDFs (outside this repo) and writes tools/<stream>-data.json.
usage: py -I -X utf8 tools/extract_stream.py commerce|arts"""
import os, re, json, glob, html, sys
import pymupdf
from stream_config import STREAMS
stream = sys.argv[1]; C = STREAMS[stream]
OUT = os.path.dirname(os.path.abspath(__file__))
MON = {'M': 'March', 'J': 'July', 'N': 'June'}
def label(tag): return MON[tag[0]] + ' 20' + tag[1:]
def when(tag): return (int(tag[1:]), {'M': 3, 'N': 6, 'J': 7}[tag[0]])
SUP = str.maketrans('0123456789+-n', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿ'); SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
def plain(t):
    t = re.sub(r'«([^|»]*)\|([^»]*)»', r'\1/\2', t)
    t = re.sub(r'<sup>(.*?)</sup>', lambda m: m.group(1).translate(SUP), t); t = re.sub(r'<sub>(.*?)</sub>', lambda m: m.group(1).translate(SUB), t)
    t = re.sub(r'<[^>]+>', '', t); t = html.unescape(t)
    return re.sub(r'\s+', ' ', t.replace('//', ' ').replace('¦', ' ')).strip()
book = pymupdf.open(C['book_pdf'])
btext = [p.get_text()[:400] for p in book]
subjects = []
for slug, pname, d, disp, line, lang in C['subjects']:
    src = f'{C["src"]}/{d}'
    chapters = json.load(open(src + '/_meta.json', encoding='utf-8'))['chapters']
    ents = {}; tags = set(); perch = {}
    for f in sorted(g for g in glob.glob(src + '/*.txt') if re.match(r'[MJN]\d\d\.txt$', os.path.basename(g))):
        tag = os.path.splitext(os.path.basename(f))[0]; tags.add(tag)
        for l in open(f, encoding='utf-8'):
            if not l.strip(): continue
            ch, sec, mk, text = l.rstrip('\n').split('|', 3); ch = int(ch)
            nt = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', text)).strip().lower()
            if d in C['esc']: nt = re.sub(r'[^\w<>]+', ' ', re.sub(r'\((?:\d+|[ivx]+|[a-d])\)', ' ', nt)).strip()
            k = (ch, sec, int(mk), nt)
            if k in ents: ents[k][1].add(tag)
            else: ents[k] = [text, {tag}]; perch[ch] = perch.get(ch, 0) + 1
    cand = [(len(v[1]), k[0], plain(v[0])) for k, v in ents.items() if len(v[1]) > 1]
    cand = [c for c in cand if 25 < len(c[2]) < 260 and not c[2].endswith(':') and '{' not in c[2]]
    rep = sorted(cand, key=lambda r: (-r[0], r[1]))[:8]
    sd = pymupdf.open(f'{C["pdfs"]}/2. Subject PDFs/{pname} - PYQ 2027 (ClassConnect).pdf')
    first = sd[0].get_text()[:400]
    start = next((i + 1 for i, t in enumerate(btext) if t == first), None)
    subjects.append(dict(slug=slug, pdf=pname, name=disp, line=line, lang=lang, chapters=[dict(no=i + 1, name=n, questions=perch.get(i + 1, 0)) for i, n in enumerate(chapters)],
        questions=len(ents), papers=sorted(tags, key=when), paperLabels=[label(t) for t in sorted(tags, key=when)], repeated=[dict(times=t, chapter=c, q=q) for t, c, q in rep], pages=len(sd), bookStart=start))
toc = next(book[i].get_text() for i in range(0, 8) if 'Contents' in book[i].get_text()[:40])
rng = [(int(x), int(y)) for x, y in re.findall(r'(\d+)\s*–\s*(\d+)', toc)]
assert len(rng) == len(subjects), (len(rng), len(subjects))
for s, (a0, a1) in zip(subjects, rng):
    assert s['bookStart'] == a0, (s['name'], s['bookStart'], a0)
    s['bookEnd'] = a1; s['marks'] = 80
json.dump(dict(pages=len(book), total=sum(s['questions'] for s in subjects), subjects=subjects), open(f'{OUT}/{stream}-data.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(stream, 'total', sum(s['questions'] for s in subjects), 'book pages', len(book))
for s in subjects: print(s['name'], s['questions'], 'papers', len(s['papers']), s['paperLabels'][0], '-', s['paperLabels'][-1], 'pp', s['bookStart'], s['bookEnd'], [c['questions'] for c in s['chapters']], 'rep', len(s['repeated']))
