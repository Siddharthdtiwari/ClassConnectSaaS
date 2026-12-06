// The site-wide footer. Static pages use the same links (tools/site_chrome.py): keep both in step.
const S10 = [['marathi', 'Marathi'], ['english', 'English'], ['hindi', 'Hindi'], ['mathematics-part-i', 'Algebra'], ['mathematics-part-ii', 'Geometry'],
  ['science-and-technology-part-i', 'Science 1'], ['science-and-technology-part-ii', 'Science 2'], ['history-and-political-science', 'History'], ['geography', 'Geography']]
const S12 = [['physics', 'Physics'], ['chemistry', 'Chemistry'], ['mathematics-and-statistics', 'Maths and Statistics'], ['biology', 'Biology'], ['computer-science-paper-i', 'Computer Science I'],
  ['computer-science-paper-ii', 'Computer Science II'], ['electronics-paper-i', 'Electronics I'], ['electronics-paper-ii', 'Electronics II'], ['english', 'English'], ['hindi', 'Hindi'], ['marathi', 'Marathi']]
const DEMO = '/coaching-class-management-software#demo'

function Col({ title, items }) {
  return (
    <div>
      <h4>{title}</h4>
      <ul>{items.map(([href, label]) => <li key={href}><a href={href}>{label}</a></li>)}</ul>
    </div>
  )
}

export default function Footer() {
  return (
    <footer className="site-foot">
      <div className="sf-grid">
        <div className="sf-brand">
          <a className="logo" href="/">
            <img src="/assets/logo.svg" alt="" width="40" height="40" style={{ display: 'block' }} />
            <span className="logo-name">Class<span>Connect</span></span>
          </a>
          <p>Software for coaching and tuition classes, and free Maharashtra Board question banks for Class 10 and Class 12 Science. Built in Mumbai.</p>
          <p>WhatsApp or call <a href="tel:+918451826909">8451826909</a><br /><a href="mailto:classconnectsupport@gmail.com">classconnectsupport@gmail.com</a></p>
          <p className="sf-social"><a href="https://www.instagram.com/classconnects/" rel="me noopener" target="_blank">Instagram @classconnects</a> · <a href="https://www.youtube.com/@classconnects" rel="me noopener" target="_blank">YouTube @classconnects</a></p>
        </div>
        <Col title="Software" items={[['/coaching-class-management-software', 'Coaching software'], ['/#features', 'Features'], ['/#how', 'How it works'], ['/#platform', 'Portals'], ['/#faq', 'FAQ'], [DEMO, 'Request a demo']]} />
        <Col title="Free solutions" items={[['/solutions', 'All solutions'], ['/10th-maharashtra-board-pyq-book', 'Class 10 PYQ Book'], ['/12th-science-maharashtra-board-pyq-book', 'Class 12 Science PYQ Book'], ['https://tuitionhub.vercel.app/', 'Tuition Hub, Marol']]} />
        <Col title="Class 10 PYQ" items={S10.map(([s, n]) => [`/solutions/${s}-class-10-pyq-2027`, n])} />
        <Col title="Class 12 Science PYQ" items={S12.map(([s, n]) => [`/solutions/${s}-class-12-pyq-2027`, n])} />
      </div>
      <div className="sf-bottom">
        <span>© 2026 ClassConnect · Andheri East, Mumbai · 🏆 Best Mini Project, VPPCOE 2025–26</span>
        <span>Independent study aids, not endorsed by the Maharashtra State Board</span>
      </div>
    </footer>
  )
}
