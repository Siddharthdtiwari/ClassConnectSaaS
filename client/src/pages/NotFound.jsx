import { useEffect } from 'react'
import { Link } from 'react-router-dom'
import Nav from '../components/Nav.jsx'
import Footer from '../components/Footer.jsx'

// Shown for unknown URLs (the server also answers these with HTTP 404 and noindex).
export default function NotFound({ what = 'page' }) {
  useEffect(() => {
    document.title = 'Page not found | ClassConnect'
    let m = document.querySelector('meta[name="robots"]')
    if (!m) { m = document.createElement('meta'); m.name = 'robots'; document.head.appendChild(m) }
    m.content = 'noindex, nofollow'
  }, [])
  const link = { display: 'inline-block', margin: '0.375rem 0.625rem', padding: '0.75rem 1.375rem', borderRadius: '62.4375rem', border: '1px solid var(--bd)', color: 'var(--fg)', textDecoration: 'none', fontWeight: 600 }
  return (
    <div className="page" style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <Nav variant="solutions" />
      <main style={{ flex: 1, textAlign: 'center', padding: '7.5rem 1.5rem 5rem', maxWidth: '47.5rem', margin: '0 auto' }}>
        <p style={{ fontFamily: "'Space Mono',monospace", letterSpacing: '.14em', color: 'var(--purple-text)', margin: 0 }}>ERROR 404</p>
        <h1 style={{ fontFamily: "'Unbounded',sans-serif", fontSize: 'clamp(2rem,6vw,3.6rem)', margin: '0.875rem 0 1.125rem', lineHeight: 1.15 }}>This {what} does not exist.</h1>
        <p style={{ color: 'var(--fg-dim)', fontSize: '1.1rem', lineHeight: 1.7 }}>The link may be old or mistyped. Try one of these instead.</p>
        <div style={{ marginTop: '1.75rem' }}>
          <Link to="/" className="btn-main" style={{ ...link, background: 'var(--purple)', color: '#fff', border: 0 }}>Go to the home page</Link>
          <Link to="/solutions" style={link}>All free solutions</Link>
          <a href="/10th-maharashtra-board-pyq-book" style={link}>Class 10 PYQ book</a>
          <a href="/12th-science-maharashtra-board-pyq-book" style={link}>Class 12 PYQ book</a>
        </div>
      </main>
      <Footer />
    </div>
  )
}
