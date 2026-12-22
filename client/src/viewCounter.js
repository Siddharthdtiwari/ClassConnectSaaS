// Anonymous view counter: one count per page per browser tab session, no cookies, nothing personal sent.
let total = null
const subs = new Set()
const seen = new Set()

const publish = (n) => { total = n; subs.forEach(fn => fn(n)) }

export function subscribeViews(fn) {
  subs.add(fn)
  if (total !== null) fn(total)
  return () => subs.delete(fn)
}

export function trackView(path) {
  if (path.startsWith('/admin')) return
  let stored = []
  try { stored = JSON.parse(sessionStorage.getItem('cc-hit') || '[]') } catch { /* ignore */ }
  const first = !seen.has(path) && !stored.includes(path)
  seen.add(path)
  const req = first
    ? fetch('/api/hit', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ path }), keepalive: true })
    : fetch('/api/views')
  if (first) { try { sessionStorage.setItem('cc-hit', JSON.stringify([...stored, path])) } catch { /* ignore */ } }
  req.then(r => r.json()).then(d => { if (d && d.ok && typeof d.total === 'number') publish(d.total) }).catch(() => {})
}
