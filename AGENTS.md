# Agent instructions

This file is for AI coding agents (Bolt, Claude and others) and for people who work on this repository.

## Scope

- Static personal website of Sulubekov Dias (KBTU, Information Systems, 3rd year) for TSIS #01, Software Engineering.
- Code lives only in `src/`. `src/` is uploaded as it is to InfinityFree `htdocs`.
- Pages: `index.html` (intro, plans), `education.html` (education, subjects), `activities.html` (activities, projects), `contact.html` (contact, privacy), `404.html`.
- Languages: kk, ru, en. All texts are in `src/js/i18n.js`.
- Out of scope: login, database, server code, analytics, cookies, external fonts, CDNs, npm packages.
- Requirements: `docs/requirements.csv`. Design: `docs/03_design.md`.

## Commands

There is no build step.

```
# local preview (any static server)
cd src && python -m http.server 8000      # open http://localhost:8000

# automated checks used in this project (see docs/04_testing.md)
python tools/check_site.py src            # markers, keys, alt text, links, http assets
python tools/browser_check.py http://localhost:8000/   # real browser: lang buttons, html lang, 375 px, menu, form (needs Playwright)
```

Deploy: upload the content of `src/` (including `.htaccess`) to `htdocs` with the InfinityFree File Manager or FTP, then open the HTTPS URL and run the deployed checks in `docs/tests.csv`.

## Conventions

- Plain HTML5, CSS, vanilla JavaScript (ES2017, no modules needed).
- Every visible text has `data-i18n="key"`; the English text is also in the HTML as the fallback.
- New text = new key in all three languages in `i18n.js`. Never leave a language empty.
- Required markers (do not rename): `data-testid="lang-kk|lang-ru|lang-en"`, `data-testid="menu"`, `data-section="intro|education|subjects|activities|projects|plans|contact|privacy"`.
- `<html lang>` must follow the selected language.
- Images need `alt`. External links: `target="_blank" rel="noopener noreferrer"`. Only `https://` URLs.
- CSS: mobile first, CSS variables in `:root`, no horizontal scroll at 375 px.
- Facts must be true. Do not add awards, numbers, skills or quotes that are not in `docs/02_content_privacy.md`.
- Never commit passwords, tokens, hosting logins, phone numbers, addresses, grades or private photos.
- Commit messages: short, present tense, say what changed and why.

## Acceptance criteria

The work is done when:

1. All AC-01 to AC-10 in `docs/requirements.csv` pass and are recorded in `docs/tests.csv`.
2. Language buttons work on every main page and change `<html lang>`; the language stays after moving to another page.
3. All 8 `data-section` blocks exist; every page has `meta charset="utf-8"`, viewport meta and a meaningful title.
4. No horizontal scrolling at 375 px; mobile menu opens and closes.
5. No broken links, no missing files, no `http://` assets; the deployed site opens over HTTPS.
6. Kazakh, Russian and English texts are complete and checked by me.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
