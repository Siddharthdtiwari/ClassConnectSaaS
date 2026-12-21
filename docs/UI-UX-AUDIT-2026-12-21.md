# ClassConnect website: UI/UX audit (21 Dec 2026)

Scope: the local build of the site (everything not yet pushed). 11 page types, 3 screen sizes (phone 390, tablet 820, desktop 1440), light and dark theme = 66 page renders.
Method: automated checks in real Chrome (overflow, contrast, tap size, font size, labels, alt text, headings, console, load) plus visual review of screenshots.
Not covered: real phones, a screen reader, the live site's speed, keyboard use beyond the mobile menu. Treat those as still open.

Severity: **P0** breaks trust or use, **P1** clearly hurts users, **P2** polish.

---

## 0. What is already good (keep)
- No horizontal scrolling on any page at any size (0 of 66 renders).
- Every image has alt text; every form field and button has a name or label.
- One H1 per page (except /admin, see P1-9). No JavaScript errors anywhere; only the expected 404 on the not-found page.
- Pages load fast locally (home 0.8 s to main content, others 0.3 to 0.5 s). Home weighs about 600 KB.
- Brand look (purple, lime, outlined headlines), light and dark themes, and the new mobile menu behave consistently.
- New pieces added today (labelled forms, Privacy/Terms, footer icons, real 404) are consistent with the rest.

---

## 1. P0: fix before promoting the site

**P0-1. The WhatsApp button covers content on desktop.**
On the home hero it sits on top of the "Best Mini Project" badge and the "Scroll to explore" text. On phones it floats over the hero badge and mid-page headings. Fix: keep it, but move it clear of the hero (the badge and scroll hint to the left, or lift the button on the home page), and hide it while the footer is on screen.

**P0-2. White text on the WhatsApp green is hard to read (contrast 1.98:1; needed 4.5:1).**
"Chat on WhatsApp" is on every page. Fix: darker green (#128C4A gives about 4.6:1) or dark text on the bright green.

**P0-3. The outlined headline shows broken lines inside the letters.**
"THE PREMIUM" (home) and "THE ULTIMATE" (solutions hub) show extra strokes inside E, M, R, A where the font's letter parts overlap. It looks like a glitch on the most important line of the site. Fix: a font file with merged outlines, or draw the outline with a stroke that hides inner contours (paint-order / merged SVG text), or use a solid light weight for that word.

**P0-4. Claims that must be true.**
"1 Day or less setup", "100% fee transparency", "₹0 hidden charges", "24/7 parent visibility", "Live real-time analytics" sit in the strip right under the hero. Setup-in-a-day is confirmed by you. The others are marketing claims: keep only the ones you can stand behind, or soften ("fee records visible to parents" instead of "100% fee transparency"). No other numbers are invented on the site.

**P0-5. Tuition Hub details appear on ClassConnect pages.**
Each Class 10 subject page has a "Class 10 tuition in Marol, Andheri East" block with WhatsApp "about admission", a different phone number (099674 66955) and "Fees and timings". A visitor reading a ClassConnect study page sees a second brand and number. This is a business decision: keep it clearly labelled as "Tuition Hub, our first client", or remove it from ClassConnect pages. The Class 12 pages do not have it, so the site is inconsistent today.

---

## 2. P1: clearly hurts users

**P1-1. Text is too small and too faint.**
About 1,700 characters on the home page are 9 to 10 px (nav links, eyebrow labels, section numbers, card tags, "Scroll to explore", the badge). Desktop nav links are 10 px at 3.6:1 contrast. Fix: raise the floor to 12 px, and use a darker grey for small text (target 4.5:1).

**P1-2. Body copy contrast is below standard in several places (3.4 to 4.1:1; needed 4.5:1).**
Light mode: hero paragraph, section intros ("A unified operating system...", "Access world-class..."), card tags ("10th PYQ 2027", "Marathi", "Class 10"), "View PDF", footer descriptive text, 404 text. Dark mode: the "Connect" half of the logo, footer phone and email, eyebrow labels, section numbers, card tags (lowest 3.15:1). Fix: one darker text-dim and text-dimmer token in each theme; it fixes most of these at once.

**P1-3. Tap targets are too small on phones.**
Theme toggle buttons 32x28, hamburger 34x28, footer Privacy/Terms 13 px tall, and on static pages inline links 17 to 23 px tall ("ClassConnect", "Solutions" breadcrumbs, "Open in full book", "WhatsApp about admission", "Fees and timings"). Fix: 44x44 for the toggle and hamburger; give footer and breadcrumb links padding so each is about 40 px tall.

**P1-4. The solutions hub says something different from what is on it.**
Headline "Ultimate Solutions Hub", intro "Access world-class, verified textbook solutions instantly. Stop struggling, start mastering." But the cards are previous-year question banks. Two big buttons stack on top of the search, pushing the actual list down. Fix: honest intro ("Free Maharashtra Board PYQ books and subject PDFs"), put the two book buttons side by side, and reduce the hero height so cards show above the fold on a laptop.

**P1-5. Portal buttons still say "Get Teacher Access", "Get Student Access", "Access via student login".**
Your own QA note said there is no central login: each class gets its own portal. These buttons suggest a sign-up or login you do not have. Fix: "See how the teacher portal works", or link to the live Tuition Hub portal as the example.

**P1-6. Phone: the weightage table is cramped.**
On subject pages the first column (Devanagari section names) wraps into 5 to 6 narrow lines while number columns have space. Fix: make the first column wider, put the numbers under the name on phones, or turn rows into small cards.

**P1-7. Phone: dense "Quick answer" paragraph.**
A 10-line block with Marathi text mixed into English as the first thing after the title. Fix: split into 3 short lines (questions, papers covered, top section), and keep the Marathi text for the table.

**P1-8. Heading order skips levels on every static page.**
Pages go H2 then H4 (footer column titles are H4 with no H3 above). Screen-reader users get a confusing outline. Fix: footer titles become H3, or plain bold text.

**P1-9. /admin has no H1** and its login page has the same wording as a public page. Add an H1 ("Admin sign in") and keep it out of search (already blocked in robots).

**P1-10. No "reduce motion" support.**
There are 6 animations (scrolling ticker, floating blobs, grain, trophy sway, ring pulse, marquee) and no `prefers-reduced-motion` rule anywhere. People with motion sensitivity cannot turn them off. Fix: one block that stops or slows all of them.

**P1-11. The scrolling stats strip cuts the last item.**
On every width the strip ends mid-item ("₹0..."). Fine as a marquee, but there is no pause on hover or focus, and screen readers read it twice. Fix: pause on hover, hide the duplicate from assistive tech, and stop it under reduced motion.

**P1-12. Static pages and React pages use two different header/footer systems.**
Same look today, but any future change has to be made twice (`site_chrome.py` and the React components). Not a user problem yet, but it is how the footer bug today happened. Fix: keep the existing rule "change both" in one checklist, or move static pages to the React shell later.

---

## 3. P2: polish

1. **Card meta chips** (class, board, subject) are tiny and low contrast; show two chips, not four, and drop the repeated board name on every card.
2. **Solutions card titles repeat the chip text** ("Marathi · Class 10 PYQ 2027" under "Marathi" and "Class 10" chips). Keep one.
3. **Solutions filters**: four dropdowns with "All ..." labels and no visible label; on phones they stack with uneven widths. Add short labels and equal widths.
4. **Hero (home, desktop)**: the giant faint "PREMIUM" watermark behind the text cuts through the paragraph; lower its opacity or move it behind only the headline.
5. **Hero paragraph** is long (3 ideas). Make the first line a plain promise, move the portal explanation into its own short line.
6. **"Used by TuitionHub"** logo is the only proof. It is honest; add one real sentence from the owner when available (no invented quotes).
7. **Footer**: Instagram, YouTube, WhatsApp, email are now icons; the WhatsApp icon is a plain chat bubble, not the official mark.
8. **404 page** works and links home, solutions, books. Add a search box for lost visitors.
9. **Focus ring** is only styled on the menu buttons. Add one visible focus style to all links and buttons (the purple 3 px outline already used).
10. **Footer subject lists** are long on phones (about 40 links). Collapse them into expandable sections on small screens.
11. **Dates**: the Privacy and Terms pages say "Last updated 21 December 2026"; remember to update when edited.
12. **Page weight**: home loads 12 requests, 600 KB. Fine, but the logo and hero art could be smaller (see report item 18).
13. **Admin**: theme toggle 32x28 and no visible page title; low priority.

---

## 4. Page by page

| Page | Verdict |
|---|---|
| Home | Strong structure (hook, proof, features, portals, free resources, FAQ, contact). Fix WhatsApp overlap, outline glitch, small text, portal button wording. |
| Solutions hub | Works and filters well. Fix intro copy and the two stacked buttons. |
| Class 10 subject page | Content is excellent; phone table and dense intro need work; Tuition Hub block is a decision. |
| Class 10 / 12 Science / 12 Commerce book pages | Consistent. Small links in the cards are short tap targets on phones. |
| Class 12 Arts subject page | Same template as above, same fixes. |
| Software page | Clear. New form is good. Breadcrumb and card links are small on phones. |
| Privacy | Readable, good length. Needs owner/lawyer review. |
| 404 | Good. |
| Admin | Functional. Add H1; small toggle. |

## 5. What to do first
1. Contrast tokens (P1-2, P0-2): one CSS change, fixes the most pages.
2. WhatsApp button placement (P0-1).
3. Outline headline glitch (P0-3).
4. Tap target sizes and small text floor (P1-1, P1-3).
5. Reduced-motion block (P1-10).
6. Copy fixes: solutions intro, portal buttons, claims (P0-4, P1-4, P1-5).
7. Decide on the Tuition Hub block (P0-5).

---

## 6. Status after the fixes (re-tested the same 66 renders)

Fixed and re-tested: WhatsApp button (colour, placement, steps aside at footer), outline headlines (no inner lines), background words fit their sections, claims strip reworded, text floor (about 12px), contrast tokens (light and dark), tap targets, heading order, admin H1, reduced motion, marquee pause, visible focus, solid header, solutions hub copy and layout, labelled filters, fewer card chips, portal buttons, phone weightage table, shorter "Quick answer", Tuition Hub block labelled as the first client, compact footer that folds on phones, rem/em units with a fluid root size.

Result: 0 pages with sideways scroll, 0 text under 12px, 0 heading-order skips, 0 JavaScript errors. Remaining contrast notes are decorative (giant faint numbers and background words).

Not done here (needs your decision or a separate change): wrong Class 6 Science PDF in Drive, PYQ data questions (report item 14), JavaScript bundle splitting and image weight (item 18), security headers such as CSP (item 19), extra SEO landing pages (item 20), Tuition Hub's own repo items, real-device and screen-reader testing.
