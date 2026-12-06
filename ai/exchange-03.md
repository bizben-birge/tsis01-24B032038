---
id: 3
date: 2026-12-06
tool: Claude (claude.ai chat, agent with file and shell tools)
model: Claude Opus 5.5
stage: testing
---
## Prompt summary

I asked an AI agent to write an automated static checker for the grader rules (markers, sections, meta tags, alt text, links, http assets, translation keys, safe external links) and to run it on the first Bolt version.

## Exact prompt

```
You are helping me test my static personal website for a university assignment (TSIS #01, KBTU). Context:
- Repository map: src/ = the website (index.html, education.html, activities.html, contact.html, 404.html, css/style.css, js/i18n.js with window.I18N = {kk:{...}, ru:{...}, en:{...}}, js/app.js, img/monogram.svg). docs/requirements.csv has the acceptance criteria AC-01..AC-10.
- Grader rules: language buttons data-testid="lang-kk|lang-ru|lang-en" on every main page; mobile menu button data-testid="menu"; switching language changes <html lang>; content blocks data-section = intro, education, subjects, activities, projects, plans, contact, privacy; every page has <meta charset="utf-8">, a viewport meta tag and a meaningful <title>; every image has alt; no horizontal scroll at 375 px; no broken links, no missing files, no http:// assets.
Task: write ONE Python 3 script, tools/check_site.py, using only the standard library, that takes the site folder as an argument and checks statically:
1. each main page (index, education, activities, contact) has the 3 language buttons and the menu button;
2. all 8 data-section names exist somewhere across the pages;
3. meta charset utf-8, viewport meta and a non-empty title on every .html file;
4. every <img> has a non-empty alt;
5. every local href/src points to an existing file; no "http://" anywhere in html/css/js;
6. every data-i18n key used in the HTML exists in kk, ru and en in js/i18n.js, and the three languages have the same set of keys with no empty values;
7. external links with target="_blank" have rel containing noopener.
Print one line per check as PASS/FAIL with details, and exit with code 1 if anything fails. Keep it short and readable for a 3rd year student. Write the file at /home/claude/tsis/repo/tools/check_site.py, run it with `python3 tools/check_site.py src` from /home/claude/tsis/repo, and report the script output. Do not change any file in src/.
```

## Complete response

Dizzy, I wrote the checker and your site passes all 7 checks. I didn't change anything in src/.

**File:** /home/claude/tsis/repo/tools/check_site.py. It uses only the Python 3 standard library (html.parser, re, pathlib, sys) and is about 200 lines with short comments.

**Output of `python3 tools/check_site.py src`, run from /home/claude/tsis/repo:**
```
PASS  1 lang buttons + menu on main pages
PASS  2 all 8 data-section blocks
PASS  3 charset, viewport, title
PASS  4 img alt text
PASS  5 local links exist, no http://
PASS  6 i18n keys in kk, ru, en
PASS  7 target=_blank has rel=noopener

7/7 checks passed, 5 html files
exit=0
```
Check 6 found 73 keys used in the pages and 73 keys in each of kk, ru and en.

**Proof that it catches mistakes:** I ran it on a copy of src in /tmp, which I deleted afterwards. In that copy I removed the menu button, a privacy section, a title, an img alt and the rel attributes, broke a CSS link, added an http:// link and an unknown i18n key, and emptied one kk text. All 7 checks failed with the right file name and the exit code was 1.

**What each check does (beyond what you asked):**
- **Check 3** runs on every .html file, including 404.html.
- **Check 5** checks local href/src and CSS `url(...)` paths. It looks for "http://" in every .html, .css and .js file. It skips https:, mailto:, tel:, data: and # links.
- **Check 6** reads i18n.js with a regex, not a JS (JavaScript) engine. It also checks the `title.<page>` and `meta.<page>` keys, because app.js uses them for the page title and description.
- **Check 7** looks for "noopener" as a word inside the rel attribute.

**For the report:** AGENTS.md also lists `node tools/check_i18n.mjs`, which doesn't exist in the repo. Check 6 in this script covers the same thing, so you can drop that line or point it to check_site.py.

(The full script it wrote is the file tools/check_site.py in this repository, commit "Add automated static checks".)

## Output used

- The script `tools/check_site.py` (kept as it is, I read every function).
- The idea to also check `title.<page>` and `meta.<page>` keys.

## Problems found

- The agent found a real problem in my own file: AGENTS.md listed `node tools/check_i18n.mjs`, but that script does not exist.
- All 7 static checks passed on the first version, so static checks alone did not find content problems. The false claim and the Kazakh mistakes (exchange 4) were found by my manual reading, not by this tool.
- The script reads i18n.js with a regular expression. If the file format changes a lot, check 6 can break. I accept this for a small site.

## Changes made

- Added `tools/check_site.py` to the repository.
- Fixed AGENTS.md: replaced the missing `check_i18n.mjs` command with `tools/browser_check.py` (my Playwright browser test).

## Verification sources

- I ran `python3 tools/check_site.py src` myself: 7/7 PASS.
- I made a broken copy (removed an alt and a data-section) and the script failed with exit code 1.
- docs/tests.csv rows T-13 and T-14 use this script.
