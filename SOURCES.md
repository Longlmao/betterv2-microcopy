# What makes good microcopy?

A person looking at a button should be able to tell what will happen if they press it. Try that with **Export** beside four checked rows. Would you expect a file with 280 customers?

These are the references we used to review the writing rules. The examples and tests here are our own. We consulted the public excerpts and descriptions linked below. We haven’t reviewed the full paid books.

## Start with these three

**Des Traynor, [Writing an interface](https://www.intercom.com/blog/videos/writing-an-interface), Intercom.** Traynor asks who sees a message, what triggered it, and what they can do next. Apply that to a failed save. If the button opens a comparison, call it **Compare versions**. If it immediately overwrites another person’s work, the reader needs a warning before pressing it. Try cases 19 and 20 in the [test prompts](benchmark/tasks.json).

**Torrey Podmajersky, [Strategic Writing for UX, chapter 5](https://www.oreilly.com/library/view/strategic-writing-for/9781492049388/stwux_ch05.xhtml), O’Reilly.** The editing sequence starts with purpose before concision. In our rename example, the paragraph explains an obvious field. In our export example, the body reveals that a hidden column will leave the workspace. Deleting both paragraphs would improve a word count and spoil one decision.

**Sarah Dunning Park, [On writing for deprecation](https://slack.design/articles/on-writing-for-deprecation/), Slack Design.** Park shows how the message changes before and after a feature disappears. Timing also matters in billing. Someone who cancels today needs to know when access ends, even when renewal stops immediately.

## When a specific screen is hard to write

| Question | Reference | Application |
| --- | --- | --- |
| Why is this table empty? | IBM Carbon, [Empty states](https://www.carbondesignsystem.com/building-blocks/core/patterns/empty-states) | A new team can create its first project. A team with 32 hidden projects can clear its filters. |
| What if the cause is unknown? | Atlassian, [Error messages](https://atlassian.design/guidelines/voiceAndTone/writing-error-messages/) | Report the failed action. Offer the recovery path the product actually supports. Leave out a guessed network diagnosis. |
| Can the person fix it here? | GOV.UK Design System, [Error message](https://design-system.service.gov.uk/components/error-message/) | Explain what to enter when the value is wrong. Missing permission calls for a different next step. |
| Can we lose a sentence? | Microsoft, [Confirmations](https://learn.microsoft.com/en-us/windows/win32/uxguide/mess-confirm) | Check the title and button together for repetition. Keep unexpected consequences visible. This is older Windows guidance, cited for its discussion of wording. |

## Two books for a broader view

- Kinneret Yifrah’s [Microcopy: The Complete Guide](https://www.microcopybook.com/) organizes examples by interface moment. Look at field hints and error messages together. A well-placed file limit can prevent an upload error.
- Michael J. Metts and Andy Welfle’s [Writing Is Designing](https://rosenfeldmedia.com/books/writing-is-designing/) includes a public Q&A and chapter sample. One practical implication is to review the words while the interaction can still change. When a label cannot explain the action, flag the design question separately.

## Where the original questions came from

The initial product study used [Apple’s alert guidance](https://developer.apple.com/design/human-interface-guidelines/alerts) and [Adobe Spectrum’s standard dialog guidance](https://spectrum.adobe.com/web/rsp/components/standard-dialog) to ask what belongs in a dialog’s body. [Signal Desktop’s strings](https://github.com/signalapp/Signal-Desktop/blob/main/_locales/en/messages.json#L5620-L5670) supplied a useful distinction between joining and asking to join. Both flows can expose profile details, even when one requires approval.

The [original 22 product examples](research/flows.md) include the first-party documentation and source catalogs behind these cases. Product-specific behavior stays with each example.

## What we checked ourselves

[Mobbin](https://mobbin.com/) provided the screen library for our [desktop and mobile observations](research/README.md). We looked at 100 desktop web screens and 100 iOS screens. The sample shows how products communicate decisions. It cannot tell us what their code does or whether people understood them.

The [benchmark](benchmark/README.md) checks how well model answers retain supplied facts. For a human check, hide the answer key, ask someone how many records they expect to export and which fields will be included, then compare their prediction with the behavior. A preference vote answers a different question.
