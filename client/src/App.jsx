import { Routes, Route, useLocation } from 'react-router-dom'
import { useEffect } from 'react'
import { ThemeProvider } from './theme.jsx'
import Cursor from './components/Cursor.jsx'
import Landing from './pages/Landing.jsx'
import Solutions from './pages/Solutions.jsx'
import ViewSolution from './pages/ViewSolution.jsx'
import Admin from './pages/Admin.jsx'
import NotFound from './pages/NotFound.jsx'
import WhatsAppButton from './components/WhatsAppButton.jsx'
import { trackView } from './viewCounter.js'

// Scrolls to top on route change, but honors in-page #anchors.
function ScrollManager() {
  const { pathname, hash } = useLocation()
  useEffect(() => {
    if (hash) {
      const el = document.querySelector(hash)
      if (el) { el.scrollIntoView({ behavior: 'smooth' }); return }
    }
    window.scrollTo(0, 0)
  }, [pathname, hash])
  return null
}

export default function App() {
  const { pathname } = useLocation()
  useEffect(() => { trackView(pathname) }, [pathname])
  return (
    <ThemeProvider>
      <Cursor />
      <ScrollManager />
      {pathname !== '/admin' && <WhatsAppButton />}
      <Routes>
        <Route path="/" element={<Landing />} />
        <Route path="/solutions" element={<Solutions />} />
        <Route path="/solutions/:slug" element={<ViewSolution />} />
        <Route path="/view_solution" element={<ViewSolution />} />
        <Route path="/admin" element={<Admin />} />
        {/* Unknown paths get a real 404 page (the server also sends HTTP 404 + noindex) */}
        <Route path="*" element={<NotFound />} />
      </Routes>
    </ThemeProvider>
  )
}
