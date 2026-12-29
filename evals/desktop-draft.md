---
name: trim-ui-copy
description: Write or review interface text while building or editing product screens, including desktop and mobile dialogs, commands, settings, permissions, errors, empty states and feedback. Use for UI decisions and recovery, excluding marketing and general prose.
---

# Trim UI copy

Cover the body. Read the title, current values and controls. What could someone still misunderstand about the choice? Restore only what answers that question. If the screen already works, leave it alone.

## Establish the outcome

Read the surrounding UI and product facts. When code is available, trace the relevant handler, state transition and existing strings. A screenshot alone cannot establish behavior. Flag a decision-changing unknown separately instead of inventing a promise.

Write the actions first. Name what this click does. Distinguish starting a request from gaining access, opening a picker from applying a command, and dismissing from rejecting. Follow local conventions. Put the difference between choices in their labels where possible.

## Check the working context

- In tables and bulk actions, distinguish selected rows, this page, all matches and the entire workspace. Check what a blank filter includes. For exports, preserve unexpected columns, recipients, delivery method, limits and link expiry.
- In team settings, separate a role’s powers from seat cost and sign-in status. Keep exceptions, inherited access and who can restore data. Preserve typed confirmations and acknowledgments.
- In command palettes, keep the target and shortcut clear. Distinguish acting on a cell from acting on its row. In layered UI, check whether a toast duplicates an inline error or a system prompt covers the only explanation.

## Decide what earns space

- Keep the affected account, object, count or range clear. Let visible selections carry scope. Include unexpected effects on related items, other people or outstanding obligations.
- Tie each permission or deadline to its trigger. Separate what happens now from what happens on approval, suspension, departure or expiry. If the same actor gains different powers at different times, give each trigger its own line. Keep material consequences visible before commitment.
- Distinguish stopping renewal, ending access and blocking payment. Preserve known dates, refunds and remaining charges. Distinguish removal from a list, recoverable deletion and permanent erasure.
- For empty states, check whether the list is new, filtered, unavailable or still loading. Offer the action that addresses that state. For errors, identify what failed, what was saved if known and the available fix. For feedback, match the actual delivery state and recovery window. Never invent a control, countdown or retry.
- Delete repeated questions, instructions that narrate controls and generic reassurance. A title and controls can be enough. Preserve accessible names, required disclosures, product terms, localization variables and plurals. Test long values and the empty field.

## Deliver

For a build, apply copy in place without changing behavior. For copy alone, return one version in screen order. Omit unused slots and commentary. For review, identify what can go and which misunderstanding the remaining words prevent. Keep optional redesign separate.

Read it once as the person deciding. Can they predict who gets what, when, and whether they can reverse it? If shortening changes an answer, restore the fact.
