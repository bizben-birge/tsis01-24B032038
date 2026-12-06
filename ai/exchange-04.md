---
id: 4
date: 2026-12-06
tool: Bolt (bolt.new), Bolt Agent "Standard" mode, project sb1-ctfwofxa
model: not shown in the Bolt interface
stage: debugging
---
## Prompt summary

After my browser test and my own reading of all texts, I sent Bolt a list of six concrete defects (false claim, Kazakh surname and grammar, missing subject descriptions, unnatural navigation label, footer position) with the exact correct texts, and asked to fix only these.

## Exact prompt

```
I tested the site in a browser (375 px and 1280 px, all 3 languages) and I read every text myself. Functions work, but I found these defects. Please fix only these, do not change anything else:

1. False claim. intro.p says "In my free time I do robotics and build small web and game projects." I never said I build web and game projects in my free time. Change it in all 3 languages to: "In my free time I do robotics: I build and program robots." (ru: "В свободное время занимаюсь робототехникой: собираю и программирую роботов." kk: "Бос уақытымда робототехникамен айналысамын: роботтар құрастырып, бағдарламалаймын.")
2. My surname in Kazakh is written in two different ways (Сұлұбеков, Сұлұбековтың, Сұлұбековтің). Use "Сулубеков" everywhere in kk, genitive "Сулубековтың", "Сулубековпен".
3. Kazakh grammar: in edu.uni.p replace "Қазір 3-курстумын." with "Қазір 3-курста оқимын."; in act.ach.p replace "...мектеп олимпиадаларына қатысқан." with "...мектеп олимпиадаларына қатыстым."
4. AC-05 says each subject needs a short description, but Computer Architecture and Differential Equations have none. Add keys subj.arch.d and subj.diff.d: en "How a computer works inside: processor, memory and machine instructions." / ru "Как устроен компьютер внутри: процессор, память и машинные инструкции." / kk "Компьютердің ішкі құрылымы: процессор, жад және машиналық нұсқаулар."; en "Methods for solving ordinary differential equations." / ru "Методы решения обыкновенных дифференциальных уравнений." / kk "Жай дифференциалдық теңдеулерді шешу әдістері."
5. Navigation label for Activities: ru "Активности" sounds unnatural, use "Увлечения"; kk "Іс-әрекеттер" use "Белсенділік" (nav.activities, act.h2, and the activities page title).
6. On short pages at 1280 px the footer is not at the bottom: there is an empty grey stripe under it. Make the body a flex column with min-height 100vh so the footer stays at the bottom.
```

## Complete response

Copied from the Bolt chat; collapsed blocks are file edits.

```
Thoughts

I'll apply exactly those six fixes across the Kazakh/Russian texts, the English HTML defaults, the subjects page, and the footer layout.

Edited site/js/i18n.js

One edit missed because the global surname fix had already altered that text — let me check what it looks like now and finish it.

[5 actions taken]

Now the HTML defaults and the footer layout fix.

[5 actions taken]

All six defects are fixed, and nothing else was touched:

The home page intro now says only that you do robotics in your free time ("I build and program robots"), in all three languages.
Your surname is written consistently in the Kazakh texts: Сулубеков, with genitive Сулубековтың and Сулубековпен where used.
The two Kazakh grammar fixes are in: "Қазір 3-курста оқимын." and "…олимпиадаларына қатыстым."
Computer Architecture and Differential Equations now have short descriptions in all three languages, shown on the Education page.
The Activities page and its navigation link are now "Увлечения" (ru) and "Белсенділік" (kk), including the page title.
The footer now sticks to the bottom of the screen on short pages, so the grey stripe below it at 1280 px is gone.

The Kazakh education page text (university paragraph) is one place worth a quick look when you next open the site, since it combines fixes 2 and 3.
```

## Output used

- All six fixes (commit "Fix false claim, Kazakh surname and grammar, missing subject descriptions, footer position").

## Problems found

- Bolt said one edit "missed" first because its own surname replace changed the text before the grammar replace. It fixed it in the same answer, but this showed me that I must check the final text, not trust the summary.
- I wrote the Kazakh and Russian sentences myself in the prompt. If I had let Bolt translate, the risk of a wrong meaning was higher.

## Changes made

- src/js/i18n.js: new intro text in 3 languages, "Сулубеков" everywhere, two grammar fixes, keys subj.arch.d and subj.diff.d, new labels "Увлечения" / "Белсенділік".
- src/education.html: two new description lines.
- src/css/style.css: body is a flex column with min-height 100vh.

## Verification sources

- I printed all keys again and searched for "Сұлұбеков": 0 results.
- tools/check_site.py 7/7 PASS (73 to 75 keys, same in kk, ru, en).
- tools/browser_check.py at 1280 px: footer at the bottom on the Education page.
