# AI workflow and agentic review

## Context given to the agent

I used context engineering instead of a short vague prompt. Every AI request got:

- the requirements with IDs (docs/requirements.csv) and the design (docs/03_design.md);
- the content and privacy rules (docs/02_content_privacy.md) and AGENTS.md;
- a repository map (which file does what) and the constraints: plain HTML/CSS/JS, InfinityFree free hosting, HTTPS, kk/ru/en, grader markers must not change;
- for fixes: the exact defect, the file and the correct text.

AI tools used:

| Tool | Model | Used for | Exchanges |
| --- | --- | --- | --- |
| Claude (claude.ai chat, project "Study") | Claude Opus 5.5 | Planning, test script, code review | 1, 3, 6 |
| Bolt (bolt.new), Bolt Agent "Standard" | Model name is not shown in Bolt | First version, debugging, refactoring | 2, 4, 5 |

The review agent (exchange 6) worked read-only on the code in src/ after exchanges 2 to 5. Its full answer is in ai/exchange-06.md. I checked every important finding myself before I changed code.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Student ID is visible in the project link (repo tsis01-24B032038), but the privacy table says "omitted"; rename the repo or remove the link | corrected | The course requires the repo name tsis01-<StudentID>, so I cannot rename it. I kept the link and corrected the privacy table: the ID is only inside the link, not shown as text | c7d1bed, docs/02_content_privacy.md |
| R-02 | 404.html reuses the grader marker data-section="intro" | accepted | True: a grader can count two intro blocks. 404 page should have no markers | 6538871, src/404.html, T-15 |
| R-03 | Form errors are only visual: add aria-describedby, aria-invalid, role="alert", focus the first empty field | accepted | I checked: no aria attributes, focus stayed on the button | 6538871, src/contact.html, src/js/app.js, T-08 |
| R-04 | Input border 1.3:1 and focus outline 1.17:1 are too weak (WCAG 1.4.11, 2.4.7) | accepted | I checked the colours in style.css: --border #d9e4e2 and --accent-soft #e4f0ee on white | 6538871, src/css/style.css, T-11 |
| R-05 | HTTPS redirect checks only %{HTTPS}; use InfinityFree's snippet with X-Forwarded-Proto and CF-Visitor; add security headers | accepted | Matches InfinityFree's own forum guide. I did not add HSTS yet (the agent also said to wait) | 6538871, src/.htaccess, T-16, T-17 |
| R-06 | Mobile nav is hidden without JS; Escape does not close the menu; breakpoint 760 vs 768 in docs | corrected | Accepted Escape and fixed the doc to 760 px. Did not add the no-JS menu: language switching needs JS anyway, and a "js" class trick adds a flash of the menu. Wrote this limitation in the design doc | 6538871, c7d1bed, src/js/app.js, docs/03_design.md |
| R-07 | No maxlength; long mailto URL can be cut; no text if no mail app opens | accepted | Added maxlength 100 / 1500 and "If nothing opens, write to ..." in 3 languages (the note was extended after DF-09) | 6538871, src/contact.html, src/js/i18n.js, T-09 |
| R-08 | Pages jump from h1 to h3; keys named edu.h2 on an h1 | accepted | True in education, activities, contact. Items became h2 with the same look; keys renamed to *.h1 | 6538871, 3 pages, i18n.js |
| R-09 | Logo alt repeats the name; nav label not translated; KK/RU/EN read as letters; new-tab links not announced | corrected | Accepted 3 of 4 parts. Did not use an empty alt as suggested, because the grader rule says every image has alt text; used a short alt "DS monogram" instead | 6538871, all pages, tools/check_site.py check 4 |
| R-10 | Design doc names (applyTranslations, translations, favicon) differ from code; dead CSS rule; title "Hobbies" differs from key; email in 2 places; add a nav-equality check | corrected | Fixed doc, diagrams, dead CSS rule and title. Kept the email also in contact.html, because the visible mailto link must work without JavaScript; did not add a nav-equality check (5 pages, I compare them by hand) | c7d1bed, 6538871 |
| R-11 | (unsure) Extracurricular activity is only inside the hobby sentence; a grader may want a separate item | rejected | Robotics really is both my hobby and my extracurricular activity. Adding another activity only to fill a slot would be a false claim | docs/02_content_privacy.md (facts list) |
| R-12 | (note) English text flashes before JS switches language; load scripts earlier | rejected | Moving the scripts to <head> blocks the first paint and the flash is very short on a site of about 50 KB. Not worth the change before the deadline; listed as a known limitation | submission/04_Demo.txt |

Summary: 6 accepted (R-02, R-03, R-04, R-05, R-07, R-08), 4 corrected (R-01, R-06, R-09, R-10), 2 rejected (R-11, R-12).

## How I verified the findings

- Static checks: tools/check_site.py (7/7 PASS after the changes).
- Browser checks: tools/browser_check.py at 375 px and 1280 px, all languages, form errors in Kazakh.
- Hosted checks after deployment in Chrome: headers, http to https redirect, deep 404 URL (docs/04_testing.md, T-12, T-16, T-17). curl could not be used because of the InfinityFree browser check.
