import { useEffect, useState } from 'react'
// Floating "chat on WhatsApp" button shown on every public page (the static pages carry the same one from tools/site_chrome.py).
const NUMBER = '919324633166'
const TEXT = encodeURIComponent("Hi ClassConnect, I'd like a demo for my coaching class.")

export default function WhatsAppButton() {
  const [state, setState] = useState('')
  // Icon only at first so it never sits on top of the hero; the label opens once the visitor has scrolled,
  // and the button steps aside while the footer is on screen.
  useEffect(() => {
    const onScroll = () => {
      const foot = document.querySelector('footer.site-foot')
      const nearFoot = foot && foot.getBoundingClientRect().top < window.innerHeight - 60
      setState(nearFoot ? 'wa-hide' : window.scrollY > 700 ? 'wa-open' : '')
    }
    onScroll()
    window.addEventListener('scroll', onScroll, { passive: true })
    return () => window.removeEventListener('scroll', onScroll)
  }, [])
  return (
    <a className={`wa-float ${state}`} href={`https://wa.me/${NUMBER}?text=${TEXT}`} target="_blank" rel="noopener noreferrer" aria-label="Chat with ClassConnect on WhatsApp">
      <svg width="28" height="28" viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3C9 3 3.4 8.6 3.4 15.5c0 2.4.7 4.7 1.9 6.6L3 29l7.1-1.9c1.9 1 4 1.6 6.2 1.6 7 0 12.6-5.6 12.6-12.5S23 3 16 3zm0 22.9c-2 0-3.9-.6-5.5-1.6l-.4-.2-4.2 1.1 1.1-4.1-.3-.4a10.3 10.3 0 0 1-1.6-5.5C5.1 9.7 10 5 16 5s10.9 4.700 10.900 10.500S22 25.900 16 25.900zm5.600-7.700c-.3-.2-1.800-.9-2.100-1-.3-.1-.5-.2-.7.200-.2.300-.8 1-1 1.200-.2.200-.4.200-.7.100-.3-.2-1.300-.5-2.400-1.500-.9-.8-1.500-1.800-1.700-2.100-.2-.3 0-.5.100-.6.100-.1.300-.4.500-.5.200-.2.200-.3.300-.5.100-.2.100-.4 0-.5-.1-.2-.7-1.700-1-2.300-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.5.100-.8.400-.3.300-1 1-1 2.500s1.100 2.900 1.200 3.100c.2.200 2.100 3.300 5.200 4.500 3.100 1.200 3.100.8 3.600.8.600-.1 1.800-.7 2-1.400.3-.7.300-1.300.2-1.400-.1-.2-.3-.3-.6-.4z"/></svg>
      <span className="wa-label">Chat on WhatsApp</span>
    </a>
  )
}
