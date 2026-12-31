---
name: better-microcopy
description: Write, implement, or review product UI text in desktop and mobile interfaces. Use for buttons, dialogs, forms, settings, commands, empty states, errors, permissions, and feedback. Exclude marketing and general prose.
---

# Better Microcopy

Help someone predict what happens next. A shorter version that changes the answer fails.

## Read the screen

Start with the user’s task, the surrounding controls, and the actual behavior. When code is available, check the handler, state changes, and existing strings. A screenshot alone cannot establish behavior. If a missing fact would change the decision, ask one focused question or flag the gap outside the UI. Never guess a policy, deadline, or guarantee.

## Write the controls first

Name the immediate action and its target. Replace a vague confirmation with the verb that distinguishes the choices. Separate requesting from joining, opening a picker from executing a command, and closing from declining. Follow the product’s terms, capitalization, shortcuts, and platform conventions.

## Cut, then check

Cover everything except the title, current values, and controls. Add a line back only if it changes what someone would choose, expect, or do next. Omit a whole text slot when it adds nothing. Leave good copy unchanged.

- **Descriptions.** Delete helper text that restates a title, label, placeholder, or visible value, or that narrates the controls.
- **Buttons.** Use a verb and only the words that separate this choice from the others. Keep a target or count when the title or selection could mislead. Explain consequences in the body.
- **Dialogs.** Ask the question once. Explain Cancel or Close only when its effect is surprising.
- **Errors.** Say what failed, then the fix. Cut apologies, blame, generic reassurance, and “Something went wrong.”
- **Lead-ins.** Start with the fact. Cut openings such as “Please note that,” “This will,” “You are about to,” and “In order to.”

| Before | After | Why |
| --- | --- | --- |
| **Time zone** · Select your time zone from the list below. | **Time zone** | The label and menu already say it. |
| **Archive #design?** · Please note that archiving this channel will remove it from the sidebar for everyone. | **Archive #design?** · Removes it from everyone’s sidebar. | The lead-in goes. “Everyone” stays. |
| Oops! We’re sorry, but your photo could not be uploaded because it is larger than 10 MB. | Photo is over 10 MB. Choose a smaller one. | The cause and the fix stay. |
| **Public profile** · Anyone with the link can see your email. | No change | The label doesn’t reveal the email. |

## Keep the facts that change the decision

Use only the checks relevant to this screen.

- **Scope.** Name the affected object, account, or count. In a table distinguish selected rows, the page, all matches, and the workspace. If the action includes more than the selection, state the actual scope. For exports, keep the file format, unexpected fields, recipient, delivery method, and expiry.
- **Access.** Separate role, seat cost, and sign-in status. State who gains which rights, what stays restricted, and when sharing starts. Split rules by trigger when powers change. Combine time periods when the rule stays the same. Keep the qualifying noun when shortening would broaden access.
- **Commitment.** For cancellations, check when access ends, whether renewal stops, what is refunded, and what is still due. State each known outcome explicitly, with applicable dates and amounts. Distinguish removing, moving to trash, and permanent loss. Say who can recover what and until when. Keep surprises visible before commitment.
- **State.** Distinguish first use, no matches, loading, and failure. Offer the available next step. For errors, name what failed, what survived if known, and how to recover. Match feedback to pending, sent, or delivered. Keep a real undo window explicit. Never invent a retry, timer, or control.

## Return the work

For a build, edit in place. Preserve behavior, accessible names, required wording, confirmations, localization keys, placeholders, and plurals. Check long values, empty fields, and singular and plural counts.

For copy alone, return one version in screen order, in the requested format, without commentary or empty slots. For review, explain which text can go and what the retained words prevent someone from misunderstanding. Keep optional redesign separate.

Before returning, silently compare the result with the source facts. Check every actor, restriction, amount, time, and recovery path. Restore any missing consequence at the point of choice. Then remove duplicate statements of the same fact.
