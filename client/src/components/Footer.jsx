import { useEffect, useState } from 'react'
import { subscribeViews } from '../viewCounter.js'
// The site-wide footer. Static pages use the same links (tools/site_chrome.py): keep both in step.
const DEMO = '/coaching-class-management-software#demo'

function Col({ title, items }) {
  return (
    <div role="group" aria-label={title}>
      <h3>{title}</h3>
      <ul>{items.map(([href, label]) => <li key={href}><a href={href}>{label}</a></li>)}</ul>
    </div>
  )
}

export default function Footer() {
  const [views, setViews] = useState(null)
  useEffect(() => subscribeViews(setViews), [])
  return (
    <footer className="site-foot">
      <h2 className="sr-only">Site links</h2>
      <div className="sf-wrap">
        <div className="sf-top">
          <div className="sf-brand">
            <a className="logo" href="/">
              <img src="/assets/logo.svg" alt="" width="40" height="40" style={{ display: 'block' }} />
              <span className="logo-name">Class<span>Connect</span></span>
            </a>
            <p className="sf-tag">Software for coaching and tuition classes, and free Maharashtra Board question banks for Class 10 and Class 12 (Science, Commerce, Arts). Built in Mumbai.</p>
            <p className="sf-social"><a href="https://www.instagram.com/classconnects/" aria-label="Instagram @classconnects" title="Instagram @classconnects" rel="me noopener" target="_blank"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg></a><a href="https://www.youtube.com/@classconnects" aria-label="YouTube @classconnects" title="YouTube @classconnects" rel="me noopener" target="_blank"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2C.5 9.1.5 12 .5 12s0 2.9.5 4.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1c.5-1.9.5-4.8.5-4.8s0-2.9-.5-4.8zM9.75 15.3V8.7L15.5 12l-5.75 3.3z"/></svg></a><a href="https://wa.me/919324633166" aria-label="WhatsApp ClassConnect" title="WhatsApp ClassConnect" rel="noopener" target="_blank"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.15-1.7-.85-2-.95-.25-.1-.45-.15-.65.15s-.75.95-.9 1.15c-.15.2-.35.2-.65.05a8 8 0 0 1-2.35-1.45 8.8 8.8 0 0 1-1.6-2c-.15-.3 0-.45.13-.6l.45-.5c.15-.15.2-.3.3-.5s.05-.35 0-.5c-.07-.15-.65-1.6-.9-2.15-.25-.55-.5-.5-.65-.5h-.55c-.2 0-.5.07-.75.35s-1 1-1 2.4 1.05 2.8 1.2 3c.15.2 2.05 3.15 5 4.4.7.3 1.25.5 1.65.6.7.2 1.35.2 1.85.1.55-.1 1.7-.7 1.95-1.35s.25-1.25.15-1.35c-.05-.1-.25-.2-.55-.35zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/></svg></a><a href="mailto:classconnectsupport@gmail.com" aria-label="Email ClassConnect" title="Email ClassConnect"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="m3 7 9 6.5L21 7"/></svg></a></p>
          </div>
          <Col title="Software" items={[['/coaching-class-management-software', 'Coaching software'], ['/#features', 'Features'], ['/#how', 'How it works'], ['/#platform', 'Portals'], ['/#faq', 'FAQ'], [DEMO, 'Request a demo']]} />
          <Col title="Free resources" items={[['/solutions', 'All solutions'], ['/10th-maharashtra-board-pyq-book', 'Class 10 PYQ Book'], ['/12th-science-maharashtra-board-pyq-book', 'Class 12 Science PYQ Book'], ['/12th-commerce-maharashtra-board-pyq-book', 'Class 12 Commerce PYQ Book'], ['/12th-arts-maharashtra-board-pyq-book', 'Class 12 Arts PYQ Book'], ['https://tuitionhub.vercel.app/', 'Tuition Hub, Marol']]} />
          <div>
            <h3>Contact</h3>
            <ul className="sf-contact">
              <li>WhatsApp or call <a href="tel:+919324633166">9324633166</a></li>
              <li><a href="mailto:classconnectsupport@gmail.com">classconnectsupport@gmail.com</a></li>
              <li>Andheri East, Mumbai</li>
            </ul>
          </div>
        </div>
        <div className="sf-base">
          <p>© {new Date().getFullYear()} ClassConnect · 🏆 Best Mini Project, VPPCOE 2025–26{views !== null && <span className="vc"> · {views.toLocaleString('en-IN')} views</span>}</p>
          <p className="sf-legal"><a href="/privacy">Privacy</a><a href="/terms">Terms</a></p>
        </div>
        <p className="sf-note">Independent study aids, not endorsed by the Maharashtra State Board of Secondary and Higher Secondary Education.</p>
      </div>
    </footer>
  )
}
