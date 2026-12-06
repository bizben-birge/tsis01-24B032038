---
id: 6
date: 2026-12-06
tool: Claude (claude.ai chat, read-only review agent with file and shell tools)
model: Claude Opus 5.5
stage: review
---
## Prompt summary

Agentic code review before launch: requirements, security, accessibility and maintainability, with the requirements, design, privacy rules and AGENTS.md as context. The agent could only read files.

## Exact prompt

```
Please do an agentic code review of my static personal website before launch. Do not edit any files, only read and report.

Context (read these first):
- Requirements and acceptance criteria: /home/claude/tsis/repo/docs/requirements.csv
- Design and decisions: /home/claude/tsis/repo/docs/03_design.md
- Content and privacy rules (what is public, private, omitted): /home/claude/tsis/repo/docs/02_content_privacy.md
- Agent rules: /home/claude/tsis/repo/AGENTS.md
- Code: /home/claude/tsis/repo/src/ (5 HTML pages, css/style.css, js/i18n.js, js/app.js, img/monogram.svg, .htaccess)
- Constraints: plain HTML/CSS/JS, hosted on InfinityFree (Apache, free plan, no PHP mail), must work over HTTPS, kk/ru/en, grader markers data-testid and data-section must not change.

Review the code against four areas: (1) requirements FR/NFR/AC, (2) security (HTTPS, input handling in the mailto form, secrets, headers, external links), (3) accessibility (WCAG basics: labels, focus, contrast, lang, alt, keyboard use of the menu), (4) maintainability (duplication, naming, dead code, comments).
For each finding give: an ID (R-01, R-02, ...), area, file and line or selector, what is wrong, why it matters, a concrete suggested fix, and your confidence (high/medium/low). Mark findings you are not sure about. Give at most 10 findings, most important first, and keep the language simple.
```

## Complete response

Code review of /home/claude/tsis/repo/src (read only, no files changed)

I read AGENTS.md, docs/requirements.csv, docs/03_design.md and docs/02_content_privacy.md, then all 5 HTML pages, css/style.css, js/app.js, js/i18n.js, img/monogram.svg and .htaccess. I also ran three read-only checks: translation key coverage, the English fallback text against the en dictionary, and WCAG contrast ratios for the CSS colours.

What is already fine (no action needed):
- i18n.js has 75 keys in each of kk, ru and en. None are missing, duplicated or unused, and every data-i18n key used in the HTML exists.
- There is no innerHTML, no inline script and no inline style. `?lang=` is checked against an allow list. The mailto parts go through encodeURIComponent, so a visitor cannot add cc or bcc.
- Every target="_blank" link has rel="noopener noreferrer". There are no http:// assets. The only http:// is the SVG xmlns namespace, which is not a download.
- Text contrast passes AA: muted text on white 6.0:1, links 8.1:1, white on accent 5.5:1, error red 6.6:1.
- All 8 data-section blocks exist, and every page has charset, viewport, a title and a skip link.

Findings (most important first):

R-01 | Privacy / requirements | src/activities.html:66 (project 2 link `https://github.com/bizben-birge/tsis01-24B032038`)
- Problem: the public site now shows your Student ID inside this link. docs/02_content_privacy.md:39 says the Student ID is "Omitted on the site".
- Why it matters: it breaks your own privacy rule (NFR-04 spirit), and a reviewer comparing the docs with the site will see it.
- Fix: pick one. (a) Rename the repo to a name without the ID and update the link. (b) Remove the link and keep the text. (c) If the course requires the ID in the repo name, change the privacy table row to say the ID appears in the repo link, and why.
- Confidence: high that it contradicts the doc. Which fix to use is your call.

R-02 | Requirements / grader markers | src/404.html:42 (`<section class="card" data-section="intro">`)
- Problem: the 404 page reuses the grader marker data-section="intro". docs/03_design.md:17 says the 404 page has none.
- Why it matters: a grader or test that looks for `[data-section=intro]` may count two blocks or check the wrong page. tools/check_site.py only checks that the marker exists, so it does not catch this.
- Fix: remove data-section from 404.html and keep class="card". This changes no marker on the 4 main pages.
- Confidence: high that it contradicts the design. Medium on how much it affects the grader.

R-03 | Accessibility (FR-09, NFR-03) | src/contact.html:60-66 and src/js/app.js:101-111
- Problem: the error messages are only shown visually. Inputs have no aria-describedby or aria-invalid, errors have no role="alert" or aria-live, and focus does not move to the first empty field.
- Why it matters: a screen reader user presses Send and nothing is announced, so it seems like nothing happened. This is WCAG 3.3.1 and 4.1.3.
- Fix: add `aria-describedby="error-name"` (and `error-message`) to the input and textarea. In app.js set `aria-invalid="true"` or `"false"` together with `hidden`, then call `.focus()` on the first invalid field. Optionally add `role="alert"` to the two error elements.
- Confidence: high.

R-04 | Accessibility (contrast, focus) | src/css/style.css:336-352 (`input, textarea` and `input:focus, textarea:focus`)
- Problem 1: the input border #d9e4e2 is only 1.3:1 against the white card, and the input fill #f6f8f8 is almost white, so the field edges are hard to see.
- Problem 2: `input:focus` replaces the global `:focus-visible` outline with --accent-soft #e4f0ee, which is 1.17:1 on white. The focused field is almost invisible to keyboard users.
- Why it matters: WCAG 1.4.11 asks for 3:1 for form field edges and focus indicators, and 2.4.7 asks for a visible focus.
- Fix: `border: 1px solid var(--muted)` (6.0:1) and `outline: 3px solid var(--accent)` (5.5:1) in the focus rule. Or delete the input:focus outline line so the global :focus-visible style applies.
- Confidence: high (ratios computed).

R-05 | Security (HTTPS, headers) | src/.htaccess:5-7 and missing header rules
- Problem 1: the redirect only checks `%{HTTPS} !=on`. InfinityFree's own guide ([forum](https://forum.infinityfree.com/t/how-to-force-all-traffic-to-https/49322)) also checks X-Forwarded-Proto and CF-Visitor and uses %{REQUEST_URI}. Without those, you can get a redirect loop if a proxy such as Cloudflare sits in front.
- Problem 2: there are no security headers.
- Fix 1: use the official snippet:
  `RewriteCond %{HTTP:X-Forwarded-Proto} !https` / `RewriteCond %{HTTPS} off` / `RewriteCond %{HTTP:CF-Visitor} !{"scheme":"https"}` / `RewriteRule (.*) https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]`
- Fix 2: add this block:
  `<IfModule mod_headers.c>` with `Header set X-Content-Type-Options "nosniff"`, `Header set Referrer-Policy "strict-origin-when-cross-origin"`, `Header set X-Frame-Options "DENY"` and `Header set Content-Security-Policy "default-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'"`. The site has no inline scripts or styles, so this CSP should work. Test the form after adding it.
- HSTS: add it only after the SSL certificate is confirmed working, and start with a short max-age. A forum thread says HSTS via .htaccess works on InfinityFree but warns the site breaks if SSL later fails ([forum](https://forum.infinityfree.com/t/how-to-enable-hsts/112864)).
- After deploy, check with `curl -I` that the headers are actually sent.
- Confidence: medium. I could not test on the real host; the risk only appears with a proxy, and the host may drop some headers.

R-06 | Accessibility / requirements (NFR-02, keyboard) | src/css/style.css:182-190, src/js/app.js:86-93
- Problem 1: on screens under 760 px the nav is hidden by CSS and only JS can show it. Without JS, mobile visitors cannot reach other pages, but docs/03_design.md:57 promises a full page without JS.
- Problem 2: the menu does not close with the Escape key.
- Problem 3: the breakpoint is 760 px, but the design (line 45) says 768 px.
- Fix: in app.js add `document.documentElement.classList.add("js")` and hide the nav only under `.js .site-nav`. Add a keydown listener: on Escape, close the menu, set aria-expanded="false" and focus the menu button. Make the CSS and the design doc use the same breakpoint.
- Confidence: medium. The no-JS case is rare, but it contradicts your own design.

R-07 | Security / robustness (mailto form) | src/contact.html:60,65 and src/js/app.js:113-117
- Problem: the fields have no maxlength. A long message makes a very long mailto URL, and some browsers or mail apps cut or ignore it. If the visitor has no mail app (common on school PCs), nothing happens and there is no message.
- Why it matters: messages get lost silently. Your D-03 trade-off accepts this risk but does not reduce it.
- Fix: add `maxlength="100"` to the name field and about `maxlength="1500"` to the message. Extend the form.note text in all 3 languages: "If nothing opens, write to d_sulubekov@kbtu.kz."
- Confidence: medium. The exact length limits differ by client.

R-08 | Accessibility / naming | education.html:43-46, activities.html:43-46, contact.html:43-46
- Problem: the first section goes from h1 straight to h3, skipping h2. The i18n keys on those h1 tags are named `edu.h2`, `act.h2` and `cont.h2`.
- Why it matters: screen reader heading navigation looks broken, and the key names mislead the next person who edits the site.
- Fix: change those h3 items to h2, or add a section-level h2. Rename the keys to `edu.h1`, `act.h1` and `cont.h1` in the HTML and in all 3 language blocks.
- Confidence: medium. Skipping a heading level is a best-practice issue, not a hard WCAG failure.

R-09 | Accessibility / i18n | header on all 5 pages, e.g. index.html:30, 36-38, 43; activities.html:61,66; contact.html:51
- Problem 1: the logo alt "DS monogram of Dias Sulubekov" sits next to the visible name, so screen readers say the name twice. The alt also stays English on kk/ru pages.
- Problem 2: the nav aria-label "Main navigation" is not translated.
- Problem 3: the buttons "KK/RU/EN" are read as letters.
- Problem 4: links that open a new tab do not say so.
- Fix: logo `alt=""`. Translate the nav label with `data-i18n-attr="aria-label"` and a new key (in 3 languages). On the language buttons, add `aria-label="Қазақша" lang="kk"`, `"Русский" lang="ru"`, `"English" lang="en"`. Add a short hidden "(opens in a new tab)" text, or an aria-label, to the target=_blank links.
- Confidence: high on the facts, low severity.

R-10 | Maintainability | several places
- Duplicated header and footer markup on 5 pages. This is accepted in D-01, but add a check_site.py rule that the nav is the same on all pages.
- The email is hard-coded in 2 places: app.js:5 and contact.html:47.
- CSS duplication: `.project` repeats the `.plain-list li` and `h3` styles (style.css:295-306 vs 276-287). The `.page-title` rule inside the media query (437-439) only repeats the base rule and can be deleted.
- docs/03_design.md does not match the code. It says `applyTranslations(code)` and `translations[code]`, but the code uses `applyLang` and `window.I18N`. It mentions 768 px and a favicon in img/, but there is only monogram.svg.
- The activities.html:7 title fallback "Hobbies and Projects" differs from the EN key "Activities and Projects".
- Fix: remove the duplicate CSS and the dead rule, update the design doc, align the title, and keep the email as one constant (or read it from the link's href).
- Confidence: high.

Not sure / not checked:
- AC-07: I did not open the two GitHub project links (they contain your username and ID), so check that both are public and open over HTTPS.
- FR-05 / AC-06: "extracurricular activities" is only mentioned inside the hobby sentence (activities.html:47). A strict grader may want it as a separate item. Low confidence.
- Small UX point: English text flashes briefly before JS switches the language, because the scripts load at the end of the body.

Nothing new to save to memory. No memory files were used in this review.

## Output used

- 10 findings and 2 notes. Decisions for each one are in docs/05_ai_review.md (R-01 to R-12).

## Problems found

- R-09 suggested an empty alt for the logo. This conflicts with the course rule "every image has alt text" and my own checker failed on all 5 pages after I applied it. I changed it to a short alt "DS monogram".
- R-01 suggested renaming the repository, but the course requires the name tsis01-<StudentID>. I fixed the document instead.
- R-05 is about the hosting and could not be tested by the agent. I tested the redirect and the headers myself on the hosted site.

## Changes made

- Commit "Apply agentic review: form errors for screen readers, visible focus, maxlength, Escape closes menu, headings, translated labels, safer .htaccess (T7)".
- Commit "Update design doc, diagrams and privacy table to match the code after review".

## Verification sources

- tools/check_site.py 7/7 PASS, tools/browser_check.py at 375 and 1280 px.
- InfinityFree forum guide on forcing HTTPS (link in the response) and checks on the hosted site in docs/04_testing.md.
- WCAG 2.2: 1.4.11 Non-text Contrast, 2.4.7 Focus Visible, 3.3.1 Error Identification.
