# Testing, security and quality

All results below are real. Test cases with results are in `tests.csv` (20 tests). Every acceptance criterion AC-01 to AC-10 has at least one test.

## Traceability (AC to test)

| Acceptance criterion | Test(s) | Result |
| --- | --- | --- |
| AC-01 RU switch | T-01 | pass |
| AC-02 KK switch on every main page | T-02, T-15 | pass |
| AC-03 language stays on next page | T-03 | pass |
| AC-04 education content | T-04 | pass |
| AC-05 subject descriptions | T-05 | pass (failed on Bolt v1, fixed) |
| AC-06 activities content | T-06 | pass (false claim removed) |
| AC-07 project links | T-07 | pass |
| AC-08 contact without private data | T-09, T-20 | pass |
| AC-09 375 px and menu | T-10, T-11 | pass |
| AC-10 form errors in current language | T-08 | pass |

## Test types

| Type | What | Tool | Where |
| --- | --- | --- | --- |
| Automated static | markers, sections, meta, alt, i18n keys, links, http assets, rel | tools/check_site.py | src/ |
| Automated browser | 5 pages x 3 languages at 375 and 1280 px, html lang, horizontal scroll, menu, language persistence, form errors, console errors | tools/browser_check.py (Playwright + Chrome) | local copy of src/ |
| Deployed checks | status codes, markers on hosted pages, language switch, persistence, form, 404 on deep path, http to https, headers, 375 px emulation | Chrome on Windows (JavaScript checks in the page), Claude desktop built-in browser with mobile emulation 375x812 | https://dias-sulubekov.infinityfree.io |
| Manual | reading all texts in 3 languages, keyboard use, manual test with another person on a real phone | me + one classmate | hosted site |

Commands:

```
python tools/check_site.py src
cd src && python -m http.server 8765    # then:
python tools/browser_check.py http://localhost:8765/ shots
```

## Required test areas

| Area | How it was tested | Result |
| --- | --- | --- |
| Navigation | menu links on every page, aria-current, one-click access (T-15, T-11) | pass |
| Language switching | T-01, T-02, T-03 | pass |
| Responsive layout | 375 and 1280 px, no horizontal scroll on all pages (T-10, T-11) | pass |
| Forms | empty fields, Kazakh errors, focus, aria-invalid, maxlength (T-08, T-09) | pass |
| Links | local links and external links (T-07, T-14) | pass |
| Accessibility | alt, labels, focus visible, heading order, skip link, Escape on menu, aria on errors (T-11, review R-03, R-04, R-08, R-09) | pass after fixes |
| Browser compatibility | Chrome (Windows), Chromium (Playwright, Linux), Android-emulated Chrome 375 px, Safari on a real iPhone 11 (T-19) | pass |
| Deployment | hosted pages 200, HTTPS, 404, headers (T-12, T-15 to T-17) | pass |
| Error handling | deep wrong URL shows 404 page; form does not submit with empty fields; "If nothing opens or the wrong app opens, copy the address ..." note and copy button (after DF-09) | pass |
| Performance | 10 files, about 52 KB total, no external requests (T-18) | pass |

## Security checks

- HTTPS: http redirects to https (T-16); every URL and asset in the code is https or relative (T-14).
- Secrets: no passwords, tokens or hosting logins in the repository. I searched the history: `git log -p | grep -i -E "password|token|secret"` shows only words in documentation, no values.
- Private data: no phone, address, grades or photos (T-09, content classification in 02_content_privacy.md).
- Input handling: the form never inserts user text into the page (no innerHTML); mailto parts use encodeURIComponent; maxlength 100 / 1500.
- Headers: X-Content-Type-Options, X-Frame-Options, Referrer-Policy, Content-Security-Policy (T-17). HSTS is not added yet on purpose.
- External links: target="_blank" with rel="noopener noreferrer".

## Defects found and fixed

| ID | Found by | Defect | Fix |
| --- | --- | --- | --- |
| DF-01 | my reading | False claim "build small web and game projects" | exchange 4 |
| DF-02 | my reading | Kazakh surname in two spellings, 2 grammar errors | exchange 4 |
| DF-03 | AC-05 check | 2 subjects without description | exchange 4 |
| DF-04 | browser test | footer not at the bottom on short pages | exchange 4 |
| DF-05 | my review of Bolt files | leftover Vite template files, relative links in 404 page | exchange 5 |
| DF-06 | check_site.py | checker reported root-relative links as broken (bug in my tool) | fixed the checker |
| DF-07 | AI review | form errors not announced, weak focus, 404 marker, headings, .htaccess | review commit, see 05_ai_review.md |
| DF-08 | check_site.py | empty alt suggested by AI broke the "alt text" rule | short alt "DS monogram" |
| DF-09 | manual test (classmate) | On his iPhone the mailto link opened the inDrive taxi app, not a mail app, so the message could not be sent | Added a "Copy email address" button with a status message in 3 languages and a clearer note (T-20) |

## Manual test with another person

- Who: my classmate Ramazan (he agreed to help; I do not publish his full name).
- When and where: 6 December 2026, about 15:05 to 15:10, on his own phone, iPhone 11 with Safari, mobile internet, hosted site https://dias-sulubekov.infinityfree.io.
- How: I sent him six tasks in Russian and he answered in writing; he also sent a screenshot.

| Task | His answer | Result |
| --- | --- | --- |
| 1. Press KK, then RU: does all text change? | "Yes, everything works" | pass |
| 2. Open Education and Contact from the menu: does RU stay? | "Yes, everything is right" | pass |
| 3. Contact form | He filled in name and message and pressed Send. Safari asked "Open in the app inDrive?" (screenshot) | defect DF-09 |
| 4. Find where Dias studies and his hobby | "Found it, easy" | pass |
| 5. Open a GitHub project link | "Yes, it opens" | pass |
| 6. Anything inconvenient? | "Convenient; only the language button should be KZ, not KK?" | feedback |

What I changed after the test:

- DF-09: the form cannot control which app the phone uses for mailto links. I added a "Copy email address" button (status message in kk, ru, en) and changed the note under the form: "If nothing opens or the wrong app opens, copy the address and write to ...". Tested at 375 px (T-20) and re-uploaded.
- "KZ instead of KK": I did not change it. KZ is the country code of Kazakhstan; the language code for Kazakh is kk (ISO 639-1), the html lang attribute uses kk, and the grader marker is data-testid="lang-kk". The button already has the accessible name "Қазақша".
- He did not try the form with empty fields; that case was tested by me on the hosted site (T-08).
