# Does the copy keep the facts?

Each model answered the same 24 English prompts with and without Better Microcopy. Two AI reviewers independently checked anonymous answers against a [case-by-case key](rubric.json). An answer counts only if both reviewers accepted it.

| Model and environment | Without | With | Gained | Lost |
| --- | ---: | ---: | ---: | ---: |
| Claude Sonnet 5.6 · Claude Agent | 17/24 | 24/24 | 7 | 0 |
| Gemini 4 Neon High · Antigravity | 22/24 | 23/24 | 2 | 1 |
| GPT-6.3 Astra · Codex | 22/24 | 24/24 | 2 | 0 |
| All responses | 61/72 | 71/72 | 11 | 1 |

“Gained” means the same model failed a case without the skill and passed with it. “Lost” is the reverse. Sixty pairs passed in both conditions. The cases are shared across models, so 72 responses represent 24 tasks.

## Where it made no difference

Of the 72 baseline and guided pairs, 23 were byte-for-byte identical as answer strings. All three models removed the unnecessary rename paragraph in case 13 even without the skill. All three also preserved the finished dialog in case 14. The rename illustration teaches an editing principle. It offers no evidence of a model improvement.

## The one regression

On case 17, [Gemini](answers/neon-final.json) wrote “Ignores the 4 selected rows and exports every matching customer across all pages”. One reviewer thought the checked rows would be excluded. The other accepted it. Safer wording for this specific behavior would be **All 280 matching customers will be exported, including the 4 selected.**

The reviewers disagreed on three baseline responses and one guided response. Requiring just one acceptance would give 64/72 and 72/72. Reviewers also picked favorites, with ties allowed. Those votes were excluded from the factual scores.

## Would one sentence do?

We gave three new sessions the same tasks with [one sentence](short/prompt.md) as the entire editing guide.

> Write clear, concise interface copy that tells people what happens next, preserves every fact they need to decide or recover, and adds nothing unsupported.

We shuffled these new answers with the saved full-skill answers. Two fresh reviewer sessions applied the same rubric.

| Model | One sentence | Full skill regraded |
| --- | ---: | ---: |
| Claude Sonnet 5.6 | 21/24 | 24/24 |
| Gemini 4 Neon High | 24/24 | 24/24 |
| GPT-6.3 Astra | 24/24 | 24/24 |
| All responses | 69/72 | 72/72 |

A short instruction covered most cases. All three differences came from Sonnet. Its [short-prompt answers](answers/sonnet-short.json) said sent when delivery was confirmed in case 12 and dropped the CSV format in cases 17 and 18.

The same Gemini export that split reviewers in the first comparison passed this time. The answer itself never changed. This shows how a single judgment can move the total. Keep the original 71/72 result alongside the new one. These are two readings of the same guided answers, not two independent runs of the skill.

## Did it cut words?

The fact scores say nothing about length, so a wordy answer can pass. [brevity.py](brevity.py) counts words only where both answers in a pair passed both reviewers. It skips case 21, a JSON file, and case 22, a question to the developer. It also ignores the close icon’s accessible name, which isn’t visible.

| Model | Pairs | Without | With | Shorter | Longer |
| --- | ---: | ---: | ---: | ---: | ---: |
| Claude Sonnet 5.6 | 15 | 339 | 331 | 4 | 1 |
| Gemini 4 Neon High | 19 | 543 | 513 | 10 | 4 |
| GPT-6.3 Astra | 20 | 531 | 526 | 4 | 6 |
| All pairs | 54 | 1,413 | 1,370 | 18 | 11 |

These are the original instructions. The current SKILL.md adds a cutting pass. It [tied with the original](trim/README.md) in a smaller Claude-only test.

The script also flags stock lead-ins and body sentences that only repeat an earlier line. No saved answer triggers either flag, so they can catch a regression but can’t show an improvement here. Fewer words is only better when the facts pass.

## What changed during development

We first ran a [draft](draft/prompt.md) against the same prompts. Both reviewers accepted 69/72. Sonnet omitted CSV on two exports and omitted the renewal outcome on one cancellation. The [tested revision](final/prompt.md) calls out formats and separates renewal, refunds, access and outstanding charges. It also revises guidance on restrictions and repetition. Sonnet recovered those three details on the next run. Multiple rules changed and each run sampled a new answer, so we cannot isolate which edit helped.

The [implementation exercise](implementation/README.md) is separate. It tests how models edit actual localization files against handlers on six new examples, including a no-change control.

## Reproduce the calculation

From the repository root, with Python 3.9 or later, run

```sh
python3 benchmark/score.py
python3 benchmark/score.py --blind final > review.json
python3 benchmark/brevity.py
python3 benchmark/implementation/check.py
```

The first command reads the saved judgments. The second recreates the exact anonymous packet for a new reader. Use `--blind draft` for the first round or `--blind short` for the one-sentence comparison. The third counts words. The scripts run offline and make no model calls.

## Repeat the experiment

[Run another model](RUN.md) with the same prompts and reviewer instructions. Keep new answers outside the [archive](answers). Each round uses two independent reviewers. They see the product facts, rubric and six answers with the letters randomized separately for every task.

## Audit trail and limits

- December 2026. Three models, four writing conditions, one batch of 24 per session, 288 answers in twelve sessions. The draft and final rounds share the same baseline files. The short-prompt comparison reuses the final outputs. Each head-to-head comparison uses 144 answers. Raw filenames use sonnet, neon and astra for models, and base, skill, final and short for conditions.
- [Draft map](draft/private-map.json), [reviewer 1](draft/judge1.json), [reviewer 2](draft/judge2.json). [Final map](final/private-map.json), [reviewer 1](final/judge1.json), [reviewer 2](final/judge2.json). [Short-prompt map](short/private-map.json), [reviewer 1](short/judge1.json), [reviewer 2](short/judge2.json). Reviewer 1 used Claude Sonnet 5.6 and reviewer 2 used GPT-6.3 Astra. Both families also wrote answers. Reviewers had no labels, though writing style can reveal a source.
- The key was written after some baseline answers existed. The same cases informed revisions. Batching can let one example influence another. No result estimates user comprehension, automatic skill discovery or performance in other languages. These are development checks, with no claim of statistical significance.
- The [earlier study](../evals/method.md) tested a different draft on one model. Its scores are separate.

## Run a human reading test

```sh
python3 benchmark/readers.py ../reading-round
```

This creates twelve anonymous Markdown forms and a separate facilitator key. Give each reader one form. Each has one case from each of eleven pairs. The twelve forms together show every model and condition once per case. Cases 21 and 22 exercise a developer format and a clarification question, so the reader forms omit them.

Ask for predictions before discussing preferences. Compare the prediction to the relevant facts in the key, marking each as correct, uncertain or contradicted. A reader who correctly identifies missing information has exposed a writing problem. Keep the key private until responses are recorded. Use fresh readers for repeated rounds. A single round provides one observation per candidate and cannot establish a population preference.
