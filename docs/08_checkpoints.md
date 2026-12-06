# Supervision checkpoints

The course plan has five teacher supervision checkpoints. For this TSIS there were **no meetings or reviews with the teacher before the deadline** (6 December 2026). I did not invent teacher feedback. Below, for each checkpoint, I write honestly what happened: no teacher checkpoint, and what I checked myself at that stage instead, with evidence.

## 01 Requirements

- Teacher checkpoint: did not happen.
- Self-check (6 Dec, night): scope, public/private content, 8 user stories, 10 acceptance criteria and the backlog were written before any code (commits "Add requirements baseline..." and "Add content inventory..." come before the first Bolt version).
- What changed after the self-check: I removed my Student ID from the site content (it stays only in repository files for grading) and decided not to add a login.

## 02 Design

- Teacher checkpoint: did not happen.
- Self-check: sitemap, desktop and mobile wireframes, sequence and component diagrams, language-switching plan (docs/03_design.md) were ready before the Bolt prompt; the prompt was written from them.
- What changed: I chose mailto instead of a PHP form because of InfinityFree mail limits (D-03).

## 03 Prototype

- Teacher checkpoint: did not happen.
- Self-check: first Bolt version (docs/evidence/first_output), repository structure, risks. Browser test and reading of all texts found the false claim, Kazakh mistakes, missing subject descriptions and leftover template files.
- What changed: fixes in exchanges 4 and 5.

## 04 Quality

- Teacher checkpoint: did not happen.
- Self-check: traceability (docs/tests.csv), automated checks, manual test with another person, agentic AI review with accepted, corrected and rejected suggestions (docs/04_testing.md, docs/05_ai_review.md).

## 05 Launch

- Teacher checkpoint: did not happen before submission. A short demonstration can be given at the defence.
- Self-check: public HTTPS URL, checks on the hosted site in three languages on desktop and mobile, tag v1.0, reflection (docs/06_deployment.md, docs/07_reflection.md).
