# TSIS #01 personal website

## Student

Sulubekov Dias, 24B032038, KBTU, Information Systems (3rd year). Software Engineering (CSCI2208), group Thu, 14 - 17.

## Links

- Website (HTTPS): https://dias-sulubekov.infinityfree.io
- Repository: https://github.com/bizben-birge/tsis01-24B032038 (release tag v1.0)
- Vibe-coding platform: Bolt.new, project https://bolt.new/~/sb1-ctfwofxa

## Scope

A static personal website in Kazakh, Russian and English: introduction, education, subjects (fall 2026 learning portfolio), activities and achievements, projects, plans, contact and privacy. No login, no database, no cookies, no tracking. The first version was generated with Bolt from my requirements and design, then fixed and reviewed (see docs/ and ai/).

## How to run

There is no build step.

```
cd src
python -m http.server 8000
# open http://localhost:8000
```

Checks:

```
python tools/check_site.py src                      # static checks (markers, i18n keys, links, alt, http assets)
python tools/browser_check.py http://localhost:8000/ # browser checks, needs Playwright and Chrome
python tools/build_pdfs.py                          # rebuild submission/01_Report.pdf and 03_AI_Evidence.pdf
```

Deploy: upload the content of src/ (with .htaccess) to htdocs on InfinityFree, see docs/06_deployment.md.

## Repository map

| Path | What |
| --- | --- |
| src/ | The website: 5 HTML pages, css/style.css, js/i18n.js (all texts kk/ru/en), js/app.js, img/, .htaccess |
| docs/01_requirements.md, requirements.csv | T1 requirements, backlog, iterations |
| docs/02_content_privacy.md | T2 content inventory, privacy classification, risks |
| docs/03_design.md, docs/diagrams/ | T3 design, sitemap, wireframes, UML (Mermaid) |
| docs/evidence/ | T4 exact initial Bolt prompt, Bolt answer, first usable output |
| docs/04_testing.md, tests.csv | T6 tests and traceability |
| docs/05_ai_review.md, ai/ | T7 agentic review and six AI exchanges |
| docs/06_deployment.md, 07_reflection.md, 08_checkpoints.md | T8 launch, reflection, checkpoints |
| docs/screenshots/ | Screenshots of the hosted site |
| tools/ | Check scripts and the PDF build script |
| submission/ | Files for the submission form |
| AGENTS.md | Rules for AI agents working on this repository |
| LICENSES.md | Sources and licenses |

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
