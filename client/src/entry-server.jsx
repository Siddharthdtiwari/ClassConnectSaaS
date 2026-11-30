// Used only at build time (see prerender.mjs) to put the page text into the HTML, so search
// engines and AI crawlers that do not run JavaScript can read it. The browser app is unchanged.
import { renderToString } from 'react-dom/server'
import { StaticRouter } from 'react-router-dom'
import App from './App.jsx'

export function render(url) {
  return renderToString(
    <StaticRouter location={url}>
      <App />
    </StaticRouter>,
  )
}
