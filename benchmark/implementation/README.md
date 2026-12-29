# Editing a product in place

After the writing benchmark, we froze the instructions and made a small new project. It has three desktop dialogs and three mobile dialogs. The [handlers](input/actions.js) define the action, while the [English strings](input/en.json) include several misleading labels. There is also a sharing dialog that already works.

Each of the three models edited its own clean copy twice in separate sessions. Both runs got the same [brief](brief.txt). The guided run also got SKILL.md with instructions to apply it. The [criteria](key.md) were written before any of these six sessions started. Only en.json was editable. All six copies of actions.js remained byte-for-byte identical to the input.

## What survived

All six files kept the keys, variables, one/other branches and accessible close label. All six made previewing an email distinct from sending it. The original sharing dialog survived verbatim in two of three runs in each condition. The particular model that changed it varied.

Run `python3 check.py` in this directory to replay the structural checks on all 36 dialog outputs. It also substitutes counts 1 and 7 in the supplied English plural pattern. This is a narrow fixture check. During development we also parsed the 192 individual strings across both exercises with FormatJS and rendered 288 dialog variants using counts 0, 1, 2, 7, 280 and 1,090. Use your app’s own localization library before shipping translations.

## What still needs a reviewer

An unblinded author review flagged three omissions under a conservative reading of the [criteria](key.md).

- [Sonnet without the skill](answers/sonnet-base.json) says teammates see edits after syncing. It omits the reconnect trigger. [With the skill](answers/sonnet-guided.json), the trigger is explicit.
- [Astra without the skill](answers/astra-base.json) and [Sonnet with the skill](answers/sonnet-guided.json) both say a paused upload will resume. Neither explicitly reassures the reader that existing progress is safe. “Resume” may be enough for some readers. The source confirms no work was lost.
- [Astra with the skill](answers/astra-guided.json) rewrites an adequate sharing dialog. [Neon without the skill](answers/neon-base.json) does too. Both versions remain accurate. [Neon with the skill](answers/neon-guided.json) leaves that dialog intact.

These examples are small and the semantic review was unblinded. We keep them separate from the main scores. To repeat the exercise, start each session with a fresh copy of input, provide only the brief and the relevant instructions, then compare its en.json with the criteria. Avoid showing any reference answers.
