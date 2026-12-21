import { useEffect, useRef, useState } from 'react'
import { Link } from 'react-router-dom'
import { useTheme } from '../theme.jsx'

function ThemeToggle() {
  const { theme, setTheme } = useTheme()
  return (
    <div className="theme-toggle" role="group" aria-label="Colour theme">
      <button className="tt-btn" data-t="dark" type="button" onClick={() => setTheme('dark')} aria-pressed={theme === 'dark'} aria-label="Dark mode">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor">
          <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z" />
        </svg>
      </button>
      <button className="tt-btn" data-t="light" type="button" onClick={() => setTheme('light')} aria-pressed={theme === 'light'} aria-label="Light mode">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
          <circle cx="12" cy="12" r="5" />
          <line x1="12" y1="1" x2="12" y2="3" />
          <line x1="12" y1="21" x2="12" y2="23" />
          <line x1="4.22" y1="4.22" x2="5.64" y2="5.64" />
          <line x1="18.36" y1="18.36" x2="19.78" y2="19.78" />
          <line x1="1" y1="12" x2="3" y2="12" />
          <line x1="21" y1="12" x2="23" y2="12" />
          <line x1="4.22" y1="19.78" x2="5.64" y2="18.36" />
          <line x1="18.36" y1="5.64" x2="19.78" y2="4.22" />
        </svg>
      </button>
    </div>
  )
}

// Site-wide top navigation + mobile hamburger menu, the same links as the static pages (tools/site_chrome.py).
// `variant` is "landing" (home page: in-page anchors), "solutions" (every other React page) or "admin" (badge only).
export default function Nav({ variant = 'landing' }) {
  const [menuOpen, setMenuOpen] = useState(false)

  useEffect(() => {
    document.body.style.overflow = menuOpen ? 'hidden' : ''
    return () => { document.body.style.overflow = '' }
  }, [menuOpen])

  const hbRef = useRef(null)
  const menuRef = useRef(null)
  const closeRef = useRef(null)
  const wasOpen = useRef(false)

  // Escape closes, Tab stays inside the open menu, focus moves in on open and back to the button on close.
  useEffect(() => {
    if (menuOpen) closeRef.current?.focus()
    else if (wasOpen.current) hbRef.current?.focus()
    wasOpen.current = menuOpen
    if (!menuOpen) return
    const onKey = e => {
      if (e.key === 'Escape') { setMenuOpen(false); return }
      if (e.key !== 'Tab') return
      const f = menuRef.current?.querySelectorAll('a,button')
      if (!f || !f.length) return
      const first = f[0], last = f[f.length - 1]
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus() }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus() }
    }
    document.addEventListener('keydown', onKey)
    return () => document.removeEventListener('keydown', onKey)
  }, [menuOpen])

  const close = () => setMenuOpen(false)
  const anchorPrefix = variant === 'landing' ? '' : '/'
  const demoHref = `${anchorPrefix}#contact`
  const midLinks = (
    <>
      <a href={`${anchorPrefix}#features`} onClick={close}>Features</a>
      <a href="/coaching-class-management-software" onClick={close}>Software</a>
      <Link to="/solutions" onClick={close}>Solutions</Link>
      <a href="/10th-maharashtra-board-pyq-book" onClick={close}>Class 10 PYQ</a>
      <a href="/12th-science-maharashtra-board-pyq-book" onClick={close}>Class 12 PYQ</a>
    </>
  )

  return (
    <>
      <nav style={variant === 'admin' ? { position: 'relative', zIndex: 1000, borderBottom: '1px solid var(--bd)' } : undefined}>
        <Link to="/" className="logo" onClick={close}>
          <div className="logo-mark">
            <img src="/assets/logo.svg" alt="ClassConnect Logo" width="40" height="40" style={{ display: 'block' }} />
          </div>
          <div className="logo-wordmark">
            <div className="logo-name">Class<span>Connect</span></div>
          </div>
        </Link>

        <div className="nav-mid">
          {variant === 'admin'
            ? <span className="header-badge" style={{ marginLeft: '0.625rem' }}>OS / SOLUTIONS</span>
            : midLinks}
        </div>

        <div className="nav-cta">
          {variant === 'admin' ? (
            <Link to="/solutions" target="_blank" className="btn-out" style={{ padding: '0.625rem 1.25rem', fontSize: '.9375rem' }}>Launch Portal ↗</Link>
          ) : (
            <a href={demoHref} className="btn-main" style={{ padding: '0.625rem 1.25rem', fontSize: '.9375rem' }}>Request Demo →</a>
          )}
          <ThemeToggle />
          {variant !== 'admin' && (
            <button ref={hbRef} type="button" className={`hamburger${menuOpen ? ' active' : ''}`} onClick={() => setMenuOpen(o => !o)} aria-label={menuOpen ? 'Close menu' : 'Open menu'} aria-expanded={menuOpen} aria-controls="mobile-menu">
              <span></span><span></span><span></span>
            </button>
          )}
        </div>
      </nav>

      {variant !== 'admin' && (
        <div id="mobile-menu" ref={menuRef} aria-label="Menu" aria-hidden={!menuOpen} className={`mobile-menu${menuOpen ? ' open' : ''}`}>
          <button ref={closeRef} type="button" className="mm-close" aria-label="Close menu" onClick={close}>&#10005;</button>
          {midLinks}
          <a href={demoHref} className="btn-main" style={{ marginTop: '1.25rem', textAlign: 'center' }} onClick={close}>Request Demo →</a>
        </div>
      )}
    </>
  )
}
