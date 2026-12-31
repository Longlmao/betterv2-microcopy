# Does the cutting pass cut more?

Not on these tests. The original skill and this fork's version tied.

We wrote [12 tasks](tasks.json) with bloated copy: settings, field hints, tooltips, a permission prompt, errors, and dialogs. Tasks 08 and 09 already work and should stay as they are. The [rules](rubric.json) list the facts to keep and the text to cut. Tasks, rules, and scoring were committed before any answer was written.

Claude Sonnet 5.6 answered all 12 in three separate sessions per skill. Two blind reviewers, Claude Sonnet 5.6 and Claude Opus 5.6, graded shuffled answers.

| Skill | Facts kept | Answers with leftover bloat | Words, runs 1 to 3 | Total |
| --- | ---: | ---: | ---: | ---: |
| [Original](../final/prompt.md) | 36/36 | 0 | 191, 187, 199 | 577 |
| [With the cutting pass](new-prompt.md) | 36/36 | 0 | 192, 192, 191 | 575 |

Every answer passed, so these tasks can't separate the two versions. There was no run without a skill, so they also don't show that either one helps.

## The original 24 tasks

We also ran the [24 original tasks](../tasks.json) twice per skill with the same model and reviewers. The original kept the facts in 47 of 48 answers and the new version in 46 of 48. On the 20 tasks where all four answers passed, the new version used 843 words against 884, about 5% fewer. The two runs of the original differed from each other by about as much. [Raw answers and grades](../rerun).

## Limits

One model, small samples, and AI reviewers from the same family. The same author wrote the cutting pass and the 12 tasks. The 24 original tasks were used to develop the original skill.

## Check it

```sh
python3 benchmark/trim/score.py
python3 benchmark/trim/score.py --blind > review.json
```
