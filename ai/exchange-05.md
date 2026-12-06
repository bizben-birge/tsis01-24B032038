---
id: 5
date: 2026-12-06
tool: Bolt (bolt.new), Bolt Agent "Standard" mode, project sb1-ctfwofxa
model: not shown in the Bolt interface
stage: refactoring
---
## Prompt summary

Refactoring and hosting preparation: remove dead template files, put the contact email in one constant, make the 404 page work on deep wrong URLs, add an Apache .htaccess for InfinityFree.

## Exact prompt

```
Now a small refactoring and hosting preparation. Keep the look and all texts the same.

1. Delete the unused Vite template files in the project root that the site does not use: index.html, main.js, counter.js, style.css, javascript.svg and public/vite.svg. Keep package.json for the preview only.
2. In app.js the email address is written inside the submit handler. Move it to one constant at the top (CONTACT_EMAIL) and use it there.
3. InfinityFree will show 404.html for any wrong address, also for deep paths like /a/b/c. Then relative links like css/style.css in 404.html break. Make all links, scripts, styles and images in 404.html root-relative (/css/style.css, /js/app.js, /index.html ...).
4. Add site/.htaccess for Apache (InfinityFree): ErrorDocument 404 /404.html, redirect http to https, AddDefaultCharset UTF-8, Options -Indexes. Short comments for each line.
Tell me which files you changed.
```

## Complete response

```
Thoughts

I'll delete the unused Vite template files, refactor the email constant, make the 404 page links root-relative, and add the .htaccess.

[2 commands executed]

Now the app.js constant and the 404 page links.

[9 actions taken]

Done. Files changed:

Deleted: the unused template files in the project root — index.html, main.js, counter.js, style.css, javascript.svg, public/vite.svg (and the now-empty public folder). package.json stays for the preview only.
site/js/app.js: the email address is now a single CONTACT_EMAIL constant at the top, used by the contact form.
site/404.html: every link, script, style and the monogram image now uses root-relative addresses (/css/style.css, /js/app.js, /index.html, …), so the page still works when shown for deep wrong addresses like /a/b/c. Note: this makes 404.html depend on the site living at the domain root, which is exactly the InfinityFree htdocs setup.
site/.htaccess (new): serves 404.html for missing addresses, redirects http to https, forces UTF-8, and disables folder listings — with a short comment on each rule.

Nothing else was touched; the look and all texts are unchanged.

(Bolt version label: "Clean up template files and configure hosting setup", Version 3 at Dec 06 12:51 PM)
```

## Output used

- Deleted dead files (they were never in src/, but now the Bolt project is clean too).
- CONTACT_EMAIL constant in src/js/app.js.
- Root-relative links in src/404.html.
- New src/.htaccess.

## Problems found

- My own test tool (tools/check_site.py) then reported 12 "broken links" in 404.html, because it resolved "/css/style.css" from the page folder, not from the site root. This was a bug in the checker, not in the site. I fixed the checker.
- Bolt's HTTPS rule uses only %{HTTPS}. On hosting behind a proxy this can loop or never match. I checked this during deployment and the AI review (see docs/05_ai_review.md, R-05).

## Changes made

- Commit "Refactor: email constant, root-relative 404 links, add .htaccess for InfinityFree".
- Commit "Fix check_site.py: resolve root-relative links from the site root".

## Verification sources

- tools/check_site.py 7/7 PASS after the checker fix.
- On the hosted site: a deep wrong URL shows the styled 404 page (docs/tests.csv, T-12).
