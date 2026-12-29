# Better Microcopy

A writing skill for coding agents. It helps people tell what a button will do before they press it.

![Before, a rename dialog explains the name field and says Save changes. After, it keeps the selected name, removes the explanation and says Rename.](examples/rename.png)

## Use it

Give your agent [SKILL.md](skills/better-microcopy/SKILL.md), or paste [the plain-text instructions](prompt.md) above your request. Both contain the same writing rules. The skill itself needs no scripts, dependencies or API keys.

> Use Better Microcopy to review this dialog. Check what the button actually does. Edit only the UI text, preserve the existing actions, and flag any behavior you can’t verify.

To install it, run this in your project.

```sh
npx skills add rileycx/better-microcopy
```

Choose your agent when prompted. You can also put just SKILL.md in a folder named `better-microcopy` in your agent’s skills directory. See the [Skills CLI](https://skills.sh/docs/cli).

## Try the opposite edit

Four customers are selected. **Export** sends all 280 matches, including a hidden column. The team has decided to add a confirmation. What should it say?

![Before, four rows are checked beside Export. After, the confirmation names all 280 customers, the hidden Email column, and the download link’s expiry.](examples/export.png)

Cover the body and read the title and controls. What could someone still misunderstand? A rename field often needs no explanation. Hidden data leaving a workspace deserves one.

Both illustrations use [actual assisted answers](benchmark/answers/sonnet-final.json) from cases 13 and 17. The starting screens show the product problem. The [benchmark](benchmark/README.md) compares assisted and unassisted answers.

## How we tested it

We reviewed [100 desktop web screens and 100 iOS screens](research/README.md) on Mobbin. Search relevance determined the sample. The [writing references](SOURCES.md) credit the practitioners, books and design systems behind the review.

On 24 English tasks across three models, two AI reviewers accepted 61 of 72 answers without the skill and 71 of 72 with it. A [one-sentence prompt](benchmark/short/prompt.md) also did well, with 69 of 72 accepted in a separate review. We revised the skill on these cases. The [benchmark](benchmark/README.md) includes every answer, the one regression and offline scoring. A [separate code exercise](benchmark/implementation/README.md) checks six dialogs in localization files.

## Contribute a case

Describe the screen and the actual outcome. Change one fact in a second version. Keep the predictions a reader should make separate from the prompt. Use invented data and omit private screenshots.

Edit SKILL.md, refresh prompt.md from its body, and run `python3 check.py`. Keep tested versions in the benchmark unchanged so earlier results remain auditable.

## License

[Zero-Clause BSD (0BSD)](LICENSE). You can use, modify, and redistribute this project, including commercially, without attribution. Third-party materials linked in the research and credits retain their own terms.
