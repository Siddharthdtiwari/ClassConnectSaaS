# -*- coding: utf-8 -*-
"""One header and one footer for every static ClassConnect page (the React pages use client/src/components/Nav.jsx and Footer.jsx,
which must list the same links). Keep all three in step when a page is added.
usage: py -I -X utf8 tools/site_chrome.py      (patches every page under ebook/)"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__)); EBOOK = os.path.join(os.path.dirname(HERE), 'ebook')
S10 = [('marathi', 'Marathi'), ('english', 'English'), ('hindi', 'Hindi'), ('mathematics-part-i', 'Algebra'), ('mathematics-part-ii', 'Geometry'),
       ('science-and-technology-part-i', 'Science 1'), ('science-and-technology-part-ii', 'Science 2'), ('history-and-political-science', 'History'), ('geography', 'Geography')]
S12 = [('physics', 'Physics'), ('chemistry', 'Chemistry'), ('mathematics-and-statistics', 'Maths and Statistics'), ('biology', 'Biology'), ('computer-science-paper-i', 'Computer Science I'),
       ('computer-science-paper-ii', 'Computer Science II'), ('electronics-paper-i', 'Electronics I'), ('electronics-paper-ii', 'Electronics II'), ('english', 'English'), ('hindi', 'Hindi'), ('marathi', 'Marathi')]
NAV = [('/#features', 'Features'), ('/coaching-class-management-software', 'Software'), ('/solutions', 'Solutions'), ('/10th-maharashtra-board-pyq-book', 'Class 10 PYQ'), ('/12th-science-maharashtra-board-pyq-book', 'Class 12 PYQ')]
DEMO = '/coaching-class-management-software#demo'

CSS = '''/* site chrome: the same header and footer as the home page */
:root{--nav-bg:rgba(244,240,249,.78);--bd2:rgba(12,12,12,.07);--purple-glow:rgba(124,58,237,.32);--foot-bg:rgba(255,255,255,.7);--surface:#fff}
.site-nav{position:sticky;top:0;z-index:100;display:flex;flex-wrap:nowrap;align-items:center;justify-content:space-between;gap:20px;padding:18px 48px;border:0;min-height:80px;box-sizing:border-box}
.site-nav::before{content:"";position:absolute;inset:0;background:var(--nav-bg);backdrop-filter:blur(30px);-webkit-backdrop-filter:blur(30px);border-bottom:1px solid var(--bd2);z-index:-1}
.site-nav .logo,.sf-brand .logo{display:flex;align-items:center;gap:10px;text-decoration:none}
.site-nav .logo img,.sf-brand .logo img{display:block;width:40px;height:40px}
.logo-name{font:900 .95rem Unbounded,sans-serif;letter-spacing:.05em;text-transform:uppercase;color:var(--fg)}
.logo-name span{color:var(--pm)}
.site-nav .nav-mid{display:flex;gap:30px}
.site-nav .nav-mid a{font:400 .62rem 'Space Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--fd);text-decoration:none}
.site-nav .nav-mid a:hover,.site-nav .nav-mid a[aria-current]{color:var(--fg)}
.site-nav .nav-mid a[aria-current]{border-bottom:2px solid var(--pm);padding-bottom:3px}
.site-nav .nav-cta{display:flex;align-items:center;gap:14px}
.btn-main{background:linear-gradient(180deg,#7c3aed 0%,#5d3a9b 100%);color:#fff;padding:12px 24px;border-radius:12px;font:700 .62rem Unbounded,sans-serif;letter-spacing:.08em;text-transform:uppercase;text-decoration:none;white-space:nowrap;box-shadow:0 4px 15px var(--purple-glow),inset 0 1px 1px rgba(255,255,255,.3);border:1px solid rgba(0,0,0,.2)}
.btn-main:hover{filter:brightness(1.1)}
.hamburger{display:none;flex-direction:column;gap:5px;background:none;border:0;padding:8px;cursor:pointer}
.hamburger span{display:block;width:24px;height:2px;background:var(--fg);transition:transform .3s,opacity .3s}
.hamburger.active span:nth-child(1){transform:translateY(7px) rotate(45deg)}.hamburger.active span:nth-child(2){opacity:0}.hamburger.active span:nth-child(3){transform:translateY(-7px) rotate(-45deg)}
.mobile-menu{position:fixed;inset:0;background:var(--bg);z-index:90;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;opacity:0;pointer-events:none;transition:opacity .35s}
.mobile-menu.open{opacity:1;pointer-events:all}
.mobile-menu a{font:700 1.1rem Unbounded,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:var(--fg);text-decoration:none}
.mobile-menu a.btn-main{color:#fff;font-size:.8rem}
@media (max-width:1000px){.site-nav{padding:14px 22px;min-height:72px}.site-nav .nav-cta{gap:10px}.site-nav .nav-mid,.site-nav .nav-cta .btn-main{display:none}.hamburger{display:flex}}
@media (max-width:400px){.site-nav{padding:12px 14px}.site-nav .logo-name{display:none}}
.site-foot{text-align:left;color:var(--fg);margin-top:40px;border-top:1px solid var(--bd2);background:var(--foot-bg);padding:48px 48px 26px;font-size:.88rem}
.sf-grid{max-width:1180px;margin:0 auto;display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr 1fr;gap:36px}
.sf-brand p{margin:14px 0 0;color:var(--fd);font-size:.84rem;line-height:1.6;max-width:300px}
.sf-grid h4{margin:0 0 14px;font:700 .62rem 'Space Mono',monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--pm)}
.sf-grid ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.sf-grid a{color:var(--fg);text-decoration:none;font-size:.84rem}.sf-grid a:hover{color:var(--pm);text-decoration:underline}
.sf-bottom{max-width:1180px;margin:36px auto 0;padding-top:20px;border-top:1px solid var(--bd2);display:flex;flex-wrap:wrap;gap:8px 28px;justify-content:space-between;font:400 .56rem 'Space Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--fd)}
.sf-bottom a{color:inherit}
@media (max-width:900px){.site-foot{padding:36px 22px 22px}.sf-grid{grid-template-columns:1fr 1fr}.sf-brand{grid-column:1/-1}}
@media (max-width:520px){.sf-grid{gap:26px 18px}.sf-grid a{font-size:.8rem}}
.sf-social{margin-top:10px!important;display:grid;gap:6px}.sf-brand .sf-social a{color:var(--pm)}
.theme-toggle{display:flex;align-items:center;background:var(--card);border:1px solid var(--b);border-radius:100px;padding:4px;gap:2px;cursor:pointer}
.theme-toggle:hover{border-color:var(--p)}
.tt-btn{width:32px;height:28px;border-radius:100px;display:flex;align-items:center;justify-content:center;border:0;background:transparent;color:var(--fd);cursor:pointer;padding:0}
html[data-theme=light] .tt-btn[data-t=light],html[data-theme=dark] .tt-btn[data-t=dark]{background:var(--p);color:#fff}
html[data-theme=dark]{color-scheme:dark;--nav-bg:rgba(5,5,10,.6);--bd2:rgba(240,235,224,.08);--foot-bg:rgba(255,255,255,.03);--surface:rgba(255,255,255,.06);--bg:#05050a;--card:rgba(255,255,255,.045);--fg:#F0EBE0;--fd:rgba(240,235,224,.7);--b:rgba(240,235,224,.13);--p:#8b5cf6;--pm:#a78bfa;--l:#bde045;--ol:#bde045}
html[data-theme=dark] body{background:radial-gradient(900px 620px at 88% -6%,rgba(124,58,237,.22),transparent 62%),radial-gradient(820px 620px at -6% 38%,rgba(189,224,69,.07),transparent 62%),var(--bg);background-attachment:fixed}
html[data-theme=dark] .btn,html[data-theme=dark] .links a{background:var(--surface);color:var(--fg);box-shadow:none}
html[data-theme=dark] .btn.main{background:linear-gradient(135deg,#7c3aed,#5d3a9b);color:#fff}
html[data-theme=dark] .sub,html[data-theme=dark] .faq details,html[data-theme=dark] table,html[data-theme=dark] ol.rep li,html[data-theme=dark] .facts li,html[data-theme=dark] .card{box-shadow:none}
html[data-theme=dark] h2::before{box-shadow:0 0 0 6px rgba(167,139,250,.18)}
html[data-theme=dark] .hero img{box-shadow:0 30px 70px rgba(0,0,0,.6)}
html[data-theme=dark] .site-nav .nav-mid a:hover,html[data-theme=dark] .site-nav .nav-mid a[aria-current]{color:var(--fg)}
.wa-float{position:fixed;right:28px;bottom:28px;z-index:120;display:flex;align-items:center;gap:10px;height:56px;padding:0 20px 0 16px;border-radius:999px;background:#25D366;color:#fff;text-decoration:none;box-shadow:0 10px 30px rgba(37,211,102,.4);font:700 .8rem Inter,sans-serif}
.wa-float:hover{filter:brightness(1.06)}
@media (max-width:640px){.wa-float{right:16px;bottom:16px;width:56px;padding:0;justify-content:center}.wa-label{display:none}}
@media print{.wa-float{display:none}}
@media print{.site-nav,.mobile-menu,.site-foot{display:none}}
'''

HEADJS = '<script>try{document.documentElement.setAttribute("data-theme",localStorage.getItem("classconnect-theme")==="dark"?"dark":"light")}catch(e){}</script>'
TOGGLE = '<div class="theme-toggle" id="tt" role="button" tabindex="0" aria-label="Toggle dark/light theme" title="Toggle theme"><button class="tt-btn" data-t="dark" aria-label="Dark mode"><svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button><button class="tt-btn" data-t="light" aria-label="Light mode"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="5"/><path d="M12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4"/></svg></button></div>'
SCRIPT = r'''<script>(function(){var t=document.getElementById('tt');if(t){var set=function(v){document.documentElement.setAttribute('data-theme',v);try{localStorage.setItem('classconnect-theme',v)}catch(e){}};t.addEventListener('click',function(e){var b=e.target.closest('.tt-btn');set(b?b.getAttribute('data-t'):(document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark'))})}})();</script><script>(function(){var b=document.getElementById('hb'),m=document.getElementById('mm');if(!b)return;b.addEventListener('click',function(){var o=m.classList.toggle('open');b.classList.toggle('active',o);b.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});})();</script>'''

def _logo():
    return '<a class="logo" href="/"><img src="/assets/logo.svg" alt="" width="40" height="40"><span class="logo-name">Class<span>Connect</span></span></a>'

def header(here=''):
    """here: path of the current page (marks its link as current)."""
    cur = lambda u: ' aria-current="page"' if u == here else ''
    mid = ''.join('<a href="%s"%s>%s</a>' % (u, cur(u), t) for u, t in NAV)
    menu = ''.join(f'<a href="{u}">{t}</a>' for u, t in NAV)
    return f'''<!--site:header-->
<header class="site-nav">
  {_logo()}
  <nav class="nav-mid" aria-label="Main">{mid}</nav>
  <div class="nav-cta"><a class="btn-main" href="{DEMO}">Request Demo →</a>{TOGGLE}<button class="hamburger" id="hb" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button></div>
</header>
<div class="mobile-menu" id="mm">{menu}<a class="btn-main" href="{DEMO}">Request Demo →</a></div>
{SCRIPT}
<!--/site:header-->'''

WA = '<a class="wa-float" href="https://wa.me/918451826909?text=Hi%20ClassConnect%2C%20I%27d%20like%20a%20demo%20for%20my%20coaching%20class." target="_blank" rel="noopener noreferrer" aria-label="Chat with ClassConnect on WhatsApp"><svg width="28" height="28" viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3C9 3 3.4 8.6 3.4 15.5c0 2.4.7 4.7 1.9 6.6L3 29l7.1-1.9c1.9 1 4 1.6 6.2 1.6 7 0 12.6-5.6 12.6-12.5S23 3 16 3zm0 22.9c-2 0-3.9-.6-5.5-1.6l-.4-.2-4.2 1.1 1.1-4.1-.3-.4a10.3 10.3 0 0 1-1.6-5.5C5.1 9.7 10 5 16 5s10.9 4.700 10.900 10.500S22 25.900 16 25.900zm5.600-7.700c-.3-.2-1.800-.9-2.100-1-.3-.1-.5-.2-.7.200-.2.300-.8 1-1 1.200-.2.200-.4.200-.7.100-.3-.2-1.300-.5-2.400-1.500-.9-.8-1.500-1.800-1.700-2.100-.2-.3 0-.5.100-.6.100-.1.300-.4.500-.5.200-.2.200-.3.300-.5.100-.2.100-.4 0-.5-.1-.2-.7-1.700-1-2.300-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.5.100-.8.400-.3.300-1 1-1 2.500s1.100 2.900 1.200 3.100c.2.200 2.100 3.300 5.200 4.500 3.100 1.200 3.100.8 3.600.8.600-.1 1.800-.7 2-1.400.3-.7.300-1.300.2-1.400-.1-.2-.3-.3-.6-.4z"/></svg><span class="wa-label">Chat on WhatsApp</span></a>'

def footer():
    col = lambda title, items: f'<div><h4>{title}</h4><ul>' + ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in items) + '</ul></div>'
    return f'''<!--site:footer-->
<footer class="site-foot">
  <div class="sf-grid">
    <div class="sf-brand">{_logo()}<p>Software for coaching and tuition classes, and free Maharashtra Board question banks for Class 10 and Class 12 Science. Built in Mumbai.</p><p>WhatsApp or call <a href="tel:+918451826909">8451826909</a><br><a href="mailto:classconnectsupport@gmail.com">classconnectsupport@gmail.com</a></p><p class="sf-social"><a href="https://www.instagram.com/classconnects/" rel="me noopener" target="_blank">Instagram @classconnects</a><a href="https://www.youtube.com/@classconnects" rel="me noopener" target="_blank">YouTube @classconnects</a></p></div>
    {col('Software', [('/coaching-class-management-software', 'Coaching software'), ('/#features', 'Features'), ('/#how', 'How it works'), ('/#platform', 'Portals'), ('/#faq', 'FAQ'), (DEMO, 'Request a demo')])}
    {col('Free solutions', [('/solutions', 'All solutions'), ('/10th-maharashtra-board-pyq-book', 'Class 10 PYQ Book'), ('/12th-science-maharashtra-board-pyq-book', 'Class 12 Science PYQ Book'), ('https://tuitionhub.vercel.app/', 'Tuition Hub, Marol')])}
    {col('Class 10 PYQ', [(f'/solutions/{s}-class-10-pyq-2027', n) for s, n in S10])}
    {col('Class 12 Science PYQ', [(f'/solutions/{s}-class-12-pyq-2027', n) for s, n in S12])}
  </div>
  <div class="sf-bottom"><span>© 2026 ClassConnect · Andheri East, Mumbai · 🏆 Best Mini Project, VPPCOE 2025–26</span><span>Independent study aids, not endorsed by the Maharashtra State Board</span></div>
</footer>
{WA}
<!--/site:footer-->'''

def here_of(rel):
    rel = rel.replace('\\', '/')
    if rel == 'index.html': return '/10th-maharashtra-board-pyq-book'
    if rel == 'software.html': return '/coaching-class-management-software'
    if rel == '12th/index.html': return '/12th-science-maharashtra-board-pyq-book'
    return ''

def patch_page(path, rel):
    raw = open(path, encoding='utf-8').read(); crlf = '\r\n' in raw; s = raw.replace('\r\n', '\n')
    # 1. css: drop the old pill/footer rules, add the new chrome once
    s = re.sub(r'^header\.top\{[^\n]*\n|^\.pill[^\n]*\n|^@media\(max-width:560px\)\{header\.top[^\n]*\n|^footer \.fl[^\n]*\n|^footer\{background:[^\n]*\n', '', s, flags=re.M)
    s = re.sub(r'/\* site chrome.*?@media print\{[^\n]*\}\n', '', s, flags=re.S)
    s = s.replace('</style>', CSS + '</style>', 1)
    s = re.sub(r'<!--theme-->.*?<!--/theme-->', '', s, flags=re.S)
    s = s.replace('<head>', '<head>\n<!--theme-->' + HEADJS + '<!--/theme-->', 1)
    s = s.replace('family=Unbounded:wght@700;900&family=Inter', 'family=Unbounded:wght@700;900&family=Space+Mono:wght@400;700&family=Inter') if 'Space+Mono' not in s else s
    # 2. markup
    h = header(here_of(rel)); f = footer()
    if '<!--site:header-->' in s: s = re.sub(r'<!--site:header-->.*?<!--/site:header-->', lambda m: h, s, flags=re.S)
    else: s, n = re.subn(r'<header class="top">.*?</header>', lambda m: h, s, count=1, flags=re.S); assert n, rel
    if '<!--site:footer-->' in s: s = re.sub(r'<!--site:footer-->.*?<!--/site:footer-->', lambda m: f, s, flags=re.S)
    else: s, n = re.subn(r'<footer>.*?</footer>', lambda m: f, s, count=1, flags=re.S); assert n, rel
    open(path, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)

if __name__ == '__main__':
    n = 0
    for root, _, files in os.walk(EBOOK):
        for fn in files:
            if fn.endswith('.html'):
                p = os.path.join(root, fn); patch_page(p, os.path.relpath(p, EBOOK)); n += 1
    print('patched', n, 'pages')
