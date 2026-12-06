# -*- coding: utf-8 -*-
"""Reads the 12th Science PYQ source banks and PDFs (outside this repo) and writes tools/12th-data.json.
usage: py -I -X utf8 tools/extract_12th.py"""
import os, re, json, glob, html
import pymupdf
ROOT = r'D:/Tuition/2026-27/08 12th Science Board Papers'
SRC = ROOT + '/12th Science PYQ 2027 (ClassConnect)/Source files'
PDFS = ROOT + '/10. 12th Pyqs'
OUT = os.path.dirname(os.path.abspath(__file__))
bsrc = open(SRC + '/build.py', encoding='utf-8').read(); bns = {}
exec(bsrc[:bsrc.index('src, out =')], bns)
# slug, pdf name, dir, display name, textbook line, marks of the paper, language of the questions
SUBJ = [('physics', 'Physics', 'physics', 'Physics', 'Physics', 70, 'en'), ('chemistry', 'Chemistry', 'chemistry', 'Chemistry', 'Chemistry', 70, 'en'),
        ('mathematics-and-statistics', 'Maths', 'maths', 'Maths', 'Mathematics and Statistics', 80, 'en'), ('biology', 'Biology', 'biology', 'Biology', 'Biology', 70, 'en'),
        ('computer-science-paper-i', 'Computer Science I', 'cs1', 'Computer Science I', 'Computer Science, Paper I', 50, 'en'), ('computer-science-paper-ii', 'Computer Science II', 'cs2', 'Computer Science II', 'Computer Science, Paper II', 50, 'en'),
        ('electronics-paper-i', 'Electronics I', 'elec1', 'Electronics I', 'Electronics, Paper I', 50, 'en'), ('electronics-paper-ii', 'Electronics II', 'elec2', 'Electronics II', 'Electronics, Paper II', 50, 'en'),
        ('english', 'English', 'english', 'English', 'English (Yuvakbharati)', 80, 'en'), ('hindi', 'Hindi', 'hindi', 'Hindi', 'Hindi (Yuvakbharati)', 80, 'hi'), ('marathi', 'Marathi', 'marathi', 'Marathi', 'Marathi (Yuvakbharati)', 80, 'mr')]
MON = {'M': 'March', 'J': 'July', 'N': 'June'}
def label(tag): return MON[tag[0]] + ' 20' + tag[1:]
def when(tag): return (int(tag[1:]), {'M': 3, 'N': 6, 'J': 7}[tag[0]])
SUP = str.maketrans('0123456789+-n', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿ'); SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
def plain(t):
    t = re.sub(r'«([^|»]*)\|([^»]*)»', r'\1/\2', t)
    t = re.sub(r'<sup>(.*?)</sup>', lambda m: m.group(1).translate(SUP), t); t = re.sub(r'<sub>(.*?)</sub>', lambda m: m.group(1).translate(SUB), t)
    t = re.sub(r'<[^>]+>', '', t); t = html.unescape(t)
    return re.sub(r'\s+', ' ', t.replace('//', ' ').replace('¦', ' ')).strip()
book = pymupdf.open(PDFS + '/1. Book/12th Science - PYQ 2027 (ClassConnect) - Complete Book.pdf')
btext = [p.get_text()[:400] for p in book]
subjects = []
for slug, pname, d, disp, line, marks, lang in SUBJ:
    src = f'{SRC}/{d}'; mp = src + '/_meta.json'
    chapters = json.load(open(mp, encoding='utf-8'))['chapters'] if os.path.exists(mp) else bns[disp.upper()]
    ents = {}; tags = set(); perch = {}
    for f in sorted(glob.glob(src + '/*.txt')):
        tag = os.path.splitext(os.path.basename(f))[0]; tags.add(tag)
        for l in open(f, encoding='utf-8'):
            if not l.strip(): continue
            ch, sec, mk, text = l.rstrip('\n').split('|', 3); ch = int(ch)
            nt = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', text)).strip().lower()
            if d in ('cs1', 'cs2', 'elec1', 'elec2'): nt = re.sub(r'[^\w<>]+', ' ', re.sub(r'\((?:\d+|[ivx]+|[a-d])\)', ' ', nt)).strip()
            k = (ch, sec, mk, nt)
            if k in ents: ents[k][1].add(tag)
            else: ents[k] = [text, {tag}]; perch[ch] = perch.get(ch, 0) + 1
    cand = [(len(v[1]), k[0], plain(v[0])) for k, v in ents.items() if len(v[1]) > 1]
    cand = [c for c in cand if 25 < len(c[2]) < 260 and not c[2].endswith(':') and '{' not in c[2]]
    rep = sorted(cand, key=lambda r: (-r[0], r[1]))[:8]
    sd = pymupdf.open(f'{PDFS}/2. Subject PDFs/{pname} - PYQ 2027 (ClassConnect).pdf')
    first = sd[0].get_text()[:400]
    start = next((i + 1 for i, t in enumerate(btext) if t == first), None)
    subjects.append(dict(slug=slug, pdf=pname, name=disp, line=line, marks=marks, lang=lang, chapters=[dict(no=i + 1, name=n, questions=perch.get(i + 1, 0)) for i, n in enumerate(chapters)],
        questions=len(ents), papers=sorted(tags, key=when), paperLabels=[label(t) for t in sorted(tags, key=when)], repeated=[dict(times=t, chapter=c, q=q) for t, c, q in rep], pages=len(sd), bookStart=start))
for i, s in enumerate(subjects): s['bookEnd'] = (subjects[i + 1]['bookStart'] - 1) if i + 1 < len(subjects) else len(book) - 1
os.makedirs(OUT, exist_ok=True)
json.dump(dict(pages=len(book), total=sum(s['questions'] for s in subjects), subjects=subjects), open(OUT + '/12th-data.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('total', sum(s['questions'] for s in subjects), 'book pages', len(book))
for s in subjects: print(s['name'], s['questions'], 'papers', len(s['papers']), s['paperLabels'][0], '-', s['paperLabels'][-1], 'pp', s['bookStart'], s['bookEnd'], [c['questions'] for c in s['chapters']], 'rep', len(s['repeated']))
