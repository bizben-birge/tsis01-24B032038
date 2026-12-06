# Reflection (400-600 words)

## From first prompt to launch

I started late at night on 6 December, and I did not write any code first. I asked the AI to plan the work, but the most useful part of that exchange was the questions it asked me. My answers about my school, major, robotics and plans became the only source of facts for the site. Then I wrote the requirements with IDs, the privacy table and the design, and only after that I wrote one long prompt for Bolt. It had the file map, the grader markers, the design direction and the list of true facts.

Bolt made a working site in a few minutes: five pages, a language switch, a menu and a form. It looked finished, and that was the dangerous part. When I read every text in three languages, I found a sentence that I never said ("I build small web and game projects in my free time"), my surname written in two different ways in Kazakh, two grammar mistakes and two subjects without descriptions. My static checker said 7 of 7 checks passed, so automatic checks alone would not show these problems. I sent Bolt a list of exact defects with the correct Kazakh and Russian sentences, and then a second prompt for refactoring and hosting files.

The agentic review was more useful than I expected. It found that form errors were invisible for screen readers, that the focus outline had a contrast of only 1.17:1, and that my .htaccess did not follow InfinityFree's own guide. But two of its ideas were wrong for my situation: an empty alt text broke the course rule, and renaming the repository was not possible because the course requires the name. So I learned that a review agent gives good questions, not final answers.

Deployment was harder than coding. The hosting control panel and FTP had an open incident, my browser extension was in a different Chrome profile, and in the end the site was uploaded as a ZIP with the web File Manager. It worked over HTTPS right away.

## What I verified

- Every fact on the site against my own answers; every Kazakh and Russian sentence by reading it.
- Static rules with tools/check_site.py (markers, sections, meta, alt, links, translation keys).
- 5 pages in 3 languages at 375 px and 1280 px with a Playwright script.
- The hosted site: status codes, http to https redirect, a deep wrong URL, security headers, language switch and saving, form errors, mobile emulation.
- A manual test with a classmate on a real phone (04_testing.md).
- That the repository has no passwords or tokens.

## Remaining limitations

- InfinityFree shows a JavaScript browser check on the first visit, so tools without JavaScript cannot read the site.
- Without JavaScript the site is English only and the mobile menu does not open.
- The contact form depends on the visitor's mail app.
- The Bolt project stops at the refactoring round; later fixes are only in GitHub.
- There were no teacher checkpoints for this TSIS, so all checks were my own.

## Next improvement

First, I want a native speaker, ideally a Kazakh language teacher, to read the Kazakh version, because I fixed it myself and may still miss style problems. Second, I would add a small build step that generates the header and footer for all pages, so a menu change is made in one place, and render the selected language on the server side or with separate language pages, so the site also works without JavaScript. After the certificate works for some weeks, I would enable HSTS.
