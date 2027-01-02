import { StrictMode } from 'react'
import { createRoot, hydrateRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import App from './App.jsx'
import './global.css'

const tree = (
  <StrictMode>
    <BrowserRouter>
      <App />
    </BrowserRouter>
  </StrictMode>
)
const root = document.getElementById('root')
// The home page arrives already drawn by the server: reuse it instead of throwing it away and drawing it again.
if (root.hasChildNodes()) hydrateRoot(root, tree)
else createRoot(root).render(tree)
