# Deployment and launch

## Hosting platforms (all must use HTTPS)

| Platform | Used for | HTTPS |
| --- | --- | --- |
| InfinityFree (free plan) | Public website (static files in htdocs) | yes, free subdomain certificate; http redirects to https (.htaccess) |
| GitHub (github.com/bizben-birge/tsis01-24B032038) | Public repository, release tag | yes |
| Bolt (bolt.new, project sb1-ctfwofxa) | Vibe-coding platform, first version and two fix rounds | yes |

## Public URL

https://dias-sulubekov.infinityfree.io

Pages: /index.html, /education.html, /activities.html, /contact.html; any wrong address shows /404.html.

## Release tag

v1.0 on the main branch of the public repository. The full commit SHA of v1.0 is given in the submission form (git rev-parse v1.0).

## Launch date

6 December 2026 (account created about 14:20, files uploaded about 14:50, UTC+5).

How I deployed:

1. Created a free hosting account and the subdomain dias-sulubekov.infinityfree.io in the InfinityFree client area.
2. Made a ZIP of the content of src/ (including .htaccess) and used "Upload & Unzip" in the InfinityFree File Manager into htdocs. FTP was not used because of a hosting incident (below).
3. Checked that htdocs has exactly 9 items: 5 HTML files, .htaccess, css/, js/, img/ (10 files in total).
4. Ran the deployed checks below.
5. After the manual test (DF-09) I uploaded a second ZIP with the copy button at about 15:25 with "Upload & Unzip" (files replaced). 6. A last check of all texts found small Kazakh and Russian wording errors (for example "студенты" instead of "студенті", "ауылындағы" instead of "кентіндегі"). I fixed them and uploaded a third ZIP. Then I compared SHA-256 hashes of the 9 hosted files that can be downloaded with src/ in the repository: all 9 are the same. The 10th file, .htaccess, is not served to browsers (correct), so I checked it by size in the File Manager (978 B, same as in src/).

## Screenshots

In docs/screenshots/:

| File | What it shows |
| --- | --- |
| hosted_home_kk_desktop.jpg | Home page on the hosted site in Kazakh (Chrome, Windows) |
| hosted_education_ru_desktop.jpg | Education page in Russian |
| hosted_activities_en_desktop.jpg | Activities and projects in English |
| hosted_contact_kk_form_errors.jpg | Contact form errors in Kazakh after empty submit |
| hosted_404_deep_path.jpg | 404 page for /a/b/c-not-here |
| local_mobile_375_contact_copy_kk.png | Contact page at 375 px in Kazakh after pressing Copy email (Playwright) |
| hosted_contact_ru_copy_email.jpg | Copy email button after the fix, status "Почта скопирована." |
| local_mobile_375_home_kk/ru/en.png, local_mobile_375_menu_open.png | Mobile layout 375 px (same files as hosted, screenshots from the local Playwright run) |

## Checks on hosted site

| Check | Result |
| --- | --- |
| All 5 pages return 200, assets css/js/svg return 200 | pass |
| http://.../education.html redirects to https://.../education.html | pass |
| Deep wrong URL shows styled 404 page | pass |
| Language buttons on all 5 pages, html lang changes to kk/ru/en, language stays on next page | pass |
| data-section blocks on the 4 main pages, none on 404 | pass |
| Contact form errors in Kazakh, focus on first empty field | pass |
| 375 px (built-in browser emulation with Android user agent): no horizontal scroll, menu opens, Escape closes | pass |
| Headers: X-Content-Type-Options, X-Frame-Options, Referrer-Policy, Content-Security-Policy, UTF-8 | pass |
| Project links open public GitHub repositories over HTTPS | pass |
| Copy email button works on the hosted site after the second upload | pass |
| Hosted files equal src/ (SHA-256 of 9 files, .htaccess by size) | pass |

Details: docs/tests.csv (T-01 to T-20).

## Hosting limitations

- InfinityFree has a browser check (a small JavaScript and cookie test, the address gets "?i=1" on the first visit). Real browsers pass it automatically. Simple tools without JavaScript (for example curl) get no page: my curl request from Windows ended with "server closed abruptly". An automated checker must use a real browser.
- The InfinityFree control panel and FTP had an open incident on their status page (since 3 December 2026), so I uploaded with the web File Manager.
- A new subdomain can take time to be visible everywhere because of DNS caching (InfinityFree says up to 72 hours). It worked for me right after the upload.
- Free plan: accounts with no visits for a long time can be deactivated, and there is no uptime guarantee.
- HSTS is not enabled yet (I want to see the certificate work for some time first).
- After the second upload my own browser still used the old cached i18n.js until a hard reload. For the third upload (Kazakh text fixes after the final consistency check) I added a version to the CSS and JS links (style.css?v=3, i18n.js?v=3, app.js?v=3), so browsers load the new files.
