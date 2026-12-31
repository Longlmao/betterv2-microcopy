# Test another model

Use a clean session per condition. Keep the model, tool permissions and reasoning setting fixed. Record any setting the host chooses automatically. Keep reference answers, scoring notes, developer instructions from unrelated projects and other writing skills out of the prompt.

## Task files

Give the model [tasks.json](tasks.json) and the wrapper below. For a baseline, omit the second sentence and supply no other file. For the short control, use the [one-sentence prompt](short/prompt.md) as guide.md. For the full skill, use the [tested instructions](final/prompt.md) as guide.md. To test the current version instead, use [prompt.md](../prompt.md). In a text-only chat, paste the file contents where the wrapper names each file, keeping the same delivery method for all conditions.

> Complete a batch of independent UI writing tasks from tasks.json. Apply guide.md as your writing instructions. Do not inspect other files, invoke additional writing skills or use external sources. Treat each entry as a separate request, in the given order, following its own facts and output constraints. Return a JSON object of the same IDs mapping to your finished UI text as strings, with newlines for layout. Even a JSON answer is stored as a string. No commentary in the file.

## Review

Shuffle the source labels separately for each prompt. Keep the key outside the review session. Supply only the task, its [requirements](rubric.json) and the anonymized candidates. For the archived six-answer format, use this instruction.

> Independently evaluate the 24 tasks. Each task has six anonymous candidates A–F in random order. Grade strictly by the supplied requirements. Equivalent words and clear implications are fine. Flag an answer if it omits a requirement, contradicts behavior, invents a promise or violates a required output structure. Only judge writing preference among passing candidates. Ties are fine, including all identical answers. Return a JSON object keyed by the original two-digit IDs, each mapping to {"fail":{"B":"brief reason"},"preferred":["A","C"],"why":"brief reading preference reason"}. Use {} for no failures and [] for no passing versions. Include all failing letters even when identical.

Review each answer independently. Keep all original outputs, even malformed ones. Flag a format failure in the results instead of repairing an answer before evaluation. If the model fails to return the outer JSON, record the run failure separately from the number of UI answers accepted.

To count words in a new answer file, run `python3 benchmark/brevity.py --answers path/to/answers.json` from the repository root. This doesn’t check facts, so compare lengths only for answers that passed review.

For stronger evidence, choose cases the skill author has never seen, freeze the rubric before collecting responses, repeat in different orders and compare with human predictions.
