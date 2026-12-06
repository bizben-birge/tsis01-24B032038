---
id: 2
date: 2026-12-06
tool: Bolt (bolt.new), Bolt Agent "Standard" mode, project sb1-ctfwofxa
model: not shown in the Bolt interface
stage: implementation
---
## Prompt summary

The first version of the site. I gave Bolt the requirements, the file map, the grader markers, the design direction and only my true facts, and asked for plain HTML/CSS/JS without a build step.

## Exact prompt

Also saved as docs/evidence/initial_prompt.txt.

```
Build my personal website (university assignment). Use ONLY plain HTML, CSS and vanilla JavaScript. No React, no Tailwind, no npm packages, no build step, no external fonts or CDNs. The files must work when I upload them as they are to static hosting (InfinityFree htdocs). Put everything in a folder named site/.

Files:
site/index.html (Home: sections intro, plans)
site/education.html (sections education, subjects)
site/activities.html (sections activities, projects)
site/contact.html (sections contact, privacy)
site/404.html (page not found, link to home)
site/css/style.css (mobile first, CSS variables)
site/js/i18n.js (ALL texts in kk, ru, en in one object)
site/js/app.js (language switch, mobile menu, contact form)
site/img/monogram.svg (simple "DS" monogram, no photos)

Languages: Kazakh (kk), Russian (ru), English (en). Every visible text, nav label, button, form label, form error, page <title> and meta description must exist in all 3 languages in i18n.js. HTML elements use data-i18n="key". Default language en (English text also written in the HTML).
Language switching:
- 3 buttons on EVERY page in the header, outside the mobile menu: <button data-testid="lang-kk">KK</button>, data-testid="lang-ru" (RU), data-testid="lang-en" (EN). Use aria-pressed for the active one.
- On click: replace texts, set <html lang> to kk / ru / en, update title and meta description, save to localStorage key "lang".
- On page load read ?lang= first, then localStorage, then en. So the language stays when I open another page.
Markup rules (an automated grader checks them):
- Each content block is <section data-section="NAME"> with NAME = intro, education, subjects, activities, projects, plans, contact, privacy.
- Mobile menu button has data-testid="menu" and aria-expanded.
- <meta charset="utf-8">, viewport meta, meaningful title on every page.
- Every image has alt text. No horizontal scrolling at 375 px width.
- Semantic HTML: header, nav, main, footer, one h1 per page, skip link, visible keyboard focus, aria-current on the active nav link, good contrast.

Design: clean and calm, like a simple academic personal site (inspired by karpathy.ai and mihaileric.com: restrained, lots of white space, clear links). Light background, one accent color (deep teal), cards for sections, two columns on desktop, one column on mobile. Small CSS fade-in animation that respects prefers-reduced-motion.

Content (true facts only, do not add anything else, do not invent awards, numbers, skills or quotes):
- Name: Dias Sulubekov. 3rd year student of Information Systems at Kazakh-British Technical University (KBTU), School of Information Technology and Engineering, Almaty, since 2024.
- Previous school: Secondary School No. 40, Boraldai, Almaty region. Graduated in 2024.
- Subjects, fall 2026 learning portfolio (short honest descriptions): Software Engineering (AI-driven practices: requirements, Git, issues, code review, tests); Basics of Information Systems (weekly labs on information systems for a business case); Cyber Security Fundamentals (Cisco NetAcad labs on a Linux virtual machine); Unity Game Engine (3D game development, group project); Computer Architecture; Differential Equations.
- Hobby: robotics. Extracurricular: robotics, building and programming robots. Achievements: took part in school olympiads in robotics and informatics (do not write places or medals).
- Projects: Smart Campus Room Availability Checker (course project, React + TypeScript, automated tests, link https://github.com/bizben-birge/ai-driven-software-engineering); this personal website (link https://github.com/bizben-birge/tsis01-24B032038); Unity 3D delivery parkour game (group course project, I worked on levels, obstacles and settings, no link).
- Plans: master's degree after my bachelor's; career goal: software engineer at Google.
- Contact: study email d_sulubekov@kbtu.kz (mailto link), GitHub https://github.com/bizben-birge. Contact form with name and message fields: validate empty fields and show errors in the current language, then open a mailto: link to my email with the message. No server, no PHP.
- Privacy section: the site shows only study information; no phone, address, grades or photos; it stores only the chosen language in localStorage; no cookies, no tracking.
Do NOT show my phone, address, student ID, grades or any placeholder like "Lorem ipsum" or "+7 ...".
External links open in a new tab with rel="noopener noreferrer".

For the preview, add a minimal package.json that serves site/ with a static server, but the site itself must not depend on it.
```

## Complete response

Copied from the Bolt chat. The collapsed blocks "N actions taken" are file writes; the files are saved in docs/evidence/first_output/.

```
Thoughts

I'll build your static multilingual site exactly as specified: plain HTML/CSS/JS in site/, all texts in three languages, no dependencies. (No database is needed here since the site must work as plain files on static hosting — the language choice is stored in the browser's localStorage, as you asked.)

First, the two JavaScript files and the stylesheet.

[4 actions taken]

Now the four pages plus the 404 page.

[5 actions taken]

Now I'll wire up the title/meta description switching in the language script and tag each page, then add the preview package.json.

[8 actions taken]

Now a quick sanity check of the language switching logic in Node.

[2 commands executed]

The checks flagged one real issue: the three subpages had no <h1>. I'll make each page's first section heading the page title, with a style that keeps the calm look.

[6 actions taken]

Your site is ready in the site/ folder — five pages, one stylesheet, two scripts, and a small "DS" monogram badge, all in plain HTML, CSS, and JavaScript with no libraries, fonts, or CDNs. It will work as-is when you upload the contents of site/ to your hosting's htdocs folder.

What you get:

Pages: Home (intro + plans), Education (education + subjects), Activities (activities + projects), Contact (contact + privacy), and a 404 page with a link home. Each content block is marked with a section name and styled as a calm card layout — one column on phones, two on desktop, with a subtle fade-in that switches off for visitors who prefer reduced motion.
Languages: everything (including page titles, search descriptions, nav labels, and form errors) exists in Kazakh, Russian, and English. The KK / RU / EN buttons sit in the header on every page, the chosen language is remembered in the browser, and an address like ?lang=kk forces Kazakh. Default is English, which is also what's written in the HTML.
Contact form: if you submit it with an empty name or message, the error appears in the current language; when filled, it opens the visitor's email program addressed to your study email. Nothing is sent from the server — no PHP needed.
Accessibility and grading details: skip link, keyboard focus outline, one main heading per page, the current page highlighted in the menu, alt text on the monogram image, and no horizontal scrolling at phone width. External GitHub links open in a new tab safely.

For previewing on your computer, the small package.json at the project root runs a static server for the site/ folder — the site itself never uses it, so you can ignore or delete it before uploading.
```

## Output used

- All files of site/ became src/ (commit "Add first version of the website from Bolt into src/").
- The language switch logic, the menu, the form validation and the CSS were kept.

## Problems found

- False claim: "In my free time I do robotics and build small web and game projects." I never said this (fixed in exchange 4).
- Kazakh texts: surname written in two ways (Сұлұбеков / Сұлұбековтің), grammar "3-курстумын", "қатысқан" without a subject.
- Computer Architecture and Differential Equations had no description, so AC-05 was not met.
- Unused Vite template files in the project root (index.html, main.js, counter.js, style.css, javascript.svg, public/vite.svg).
- Footer not at the bottom on short desktop pages.
- 404.html used relative links, which break on deep wrong URLs.

## Changes made

- Fixes for the content and layout problems: exchange 4. Clean-up and hosting files: exchange 5.

## Verification sources

- My own reading of every text in three languages (node script printed all keys side by side).
- tools/browser_check.py at 375 px and 1280 px: html lang changed, no horizontal scroll, menu opened, form errors shown.
- tools/check_site.py: 7/7 PASS.
