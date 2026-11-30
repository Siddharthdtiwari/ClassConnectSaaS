// Writes dist/home.html: the normal app shell with the home page already rendered inside #root.
// If this fails the site still works from the plain shell, so it warns instead of breaking the build.
import { readFile, writeFile } from 'node:fs/promises'

try {
  const { render } = await import('./dist-ssr/entry-server.js')
  const shell = await readFile(new URL('./dist/index.html', import.meta.url), 'utf8')
  const marker = '<div id="root"></div>'
  if (!shell.includes(marker)) throw new Error('root element not found in dist/index.html')
  const body = render('/')
  const html = shell
    // the no-JavaScript summary would repeat the heading once the real page is in the HTML
    .replace(/\s*<noscript>[\s\S]*?<\/noscript>/, '')
    .replace(marker, () => `<div id="root">${body}</div>`)
  await writeFile(new URL('./dist/home.html', import.meta.url), html)
  console.log(`prerendered home page: ${body.length} characters`)
} catch (err) {
  console.warn('Prerender skipped:', err.message)
}
