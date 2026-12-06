# Requirements baseline

Student: Sulubekov Dias, 24B032038. Course: Software Engineering (CSCI2208), KBTU, fall 2026.
The full list with stable IDs is in `requirements.csv` (11 FR, 7 NFR, 8 US, 10 AC). I wrote this baseline before I asked the AI tool to generate code.

## Target audience

- My teacher and classmates at KBTU.
- People who may offer an internship or a job in the future (recruiters).
- Friends and family who read Kazakh or Russian better than English.

## User goals

- Quickly understand who I am: student of Information Systems at KBTU, 3rd year.
- See my education, subjects, activities, projects and plans.
- Read everything in Kazakh, Russian or English and switch language on any page.
- Contact me without seeing private data like a phone number or home address.
- Use the site on a phone as easily as on a laptop.

## Scope

In scope:

- A static personal website with 4 main pages: Home (intro, plans), Education (education, subjects), Activities (activities, projects), Contact (contact, privacy).
- Three languages: Kazakh (kk), Russian (ru), English (en).
- A message form that checks the fields and opens the visitor's mail app (mailto). No server code.
- A 404 page.
- Hosting on InfinityFree with a free subdomain and HTTPS.

## Constraints

- Free tools only: Bolt free tokens, InfinityFree free hosting, GitHub free. No paid host, domain or subscription.
- Deadline: 6 December 2026, 23:59 (UTC+5). I had about one day for the whole work.
- I do not want server code that stores or sends personal data, so the form does not send mail from the server.
- Markers for the automated grader: `data-testid` on language buttons and menu, `data-section` on content blocks, `html lang` must change.
- Individual work. Only true information about me.

## Risks

| ID | Risk | Effect | What I do |
| --- | --- | --- | --- |
| RK-01 | AI tool writes fake facts about me (awards, places, numbers) | False claims on a public site | I check every sentence against my own facts list |
| RK-02 | Bad automatic Kazakh translation | Incomplete requirement, looks careless | I read and fix the Kazakh text myself |
| RK-03 | Oversharing (address, phone, grades) | Privacy problem | Content classification in 02_content_privacy.md |
| RK-04 | Free Bolt tokens run out | Cannot generate more code | Short prompts with full context; small fixes by hand |
| RK-05 | InfinityFree SSL or upload problems | Site not on HTTPS before deadline | Start hosting early; check HTTPS after upload |
| RK-06 | Layout breaks on 375 px phones | Fails grader check | Test at 375 px in browser emulation |

## Exclusions

- No login and no private area (has_auth = false). I do not need private content, so a login would only add risk.
- No database, no cookies, no analytics, no external fonts or CDNs.
- No photos of me or other people. I use a simple monogram picture that I made.
- No grades, documents, phone number or home address.

## Backlog and iterations

| Priority | Item | Requirements | Iteration |
| --- | --- | --- | --- |
| 1 | Page structure, navigation, 4 pages | FR-02, NFR-02 | 1 |
| 2 | Language switcher kk/ru/en with html lang | FR-01, US-01, AC-01, AC-02 | 1 |
| 3 | Content: education, subjects, activities, projects, plans | FR-03 to FR-07 | 1 |
| 4 | Contact and privacy | FR-08, FR-10, AC-08 | 1 |
| 5 | Responsive layout and mobile menu | NFR-01, AC-09 | 1 |
| 6 | Keep language between pages | AC-03 | 2 |
| 7 | Form validation in 3 languages | FR-09, AC-10 | 2 |
| 8 | Accessibility, security, performance fixes after review | NFR-03, NFR-05, NFR-06 | 2 |
| 9 | 404 page | FR-11 | 2 |
| 10 | Move all texts into one translation file | NFR-07 | 2 |

Iteration 1 (6 Dec, night): requirements, design, first version from Bolt, content check.
Iteration 2 (6 Dec, day): fixes after tests and AI review, translations check, hosting and launch.

Teacher supervision checkpoints: there were no meetings with the teacher for this TSIS before the deadline. I did not invent them. What I checked myself at each stage is in 08_checkpoints.md.
