# -*- coding: utf-8 -*-
"""Builds ebook/privacy.html and ebook/terms.html with the shared header, footer and styles.
usage: py -I -X utf8 tools/build_legal.py"""
import os, re, sys, html, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); REPO = os.path.dirname(HERE); EBOOK = os.path.join(REPO, 'ebook')
import site_chrome
SITE = 'https://classconnect.madebygrads.me'; UPDATED = '21 December 2026'; E = html.escape
src = open(os.path.join(EBOOK, 'subjects', 'marathi.html'), encoding='utf-8').read().replace('\r\n', '\n')
STYLE = re.search(r'<style>.*?</style>', src, re.S).group(0)
PAGES = {
 'privacy': ('Privacy Policy | ClassConnect', 'How ClassConnect handles the details you share when you request a demo, contact us or use the free study material.', 'Privacy Policy', [
  ('Who we are', '<p>ClassConnect makes software for coaching and tuition classes and publishes free Maharashtra Board study material. We are based in Andheri East, Mumbai. You can reach us at <a href="mailto:classconnectsupport@gmail.com">classconnectsupport@gmail.com</a> or on WhatsApp and phone at <a href="tel:+919324633166">9324633166</a>.</p>'),
  ('What we collect', '<ul><li><strong>Demo requests.</strong> When you use the demo form we receive your name, phone or WhatsApp number, email address and institute name. You can also tell us roughly how many students you have and the best time to call. These are optional.</li><li><strong>Messages.</strong> Anything you send us by email, WhatsApp or phone.</li><li><strong>Study material.</strong> You do not need an account or to give any personal details to read or download the PYQ books and solutions.</li><li><strong>Technical data.</strong> Like any website, our hosting provider records standard server logs such as IP address, browser and the pages requested. We use them to keep the site working and secure.</li><li><strong>Fonts.</strong> Our pages load their fonts from Google Fonts, so your browser contacts Google servers, which can see your IP address, when a page opens.</li><li><strong>Your device.</strong> The site saves your light or dark theme choice in your browser. We do not use advertising or analytics cookies.</li><li><strong>View counter.</strong> The footer shows how many times pages have been viewed. This is a plain number that goes up by one per page per visit. It stores no cookie, no IP address and nothing that identifies you.</li></ul>'),
  ('How we use it', '<p>We use your demo request details only to contact you about a demo of ClassConnect and to answer your questions. We do not sell your details and we do not use them for unrelated marketing. Messages that we send you on WhatsApp are sent by a person, not by an automated system.</p>'),
  ('Where your details go', '<p>Demo form details are sent to our team by email, and a confirmation email is sent to you. They are not stored in our website database. They stay in the email accounts of the ClassConnect team and our email provider. Our website is hosted on Vercel. Free study material listings are stored in a database that does not hold any visitor details.</p>'),
  ('Institutes that use ClassConnect', '<p>When a coaching class uses ClassConnect, that institute decides what student, parent and fee information goes into its own portal, and is responsible for it. We process that information only to run the software for the institute.</p>'),
  ('How long we keep it', '<p>We keep demo request emails for as long as we need them to follow up and keep business records. You can ask us at any time to delete your details, or to correct them, by emailing us.</p>'),
  ('Your choices', '<p>You can ask what details we hold about you, ask us to correct or delete them, or ask us to stop contacting you. Email <a href="mailto:classconnectsupport@gmail.com">classconnectsupport@gmail.com</a> and we will respond within a reasonable time.</p>'),
  ('Children', '<p>The study material is meant for students, but the site does not ask students for personal information. The demo form is meant for coaching class owners and staff.</p>'),
  ('Changes', f'<p>If we change how we handle personal details, we will update this page and the date below. Last updated: {UPDATED}.</p>')]),
 'terms': ('Terms of Use | ClassConnect', 'The terms for using the ClassConnect website, the free study material and the demo service.', 'Terms of Use', [
  ('Using this website', '<p>You may use this website and its free study material for personal and educational use. Teachers may share the free PDFs with their students and parents may print them. Please do not sell the PDFs, or remove ClassConnect branding and notices from them.</p>'),
  ('Study material is an aid, not the official paper', '<p>The PYQ books and solutions are independent study aids compiled by ClassConnect. They are not published or endorsed by the Maharashtra State Board of Secondary and Higher Secondary Education. Board question papers remain the property of their respective owners. Counts and "most asked" lists show how often questions appeared in the past papers in our books. They are not official marks distribution, and no question is guaranteed to appear in any examination. We try to keep the material accurate but we cannot promise it is free of mistakes, so check it against your textbook and your teacher.</p>'),
  ('Demo requests and the software', '<p>Requesting a demo is free and creates no obligation. Pricing and the scope of the service are agreed with each institute separately, in writing, before it starts. WhatsApp reminders and messages sent from ClassConnect are tap-to-send: a staff member reviews and sends them. Nothing is sent automatically.</p>'),
  ('Availability', '<p>We aim to keep the website available but do not guarantee that it will always be uninterrupted or error free. We may change or remove pages and files at any time.</p>'),
  ('Limit of liability', '<p>The website and study material are provided as they are. To the extent the law allows, ClassConnect is not liable for any loss arising from using them, including loss from relying on a question list or count in an examination.</p>'),
  ('Contact and governing law', f'<p>Questions about these terms: <a href="mailto:classconnectsupport@gmail.com">classconnectsupport@gmail.com</a>. These terms are governed by the laws of India. Last updated: {UPDATED}.</p>')]),
}
for slug, (title, desc, h1, secs) in PAGES.items():
    body = ''.join(f'<h2>{E(t)}</h2>\n{c}\n' for t, c in secs)
    ld = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': h1, 'url': f'{SITE}/{slug}', 'dateModified': '2026-12-21', 'isPartOf': {'@type': 'WebSite', 'url': f'{SITE}/'}}
    out = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc, quote=True)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{SITE}/{slug}">
<link rel="icon" type="image/svg+xml" href="/assets/logo.svg">
<link rel="icon" href="/favicon.ico" sizes="any">
{site_chrome.og_block(title, desc, "/" + slug, "/books/og/home.jpg", "ClassConnect: coaching class management software and free Maharashtra Board PYQ books")}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(',', ':'))}</script>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@700;900&family=Space+Mono:wght@400;700&family=Inter:wght@400;500;600&display=optional" rel="stylesheet">
{STYLE}
</head>
<body>
{site_chrome.header('')}
<main>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">ClassConnect</a> › {E(h1)}</nav>
  <h1><span class="o">{E(h1.split()[0])}</span> {E(' '.join(h1.split()[1:]))}</h1>
  <p class="small">Last updated {UPDATED}.</p>
  {body}
  <p class="small">This page is a plain-language summary of how we work. Have it reviewed by a lawyer if you need legal certainty.</p>
</main>
{site_chrome.footer()}
</body>
</html>
'''
    open(os.path.join(EBOOK, slug + '.html'), 'w', encoding='utf-8', newline='\n').write(out)
print('built privacy.html, terms.html')
