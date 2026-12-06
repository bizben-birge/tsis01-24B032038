## About this file

This file is built from ai/exchange-01.md ... exchange-06.md. Each exchange has the date, tool, model (when visible), stage, the exact prompt, the complete response, what I used, problems found, changes made and verification sources.

| No. | Stage | Tool | Model |
| --- | --- | --- | --- |
| 1 | planning | Claude (claude.ai) | Claude Opus 5.5 |
| 2 | implementation | Bolt (bolt.new), Bolt Agent Standard | not shown in Bolt |
| 3 | testing | Claude (claude.ai), agent with tools | Claude Opus 5.5 |
| 4 | debugging | Bolt (bolt.new) | not shown in Bolt |
| 5 | refactoring | Bolt (bolt.new) | not shown in Bolt |
| 6 | review | Claude (claude.ai), read-only review agent | Claude Opus 5.5 |

Collapsed Bolt blocks such as "5 actions taken" are file edits. Their result is in the repository history (each exchange names its commit).

My evaluation of the AI work: the AI was fast and followed the structure and the grader markers well. It was weak on truth and on Kazakh: it added one claim I never made and wrote my surname in two ways. Every fact and every Kazakh sentence needed my own check. The review agent found real accessibility and hosting problems that my static checker could not see, but two of its suggestions conflicted with course rules (empty alt text, renaming the repository), so I corrected them instead of copying them.
