---
id: 1
date: 2026-12-06
tool: Claude (claude.ai chat, project "Study")
model: Claude Opus 5.5
stage: planning
---
## Prompt summary

At the start I gave the AI the assignment text, the submission guide and the template, and asked it to plan the whole TSIS. It made a plan and asked me questions about facts only I know. My answers became the content facts for the requirements.

## Exact prompt

Attached: tsis01-template_1.zip, Lesson_14_-_Software_Engineering_-_TSIS_01.pdf, TSIS_01_Submission_Guide_1.pdf.

```
TSIS
Срок заканчивается сегодня в 23:59•Допускается несколько отправок
Инструкции
You must complete the form provided via the MS Forms link. This is MANDATORY.
Failure to do so will result in a score of 0.
All assignments are graded exclusively based on this form.
First, complete the assignment as described in "Lesson 14 - Software Engineering - TSIS 01.pdf," then format it according to the "TSIS #01 Submission Guide.pdf" for submission and grading.

Read the instructions in the file "TSIS #01 Submission Guide.pdf 1" carefully.
Справочные материалы
Lesson 14 - Software Engineering - TSIS 01.pdf
MS Forms for answers
forms.cloud.microsoft
TSIS #01 Submission Guide 1.pdf
tsis01-template 1.zip
```

## Complete response

The answer was in Russian. The text is copied as it is (only the bold markdown marks are removed).

```
Dizzy, прочитал оба PDF и шаблон. Объём большой, срок сегодня до 23:59 (UTC+5).

План:
1. Создаю публичный репозиторий tsis01-24B032038 из шаблона.
2. Сайт делаю в Bolt на бесплатных токенах: простой HTML/CSS/JS, языки kk/ru/en, все метки data-testid и data-section из гайда.
3. Дорабатываю сайт и пишу все docs, csv, диаграммы и 6+ AI-обменов (только настоящие).
4. Заливаю на InfinityFree по HTTPS (защищённое соединение) и проверяю сайт в браузере.
5. Собираю 01_Report.pdf, 03_AI_Evidence.pdf, 04_Demo.txt и 05_presentation.pptx.
6. Ставлю тег v1.0 и даю тебе готовые ответы для MS Forms.

Что можешь сделать только ты:
- Факты о себе. Выдумывать нельзя, за ложные данные в задании штраф.
- Пароль на InfinityFree вводишь сам.
- Ручной тест сайта с живым человеком.

Сначала несколько вопросов.
```

Then it asked four questions in a form:

```
1. Факты о тебе для сайта. Напиши коротко: 1) школа: название, город, год выпуска; 2) специальность в KBTU: Computing Technology and Software Engineering? курс? 3) хобби и интересы; 4) достижения (олимпиады, сертификаты, спорт); 5) внеучебная деятельность (клубы, волонтёрство); 6) планы на будущее (учёба, карьера); 7) проекты, которые можно показать (GitHub и т.п.). Чего нет — пиши «нет».
2. Какой контакт показывать на сайте? (Email + GitHub / Только GitHub / Форма + GitHub)
3. InfinityFree: аккаунт уже есть? (Создай в браузере / Уже есть / Создам сам)
4. Кто протестирует сайт вручную (живой человек)? И были ли настоящие checkpoints (проверки) с преподавателем по TSIS? Если не было, так и напишем.
```

My answers (my own words, they are the source of all facts on the site):

```
Школа: Алматы облысы, Боролдай кенті, Жайнақ ықшам ауданы 40шы орта мектеп. 2024года выпуска. Информационные системы. курс 3. хобби робототехника, достижение школьные олимпиады по робототехнике и информатике. внеучебная вот робототехника. учеба магистратура. работа в гугле. гитхабы ты знаешь мои, но не знаю что показать оттуда
d_sulubekov@kbtu.kz
Создай в браузере
нет не было проверка скажи сам если это допустимо, а если нужен человек то попрошу друга
```

## Output used

- The work plan (order: repository, Bolt version, docs, hosting, package, tag).
- The idea to collect true facts first and to write "no checkpoints happened" honestly.
- The choice of a static site so that src/ can go to htdocs directly.

## Problems found

- The AI guessed my major as "Computing Technology and Software Engineering". This was wrong: my major is Information Systems. I corrected it in my answer.
- It is not allowed to say that the AI is the "other person" for manual testing, so I asked a friend (see 04_testing.md).

## Changes made

- I used my answers to write docs/01_requirements.md, docs/requirements.csv and docs/02_content_privacy.md.
- Contact method: only study email and GitHub, no phone.

## Verification sources

- Lesson 14 TSIS 01 slides (tasks T1 to T8, required content) and TSIS #01 Submission Guide (structure, markers, rules).
- My own facts.
