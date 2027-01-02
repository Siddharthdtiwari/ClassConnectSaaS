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
NAV = [('/#features', 'Features'), ('/coaching-class-management-software', 'Software'), ('/solutions', 'Solutions'), ('/10th-maharashtra-board-pyq-book', 'Class 10 PYQ'), ('/12th-maharashtra-board-pyq-book', 'Class 12 PYQ')]
DEMO = '/coaching-class-management-software#demo'

CSS = '''/* site chrome: the same header and footer as the home page */
:root{--nav-bg:rgba(244,240,249,1);--bd2:rgba(12,12,12,.07);--purple-glow:rgba(124,58,237,.32);--foot-bg:rgba(255,255,255,.7);--surface:#fff}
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
.mobile-menu{position:fixed;inset:0;background:var(--bg);z-index:300;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;opacity:0;visibility:hidden;pointer-events:none;transition:opacity .35s,visibility 0s .35s}
.mobile-menu.open{opacity:1;visibility:visible;pointer-events:all;transition:opacity .35s}
.mm-close{position:absolute;top:16px;right:16px;width:52px;height:52px;border-radius:50%;border:2px solid currentColor;background:transparent;color:var(--fg);font:700 1.4rem/1 sans-serif;cursor:pointer;display:flex;align-items:center;justify-content:center}
.mm-close:focus-visible,.hamburger:focus-visible{outline:3px solid #7c3aed;outline-offset:3px}
.mobile-menu a{font:700 1.1rem Unbounded,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:var(--fg);text-decoration:none}
.mobile-menu a.btn-main{color:#fff;font-size:.8rem}
@media (max-width:1000px){.site-nav{padding:14px 22px;min-height:72px}.site-nav .nav-cta{gap:10px}.site-nav .nav-mid,.site-nav .nav-cta .btn-main{display:none}.hamburger{display:flex}}
@media (max-width:400px){.site-nav{padding:12px 14px}.site-nav .logo{gap:6px}.site-nav .logo img{width:34px;height:34px}.logo-name{font-size:.78rem;letter-spacing:.02em}.site-nav .nav-cta{gap:8px}}@media (max-width:340px){.site-nav .logo-name{display:none}}
.site-foot{text-align:left;color:var(--fg);margin-top:40px;border-top:1px solid var(--bd2);background:var(--foot-bg);padding:48px 48px 26px;font-size:.88rem}
.sf-grid{max-width:1180px;margin:0 auto;display:grid;grid-template-columns:1.6fr 1fr 1fr;gap:36px}
.sf-brand p{margin:14px 0 0;color:var(--fd);font-size:.84rem;line-height:1.6;max-width:300px}
.sf-grid h3{margin:0 0 14px;font:700 .62rem 'Space Mono',monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--pm)}
.sf-grid ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.sf-grid a{color:var(--fg);text-decoration:none;font-size:.84rem}.sf-grid a:hover{color:var(--pm);text-decoration:underline}
.site-foot{padding-bottom:96px}.sf-bottom{max-width:1180px;margin:36px auto 0;padding-top:20px;border-top:1px solid var(--bd2);display:flex;flex-wrap:wrap;gap:8px 28px;justify-content:space-between;font:400 .56rem 'Space Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--fd)}
.sf-bottom a{color:inherit}
@media (max-width:900px){.site-foot{padding:36px 22px 90px}.sf-grid{grid-template-columns:1fr 1fr}.sf-brand{grid-column:1/-1}}
@media (max-width:520px){.sf-grid{gap:26px 18px}.sf-grid a{font-size:.8rem}}
.sf-social{margin-top:14px!important;display:flex;gap:10px}.sf-brand .sf-social a{width:42px;height:42px;display:inline-flex;align-items:center;justify-content:center;border-radius:50%;border:1px solid var(--b);background:var(--card);color:var(--pm);transition:.2s}.sf-brand .sf-social a:hover{background:var(--p);border-color:var(--p);color:#fff}
.theme-toggle{display:flex;align-items:center;background:var(--card);border:1px solid var(--b);border-radius:100px;padding:4px;gap:2px;cursor:pointer}
.theme-toggle:hover{border-color:var(--p)}
.tt-btn{width:32px;height:28px;border-radius:100px;display:flex;align-items:center;justify-content:center;border:0;background:transparent;color:var(--fd);cursor:pointer;padding:0}
html[data-theme=light] .tt-btn[data-t=light],html[data-theme=dark] .tt-btn[data-t=dark]{background:var(--p);color:#fff}
html[data-theme=dark]{color-scheme:dark;--nav-bg:rgba(5,5,10,1);--bd2:rgba(240,235,224,.08);--foot-bg:rgba(255,255,255,.03);--surface:rgba(255,255,255,.06);--bg:#05050a;--card:rgba(255,255,255,.045);--fg:#F0EBE0;--fd:rgba(240,235,224,.7);--b:rgba(240,235,224,.13);--p:#8b5cf6;--pm:#a78bfa;--l:#bde045;--ol:#bde045}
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
/* audit fixes */
html{font-size:max(clamp(.8rem,.944rem - .18vw,.9rem),calc(.4786rem + .3214vw))}
.wa-float{background:#0e7c3f;box-shadow:0 10px 30px rgba(14,124,63,.35);width:56px;padding:0;justify-content:center;gap:0;transition:opacity .25s,transform .25s}
.wa-float .wa-label{display:none}.wa-float.wa-open{width:auto;padding:0 20px 0 16px;gap:10px}.wa-float.wa-open .wa-label{display:inline}.wa-float.wa-hide{opacity:0;pointer-events:none;transform:translateY(12px)}
@media (max-width:640px){.wa-float.wa-open{width:56px;padding:0;gap:0}.wa-float.wa-open .wa-label{display:none}}
.tt-btn{width:3rem;height:3rem}.hamburger{width:3.5rem;height:3.5rem;align-items:center;justify-content:center;padding:0}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap}.crumbs a,.row a,.sf-grid a{display:inline-block;padding:8px 0}.sf-bottom a{display:inline-block;padding:8px 4px}.links a{padding:11px 16px}
a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,summary:focus-visible{outline:3px solid var(--pm);outline-offset:3px;border-radius:6px}
th.num{white-space:normal}
@media (max-width:560px){table{font-size:.84rem}th,td{padding:10px}td:first-child{width:56%}}
.sf-col summary{list-style:none;cursor:default;pointer-events:none}.sf-col summary::-webkit-details-marker{display:none}
@media (max-width:640px){.sf-col summary{cursor:pointer;pointer-events:auto;display:flex;justify-content:space-between;align-items:center;padding:6px 0}.sf-col summary::after{content:'+';font-size:1rem;color:var(--pm)}.sf-col[open] summary::after{content:'\\2212'}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.001ms!important;animation-iteration-count:1!important;transition-duration:.001ms!important;scroll-behavior:auto!important}}
.site-foot{padding:2.25rem clamp(1.25rem,4vw,3rem) 4.5rem}
.sf-grid{gap:1.5rem 2rem}@media (min-width:56.3em){.sf-grid{grid-template-columns:1.6fr 1fr 1fr}}.sf-grid h3{margin-bottom:.5rem}.sf-grid ul{gap:0}.sf-grid a{padding:.2rem 0;line-height:1.35}
.sf-brand p{margin-top:.5rem}.sf-social{margin-top:.6rem!important}.sf-bottom{margin-top:1.5rem;padding-top:.9rem}
@media (min-width:56.3em){.sf-col ul{display:block;columns:2;column-gap:1.5rem}.sf-col li{break-inside:avoid}}
.sf-grid,.sf-bottom{max-width:90rem}.sf-brand .logo{display:flex;align-items:center;gap:.6rem}.sf-brand .logo img{flex:none}
@media (min-width:72em){.sf-grid{grid-template-columns:1fr auto auto;justify-content:stretch;column-gap:7rem}.sf-grid a{white-space:nowrap}}
.sf-bottom{display:grid;gap:.1rem;justify-content:start}.sf-bottom a{padding:.3rem 0;margin:0}
/* footer v3 */
.site-foot{padding:3rem clamp(1.25rem,4vw,3rem) 5rem}
.sf-wrap{max-width:75rem;margin:0 auto;text-align:left}
.sf-top{display:grid;grid-template-columns:1.7fr 1fr 1.1fr 1.2fr;gap:2.5rem}
.sf-top h3{margin:0 0 .9rem;font:700 .9375rem 'Space Mono',monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--purple-text,var(--pm))}
.sf-top ul{list-style:none;margin:0;padding:0;display:grid;gap:.1rem}
.sf-top ul a{display:inline-block;padding:.3rem 0;font-size:.9375rem;line-height:1.5;color:var(--fg);text-decoration:none}
.sf-top ul a:hover{color:var(--purple-text,var(--pm));text-decoration:underline}
.sf-contact li{padding:.3rem 0;font-size:.9375rem;line-height:1.5;color:var(--fg-dim,var(--fd))}
.sf-top .sf-contact a{color:var(--purple-text,var(--pm))}
.sf-tag{max-width:22rem;margin:.9rem 0 1rem;font-size:.9375rem;line-height:1.6;color:var(--fg-dim,var(--fd))}
.sf-social{display:flex;gap:.6rem;margin:0}
.sf-base{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:.4rem 2rem;margin-top:2.5rem;padding-top:1.1rem;border-top:1px solid var(--border-dim,var(--bd2));font-size:.9375rem;color:var(--fg-dim,var(--fd))}
.sf-base p{margin:0}
.sf-legal{display:flex;gap:1.5rem}.sf-legal a{color:inherit;padding:.3rem 0;text-decoration:underline}
.sf-note{margin:.5rem 0 0;font-size:.9375rem;line-height:1.5;color:var(--fg-dim,var(--fd))}
@media (max-width:56em){.sf-top{grid-template-columns:1fr 1fr}.sf-brand{grid-column:1/-1}}
@media (max-width:30em){.sf-top{gap:2rem 1.25rem}.sf-top>:last-child{grid-column:1/-1}}
@media (max-width:30em){.sf-note,.sf-base{padding-right:3.5rem}}
html[data-theme=dark] ol.rep li>span{color:#c4b5fd}
html[data-theme=dark] .sub .row a.go{background:#7c3aed;color:#fff}
/* subject cards and stat strip */
.meta{margin:0!important;display:grid!important;grid-template-columns:auto auto minmax(0,1fr);padding:.8rem 0!important;border-block:1px solid var(--bd2)!important;font:400 .9375rem/1.3 Inter,sans-serif!important;letter-spacing:0!important;text-transform:none!important;color:var(--fd)!important}
.meta span{display:flex!important;flex-direction:column;gap:.15rem;padding:0 .6rem;border-left:1px solid var(--bd2);white-space:nowrap}
.meta span:first-child{padding-left:0;border-left:0}
.sub .meta span:last-child b{font-size:1rem}
.meta b{font:700 1.1rem/1.1 Inter,sans-serif!important;letter-spacing:-.02em;color:var(--fg)!important}
.sub{display:flex;flex-direction:column;gap:1rem;padding:1.5rem 1.4rem 1.4rem!important}
.sub h3{margin:0!important;font:800 clamp(1.25rem,1.9vw,1.5rem)/1.15 Inter,sans-serif!important;letter-spacing:-.02em;text-wrap:balance}
.sub h3 span{display:block;margin-top:.35rem;font:500 .9375rem Inter,sans-serif;letter-spacing:0;color:var(--fd)}
.sub details{margin:0;padding:.15rem 0}.sub summary{cursor:pointer;font-weight:600;font-size:.9375rem;padding:.2rem 0}
.sub .row{margin-top:auto!important;padding-top:.3rem;display:flex;flex-wrap:wrap;gap:.6rem 1.2rem;align-items:center}
.sub .row a.go{display:inline-flex;padding:.7rem 1.3rem;border-radius:2rem;background:var(--pm);color:#fff;text-decoration:none;font-weight:600}
html[data-theme=dark] .sub .row a.go{background:#7c3aed;color:#fff}
.sub .row a.go:hover{filter:brightness(1.12)}
.sub .row a:not(.go){color:var(--pm);font-weight:600}
@media print{.site-nav,.mobile-menu,.site-foot{display:none}}
'''

HEADJS = '<script>try{document.documentElement.setAttribute("data-theme",localStorage.getItem("classconnect-theme")==="dark"?"dark":"light")}catch(e){}</script>'
TOGGLE = '<div class="theme-toggle" id="tt" role="group" aria-label="Colour theme"><button type="button" class="tt-btn" data-t="dark" aria-label="Dark mode" aria-pressed="false"><svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button><button type="button" class="tt-btn" data-t="light" aria-label="Light mode" aria-pressed="false"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="5"/><path d="M12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4"/></svg></button></div>'
SCRIPT = r'''<script>(function(){var p=location.pathname.replace(/\/+$/,'')||'/',seen=[];try{seen=JSON.parse(sessionStorage.getItem('cc-hit')||'[]')}catch(e){}var first=seen.indexOf(p)<0;function show(t){var el=document.getElementById('vc');if(el&&typeof t==='number'){el.textContent=' \u00b7 '+t.toLocaleString('en-IN')+' views';el.hidden=false}}if(first){seen.push(p);try{sessionStorage.setItem('cc-hit',JSON.stringify(seen))}catch(e){}}fetch(first?'/api/hit':'/api/views',first?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({path:p}),keepalive:true}:undefined).then(function(r){return r.json()}).then(function(d){if(d&&d.ok)show(d.total)}).catch(function(){})})();</script><script>(function(){var w=document.querySelector('.wa-float'),mq=window.matchMedia('(max-width:640px)'),fo=function(){var d=document.querySelectorAll('details.sf-col[data-fold]');for(var i=0;i<d.length;i++)d[i].open=!mq.matches},sc=function(){if(!w)return;var f=document.querySelector('footer.site-foot'),near=f&&f.getBoundingClientRect().top<innerHeight-60;w.classList.toggle('wa-hide',!!near);w.classList.toggle('wa-open',!near&&scrollY>700)};document.addEventListener('DOMContentLoaded',fo);fo();if(mq.addEventListener)mq.addEventListener('change',fo);addEventListener('scroll',sc,{passive:true});sc()})();</script><script>(function(){var t=document.getElementById('tt');if(t){var sync=function(v){var bs=t.querySelectorAll('.tt-btn');for(var i=0;i<bs.length;i++)bs[i].setAttribute('aria-pressed',String(bs[i].getAttribute('data-t')===v))};var set=function(v){sync(v);document.documentElement.setAttribute('data-theme',v);try{localStorage.setItem('classconnect-theme',v)}catch(e){}};t.addEventListener('click',function(e){var b=e.target.closest('.tt-btn');set(b?b.getAttribute('data-t'):(document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark'))});sync(document.documentElement.getAttribute('data-theme')==='dark'?'dark':'light')}})();</script><script>(function(){var b=document.getElementById('hb'),m=document.getElementById('mm'),x=document.getElementById('mmx');if(!b||!m)return;m.setAttribute('aria-hidden','true');function set(o){m.classList.toggle('open',o);b.classList.toggle('active',o);b.setAttribute('aria-expanded',o?'true':'false');b.setAttribute('aria-label',o?'Close menu':'Open menu');m.setAttribute('aria-hidden',o?'false':'true');document.body.style.overflow=o?'hidden':'';if(o){if(x)x.focus()}else{b.focus()}}b.addEventListener('click',function(){set(!m.classList.contains('open'))});if(x)x.addEventListener('click',function(){set(false)});m.addEventListener('click',function(e){if(e.target.closest('a'))set(false)});document.addEventListener('keydown',function(e){if(!m.classList.contains('open'))return;if(e.key==='Escape'){set(false)}else if(e.key==='Tab'){var f=m.querySelectorAll('a,button'),a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}})})();</script>'''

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
  <div class="nav-cta"><a class="btn-main" href="{DEMO}">Request Demo →</a>{TOGGLE}<button class="hamburger" id="hb" aria-label="Open menu" aria-expanded="false" aria-controls="mm" type="button"><span></span><span></span><span></span></button></div>
</header>
<div class="mobile-menu" id="mm" aria-label="Menu"><button type="button" class="mm-close" id="mmx" aria-label="Close menu">&#10005;</button>{menu}<a class="btn-main" href="{DEMO}">Request Demo →</a></div>
{SCRIPT}
<!--/site:header-->'''

WA = '<a class="wa-float" href="https://wa.me/919324633166?text=Hi%20ClassConnect%2C%20I%27d%20like%20a%20demo%20for%20my%20coaching%20class." target="_blank" rel="noopener noreferrer" aria-label="Chat with ClassConnect on WhatsApp"><svg width="28" height="28" viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3C9 3 3.4 8.6 3.4 15.5c0 2.4.7 4.7 1.9 6.6L3 29l7.1-1.9c1.9 1 4 1.6 6.2 1.6 7 0 12.6-5.6 12.6-12.5S23 3 16 3zm0 22.9c-2 0-3.9-.6-5.5-1.6l-.4-.2-4.2 1.1 1.1-4.1-.3-.4a10.3 10.3 0 0 1-1.6-5.5C5.1 9.7 10 5 16 5s10.9 4.700 10.900 10.500S22 25.900 16 25.900zm5.600-7.700c-.3-.2-1.800-.9-2.100-1-.3-.1-.5-.2-.7.200-.2.300-.8 1-1 1.200-.2.200-.4.200-.7.100-.3-.2-1.300-.5-2.400-1.500-.9-.8-1.500-1.800-1.700-2.100-.2-.3 0-.5.100-.6.100-.1.300-.4.500-.5.200-.2.200-.3.300-.5.100-.2.100-.4 0-.5-.1-.2-.7-1.700-1-2.300-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.5.100-.8.400-.3.300-1 1-1 2.500s1.100 2.900 1.200 3.100c.2.200 2.100 3.300 5.200 4.500 3.100 1.200 3.100.8 3.600.8.600-.1 1.800-.7 2-1.400.3-.7.300-1.300.2-1.400-.1-.2-.3-.3-.6-.4z"/></svg><span class="wa-label">Chat on WhatsApp</span></a>'

def og_block(title, desc, url, img, alt, kind='website'):
    e = lambda x: x.replace('&', '&amp;').replace('"', '&quot;')
    S_ = 'https://classconnect.madebygrads.me'
    return (f'<meta property="og:type" content="{kind}"><meta property="og:site_name" content="ClassConnect"><meta property="og:locale" content="en_IN">'
            f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{S_}{url}">'
            f'<meta property="og:image" content="{S_}{img}"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(alt)}">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{S_}{img}"><meta name="twitter:image:alt" content="{e(alt)}">'
            f'<meta name="theme-color" content="#5d3a9b">')

FREE = [('/solutions', 'All solutions'), ('/10th-maharashtra-board-pyq-book', 'Class 10 PYQ Book'), ('/12th-science-maharashtra-board-pyq-book', 'Class 12 Science PYQ Book'), ('/12th-commerce-maharashtra-board-pyq-book', 'Class 12 Commerce PYQ Book'), ('/12th-arts-maharashtra-board-pyq-book', 'Class 12 Arts PYQ Book'), ('https://tuitionhub.vercel.app/', 'Tuition Hub, Marol')]

def footer():
    lst = lambda title, items: f'<div role="group" aria-label="{title}"><h3>{title}</h3><ul>' + ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in items) + '</ul></div>'
    return f'''<!--site:footer-->
<footer class="site-foot">
  <h2 class="sr-only">Site links</h2>
  <div class="sf-wrap">
    <div class="sf-top">
      <div class="sf-brand">{_logo()}<p class="sf-tag">Software for coaching and tuition classes, and free Maharashtra Board question banks for Class 10 and Class 12 (Science, Commerce, Arts). Built in Mumbai.</p><p class="sf-social"><a href="https://www.instagram.com/classconnects/" aria-label="Instagram @classconnects" title="Instagram @classconnects" rel="me noopener" target="_blank"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg></a><a href="https://www.youtube.com/@classconnects" aria-label="YouTube @classconnects" title="YouTube @classconnects" rel="me noopener" target="_blank"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2C.5 9.1.5 12 .5 12s0 2.9.5 4.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1c.5-1.9.5-4.8.5-4.8s0-2.9-.5-4.8zM9.75 15.3V8.7L15.5 12l-5.75 3.3z"/></svg></a><a href="https://wa.me/919324633166" aria-label="WhatsApp ClassConnect" title="WhatsApp ClassConnect" rel="noopener" target="_blank"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.15-1.7-.85-2-.95-.25-.1-.45-.15-.65.15s-.75.95-.9 1.15c-.15.2-.35.2-.65.05a8 8 0 0 1-2.35-1.45 8.8 8.8 0 0 1-1.6-2c-.15-.3 0-.45.13-.6l.45-.5c.15-.15.2-.3.3-.5s.05-.35 0-.5c-.07-.15-.65-1.6-.9-2.15-.25-.55-.5-.5-.65-.5h-.55c-.2 0-.5.07-.75.35s-1 1-1 2.4 1.05 2.8 1.2 3c.15.2 2.05 3.15 5 4.4.7.3 1.25.5 1.65.6.7.2 1.35.2 1.85.1.55-.1 1.7-.7 1.95-1.35s.25-1.25.15-1.35c-.05-.1-.25-.2-.55-.35zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/></svg></a><a href="mailto:classconnectsupport@gmail.com" aria-label="Email ClassConnect" title="Email ClassConnect"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="m3 7 9 6.5L21 7"/></svg></a></p></div>
      {lst('Software', [('/coaching-class-management-software', 'Coaching software'), ('/#features', 'Features'), ('/#how', 'How it works'), ('/#platform', 'Portals'), ('/#faq', 'FAQ'), (DEMO, 'Request a demo')])}
      {lst('Free resources', FREE)}
      <div><h3>Contact</h3><ul class="sf-contact"><li>WhatsApp or call <a href="tel:+919324633166">9324633166</a></li><li><a href="mailto:classconnectsupport@gmail.com">classconnectsupport@gmail.com</a></li><li>Andheri East, Mumbai</li></ul></div>
    </div>
    <div class="sf-base"><p>© <span class="yr">2026</span> ClassConnect · 🏆 Best Mini Project, VPPCOE 2025–26<span id="vc" class="vc" hidden></span></p><p class="sf-legal"><a href="/privacy">Privacy</a><a href="/terms">Terms</a></p></div>
    <p class="sf-note">Independent study aids, not endorsed by the Maharashtra State Board of Secondary and Higher Secondary Education.</p>
  </div>
</footer>
{WA}
<script>document.querySelectorAll(".yr").forEach(function(e){{e.textContent=new Date().getFullYear()}})</script>
<!--/site:footer-->'''

def here_of(rel):
    rel = rel.replace('\\', '/')
    if rel == 'index.html': return '/10th-maharashtra-board-pyq-book'
    if rel == 'software.html': return '/coaching-class-management-software'
    if rel == '12th/index.html': return '/12th-science-maharashtra-board-pyq-book'
    return ''

def _floor(m):
    v = float('0.' + m.group(2))
    return m.group(1) + '.9375rem' if v < 0.9375 else m.group(0)

_PX = re.compile(r'(?<![\w.#\-])(-?\d*\.?\d+)px')
def _fmt(x):
    t = ('%.4f' % x).rstrip('0').rstrip('.'); return t or '0'
def _rem(m):
    v = float(m.group(1)); return m.group(0) if abs(v) <= 3 else _fmt(v / 16) + 'rem'
def to_rem(css):
    # breakpoints in em (1em = 16px in media queries), everything else in rem; hairlines up to 3px stay px
    css = re.sub(r'@media[^{]*', lambda m: re.sub(r'(-?\d*\.?\d+)px', lambda x: _fmt(float(x.group(1)) / 16) + 'em', m.group(0)), css)
    return _PX.sub(_rem, css)

def polish(s):
    s = re.sub(r'<style>.*?</style>', lambda m: to_rem(m.group(0)), s, flags=re.S)
    s = re.sub(r'style="[^"]*"', lambda m: to_rem(m.group(0)), s)
    # 12px text floor inside the page's own <style> blocks
    s = re.sub(r'<style>.*?</style>', lambda m: re.sub(r'((?:^|[\s;{])font(?:-size)?:[^;{}\n]*?\s?)\.(\d+)rem', _floor, m.group(0), flags=re.M), s, flags=re.S)
    # long "Quick answer" paragraph: keep the facts, point to the table for section names
    def qa(m):
        body = m.group(1)
        head = re.split(r'\. The highest weightage', body)[0]
        if head == body: return m.group(0)
        secs = re.findall(r'section (\d+)', body)
        tail = ('The highest weightage is in sections ' + ', '.join(secs[:-1]) + (' and ' if len(secs) > 1 else '') + secs[-1] + ' (see the table below). ') if secs else ''
        free = re.search(r'(It is free to download[^<]*)', body)
        return '<p><strong>Quick answer:</strong> ' + head.strip() + '. ' + tail + (free.group(1) if free else '') + '</p>'
    s = re.sub(r'<p><strong>Quick answer:</strong>(.*?)</p>', lambda m: qa(m) if re.search(r'[\u0900-\u097F]', m.group(1)) else m.group(0), s, flags=re.S)
    # label the client block so it reads as a separate business
    s = s.replace('<h3>Class 10 tuition in Marol, Andheri East</h3>', '<h3>From our first client, Tuition Hub: Class 10 tuition in Marol</h3>')
    return s

def patch_page(path, rel):
    raw = open(path, encoding='utf-8').read(); crlf = '\r\n' in raw; s = raw.replace('\r\n', '\n')
    # 1. css: drop the old pill/footer rules, add the new chrome once
    s = re.sub(r'^header\.top\{[^\n]*\n|^\.pill[^\n]*\n|^@media\(max-width:560px\)\{header\.top[^\n]*\n|^footer \.fl[^\n]*\n|^footer\{background:[^\n]*\n', '', s, flags=re.M)
    # drop every earlier copy of the audit block (it ends at the final print rule), then the base chrome block
    s = re.sub(r'/\* audit fixes \*/.*?@media print\{\.site-nav,\.mobile-menu,\.site-foot\{display:none\}\}\n', '', s, flags=re.S)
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
    s = polish(s)
    open(path, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)

if __name__ == '__main__':
    n = 0
    for root, _, files in os.walk(EBOOK):
        for fn in files:
            if fn.endswith('.html'):
                p = os.path.join(root, fn); patch_page(p, os.path.relpath(p, EBOOK)); n += 1
    print('patched', n, 'pages')
