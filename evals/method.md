# Study protocol · 28 December 2026

Each of the six pairs changes one product fact. The cases are synthetic. The first two inputs and baseline outputs were carried over from the first run. Ten further unassisted runs finished before the first skill draft. Each was a fresh Codex agent without parent history, using the same inherited model and settings (GPT-6.3 Astra, medium reasoning), one answer per condition. The baseline prefix was “Use no tools or skills. Respond directly to this prompt.” The complete numbered prompt followed inline.

For assisted runs, a fresh agent read only the numbered prompt and the draft skill from disk. The wrapper asked it to apply the skill and return the requested output only. This tests explicit use. File delivery and wrapper differed from baseline. The separate rename control was added afterward and run only with the skill. It preserved the original dialog. No automatic discovery, other models, production actions or human preferences were tested.

Give readers only reader.md. Record predictions before comparing, then use facilitator.md and scoring.md. The reader file has shuffled case order and shuffled answer positions. No answer source labels are embedded. The reader sheet uses collapsible Markdown sections. Run additional readers in counterbalanced order to assess order effects. Keep ties. Do not describe this as proven improvement.

## Preliminary author review

Both conditions communicated the central outcome in all six pairs. Readability and ambiguity still need independent scoring.

- 01–02 · The draft makes the two access actions distinct. Both assisted versions still put suspension and departure in one sentence. The gated version separates sharing and approval by time.
- 03–04 · The new time labels expose the access change. In 04 the shorter “your drafts” relies on the opening line for saved scope. Test whether readers include unsaved work before accepting that wording.
- 05–06 · Only capitalization differs in the immediate command. Both picker versions rely on the stated ellipsis convention.
- 07–08 · The assisted recoverable action now names Trash. Both versions preserve permanent loss in 08. In 07 the baseline assumes the reader empties Trash, though the product does not specify who does it.
- 09–10 · Both preserve the separate invoice and refund rule. The assisted renewal label in 10 carries the billing decision.
- 11–12 · Both versions are identical in each case. The ten-second text is an initial state only. Check that a static delay does not become misleading as time passes.

Before release, require every material fact, check reader preference on verbose cases and verify relevant rendered flows, accessibility, discovery and portability. Installation, publication and licensing remain separate.

The assisted set used tested-draft.md. The subsequent desktop revision in [desktop-draft.md](desktop-draft.md) adds bulk scope, export delivery, role limits, confirmation checks and layered errors. It also separates powers by trigger. The earlier comparison does not evaluate those edits.

## Repeat on another agent

Use a clean context for each answer. Keep the model, reasoning settings, surrounding UI and prompt identical within a comparison. Disable unrelated writing instructions. Run the prompt alone, then in a new context with only the current skill body added. Use the same input delivery method for both. Keep the scoring key, original answers and research out of the session.

Record agent, model, date, skill revision, input ID, output and any corrections. Shuffle each pair of outputs before scoring. Check discovery separately with a product dialog task and a non-UI writing task. An agent that follows pasted instructions has demonstrated explicit use only.
