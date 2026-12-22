import { useEffect, useRef, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import Nav from '../components/Nav.jsx'
import Footer from '../components/Footer.jsx'
import { CLASS12_PYQ } from '../data/class12.js'
import './solutions.css'

// Only allow http(s) URLs as link targets — blocks javascript:/data: etc.
function safeUrl(url) {
  if (!url || typeof url !== 'string') return ''
  try {
    const u = new URL(url, window.location.origin)
    if (u.protocol === 'http:' || u.protocol === 'https:') return u.href
  } catch { /* fall through */ }
  return ''
}

function Skeletons() {
  return Array.from({ length: 6 }, (_, i) => (
    <div className="skeleton-card" key={i}>
      <div className="skel-line" style={{ height: '1.25rem', width: '60%' }}></div>
      <div className="skel-line" style={{ height: '2.1875rem', width: '90%', marginTop: '0.625rem' }}></div>
      <div className="skel-line" style={{ height: '2.1875rem', width: '70%' }}></div>
      <div className="skel-line" style={{ height: '1.25rem', width: '40%', marginTop: '1.25rem' }}></div>
      <div style={{ display: 'flex', gap: '0.625rem', marginTop: 'auto' }}>
        <div className="skel-line" style={{ height: '2.8125rem', flex: 1 }}></div>
      </div>
    </div>
  ))
}


const BOARD = 'Maharashtra State Board'
// Class 12 subject PYQ pages (Science, Commerce, Arts) are static pages on the server, so these cards are listed from generated data.
const CLASS12_CARDS = CLASS12_PYQ.map(c => ({
  _id: `c12-${c.slug}`, slug: c.slug, href: `/solutions/${c.slug}`,
  title: `${c.subject} - Class 12 ${c.stream} PYQ 2027`, subject: c.subject, classLevel: '12', board: BOARD,
  playlist: `Class 12 ${c.stream} PYQ 2027`, chapter: `${c.questions} board questions, chapter-wise`, formatType: 'PYQ', alias: `${c.stream} hsc ${c.subject.toLowerCase().includes('math') ? 'maths math statistics' : ''}`,
}))

// Words people type that map to how a book is named: Algebra = Maths Part I, Geometry = Maths Part II.
const ALIASES = {
  algebra: 'mathematics part i', geometry: 'mathematics part ii', maths: 'mathematics', math: 'mathematics',
  sci: 'science', science1: 'science and technology part i', science2: 'science and technology part ii',
  pyq: 'pyq', std: 'class', standard: 'class', bio: 'biology', chem: 'chemistry', phy: 'physics',
}
const norm = t => String(t || '').toLowerCase().replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim()
function hay(sol) {
  return norm([sol.title, sol.subject, sol.chapter, sol.playlist, sol.board || BOARD, 'class ' + sol.classLevel, 'std ' + sol.classLevel, sol.alias].join(' '))
}
function matchesSearch(sol, search) {
  const words = norm(search).split(' ').filter(Boolean)
  if (!words.length) return true
  const h = hay(sol)
  // every typed word must match (directly, or through its alias phrase)
  const padded = ` ${h} `
  // a number must match a whole word ("6" is Class 6, not the 6 inside "467 questions"); text matches anywhere
  return words.every(w => (/^\d+$/.test(w) ? padded.includes(` ${w} `) : h.includes(w)) || (ALIASES[w] && padded.includes(` ${ALIASES[w]} `)))
}
const uniq = arr => [...new Set(arr.filter(Boolean))]
const byClassThenName = (a, b) => (parseInt(a, 10) || 0) - (parseInt(b, 10) || 0) || String(a).localeCompare(String(b))

function SolutionCard({ sol }) {
  const detailUrl = sol.slug ? `/solutions/${encodeURIComponent(sol.slug)}` : `/view_solution?id=${encodeURIComponent(sol._id)}`
  const youtubeLink = safeUrl(sol.youtubeLink)
  const label = sol.formatType === 'PYQ' ? 'Open PYQ page' : sol.formatType === 'PDF' ? 'View PDF' : sol.formatType === 'DriveLink' ? 'Open Drive' : 'Read Solution'
  return (
    <div className="solution-card">
      <div className="solution-card-glow"></div>
      <div className="sol-meta">
        {sol.playlist && <span className="sol-tag sol-tag-playlist">{sol.playlist}</span>}
        {sol.classLevel && <span className="sol-tag">Class {sol.classLevel}</span>}
        {sol.board && sol.board !== 'Maharashtra State Board' && <span className="sol-tag">{sol.board}</span>}
      </div>
      <h3 className="sol-title">{sol.title}</h3>
      <div className="sol-chapter">{sol.chapter || 'Comprehensive Solution'}</div>
      <div className="sol-actions">
        {sol.href
          ? <a href={sol.href} className="btn-sol btn-sol-main"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path><circle cx="12" cy="12" r="3"></circle></svg> {label}</a>
          : <Link to={detailUrl} className="btn-sol btn-sol-main"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path><circle cx="12" cy="12" r="3"></circle></svg> {label}</Link>}
        {youtubeLink && (
          <a href={youtubeLink} target="_blank" rel="noopener noreferrer" className="btn-sol btn-sol-yt" title="Watch Video Solution">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.5 12 3.5 12 3.5s-7.505 0-9.377.55a3.015 3.015 0 0 0-2.122 2.136C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.55 9.376.55 9.376.55s7.505 0 9.377-.55a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg>
          </a>
        )}
      </div>
    </div>
  )
}

export default function Solutions() {
  const [params, setParams] = useSearchParams()
  const [all, setAll] = useState(null) // null = loading
  const [error, setError] = useState(false)
  const query = { search: params.get('q') || '', board: params.get('board') || '', classLevel: params.get('class') || '', subject: params.get('subject') || '', playlist: params.get('playlist') || '' }

  useEffect(() => {
    document.title = 'Free Maharashtra Board PYQ Books & Textbook Solutions | ClassConnect'
    fetch('/api/solutions')
      .then(r => r.json())
      .then(d => setAll([...(d.data || []).map(x => ({ ...x, board: x.board || BOARD })), ...CLASS12_CARDS]))
      .catch(() => { setError(true); setAll([...CLASS12_CARDS]) })
  }, [])

  const items = all || []
  const filters = {
    boards: uniq(items.map(x => x.board)).sort(),
    classLevels: uniq(items.map(x => x.classLevel)).sort(byClassThenName),
    subjects: uniq(items.map(x => x.subject)).sort(),
    playlists: uniq(items.map(x => x.playlist)).sort(),
  }
  const solutions = all === null ? null : items.filter(x =>
    (!query.board || x.board === query.board) && (!query.classLevel || String(x.classLevel) === query.classLevel) &&
    (!query.subject || x.subject === query.subject) && (!query.playlist || x.playlist === query.playlist) && matchesSearch(x, query.search))

  const urlKey = { search: 'q', board: 'board', classLevel: 'class', subject: 'subject', playlist: 'playlist' }
  const setValue = (key, v) => setParams(prev => { const n = new URLSearchParams(prev); if (v) n.set(urlKey[key], v); else n.delete(urlKey[key]); return n }, { replace: true })
  const set = (key) => (e) => setValue(key, e.target.value)
  const anyFilter = Object.values(query).some(Boolean)
  const reset = () => setParams({}, { replace: true })

  return (
    <div className="page">
      <Nav variant="solutions" />

      <section className="search-hero">
        <div className="hero-glow-ring" style={{ top: '-12.5rem', opacity: 0.6 }}></div>
        <div className="hero-glow-ring" style={{ top: '12.5rem', right: '-12.5rem', left: 'auto', opacity: 0.3, width: '37.5rem', height: '37.5rem', background: 'radial-gradient(circle, rgba(16,185,129,0.15) 0%, transparent 60%)' }}></div>

        <div className="hero-kicker" style={{ marginBottom: '1.25rem', display: 'inline-flex', alignItems: 'center', gap: '0.5rem' }}>
          <span className="kicker-dot"></span>100% Free · Premium Resources
        </div>
        <h1 style={{ fontFamily: "'Unbounded',sans-serif", fontSize: 'clamp(3rem, 6vw, 5.5rem)', margin: 0, lineHeight: 1.1 }}>
          The <span className="stroke">Ultimate</span><br />
          Solutions <span className="lime">Hub.</span>
        </h1>
        <p style={{ color: 'var(--fg-dim)', maxWidth: '40rem', margin: '1.375rem auto', fontSize: '1.15rem', lineHeight: 1.7 }}>
          Free Maharashtra Board previous-year question books and subject PDFs for Class 10 and Class 12 (Science, Commerce, Arts). Pick a book, or search by subject or chapter.
        </p>

        <div className="sol-ctas">
          <a href="/10th-maharashtra-board-pyq-book" className="btn-main" style={{ padding: '0.8125rem 1.375rem', fontSize: '.9375rem', display: 'inline-block', whiteSpace: 'normal' }}>Class 10 PYQ Book →</a>
          <a href="/12th-science-maharashtra-board-pyq-book" className="btn-main" style={{ padding: '0.8125rem 1.375rem', fontSize: '.9375rem', display: 'inline-block', whiteSpace: 'normal' }}>Class 12 Science →</a>
          <a href="/12th-commerce-maharashtra-board-pyq-book" className="btn-main" style={{ padding: '0.8125rem 1.375rem', fontSize: '.9375rem', display: 'inline-block', whiteSpace: 'normal' }}>Class 12 Commerce →</a>
          <a href="/12th-arts-maharashtra-board-pyq-book" className="btn-main" style={{ padding: '0.8125rem 1.375rem', fontSize: '.9375rem', display: 'inline-block', whiteSpace: 'normal' }}>Class 12 Arts →</a>
        </div>

        <div className="search-bar-container">
          <input type="search" className="search-bar" aria-label="Search solutions by topic, chapter, subject or class" placeholder="Search by topic, chapter, or book..." value={query.search} onChange={set('search')} />
          <div className="filters">
            <label className="filter-field"><span>Board</span>
              <select className="filter-select" aria-label="Filter by board" value={query.board} onChange={set('board')}>
                <option value="">All Boards</option>
                {filters.boards.map(b => <option key={b} value={b}>{b}</option>)}
              </select>
            </label>
            <label className="filter-field"><span>Class</span>
              <select className="filter-select" aria-label="Filter by class" value={query.classLevel} onChange={set('classLevel')}>
                <option value="">All Classes</option>
                {filters.classLevels.map(c => <option key={c} value={c}>Class {c}</option>)}
              </select>
            </label>
            <label className="filter-field"><span>Subject</span>
              <select className="filter-select" aria-label="Filter by subject" value={query.subject} onChange={set('subject')}>
                <option value="">All Subjects</option>
                {filters.subjects.map(s => <option key={s} value={s}>{s}</option>)}
              </select>
            </label>
            <label className="filter-field"><span>Playlist</span>
              <select className="filter-select" aria-label="Filter by playlist" value={query.playlist} onChange={set('playlist')}>
                <option value="">All Playlists</option>
                {filters.playlists.map(p => <option key={p} value={p}>{p}</option>)}
              </select>
            </label>
            {anyFilter && <button type="button" className="filter-select" onClick={reset} style={{ cursor: 'pointer', fontWeight: 700 }}>Reset filters</button>}
          </div>
        </div>
      </section>

      <h2 className="sr-only">All resources</h2>
      {solutions !== null && !error && (
        <p className="results-count" role="status" aria-live="polite">{solutions.length} {solutions.length === 1 ? 'resource' : 'resources'}{anyFilter || query.search ? ' found' : ''}</p>
      )}
      <div className="solutions-grid">
        {error ? (
          <div className="no-results" style={{ color: 'var(--rt)', borderColor: 'var(--rt)' }}>System Error: Failed to retrieve resources.</div>
        ) : solutions === null ? (
          <Skeletons />
        ) : solutions.length === 0 ? (
          <div className="no-results">No resources found matching the specified parameters.</div>
        ) : (
          solutions.map(sol => <SolutionCard sol={sol} key={sol._id} />)
        )}
      </div>

      <div style={{ marginTop: 'auto' }}><Footer /></div>
    </div>
  )
}
