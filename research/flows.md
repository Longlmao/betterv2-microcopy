# Initial product references

These notes come from the original December 2026 research brief. Line numbers on active branches can move. For the writing books and articles, see [Sources](../SOURCES.md).

This is a purposive sample of public English-language materials. Five entries use app source or string catalogs. The other 17 use first-party instructions. Quoted fragments are labels or strings. The interpretation after each observation is ours. A catalog shows available text, and a help page describes a flow. Neither proves what every user sees in a current build. The sample supports hypotheses for testing, not a ranking or a universal word limit.

## Invitations and membership

- **[Slack](https://slack.com/help/articles/212675257-Join-a-Slack-workspace)** · The workspace list uses “Join” beside a name. The invitation email uses “Join Now”. A nearby object can make a short verb sufficient.
- **[Signal Desktop](https://github.com/signalapp/Signal-Desktop/blob/main/_locales/en/messages.json#L5620-L5670)** · App strings. Direct entry and approval have separate prompts. State when profile information becomes visible, especially if that happens before approval.
- **[Bitwarden](https://github.com/bitwarden/clients/blob/main/apps/web/src/locales/en/messages.json#L7713-L7838)** · App strings. “Invitation accepted” and “You can now access this organization” describe different facts. On failure, one variant directs the reader to an admin for a new invite. Match each state to the next available action.
- **[Linear](https://linear.app/docs/invite-members)** · “Invite and assign…” describes a combined operation. “Send invites” commits the invitation form. Preserve the side effect when a familiar action does more than usual.
- **[Notion](https://www.notion.com/help/create-delete-and-switch-workspaces)** · “Leave workspace” costs access to the content. An admin can add the person back. Distinguish losing access from destroying content.

## Scope, access and time

- **[Figma](https://help.figma.com/hc/en-us/articles/360040531773-Share-files-and-prototypes)** · “Only invited people” describes access. “Copy link” describes a clipboard action. Copying a URL alone says nothing about who can open it.
- **[Google Drive](https://support.google.com/a/users/answer/9310248?hl=en)** · “Viewer”, “Commenter” and “Editor” name levels of access. Show the selected role where it can be changed.
- **[Zoom](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0067794)** · “Assign and leave” combines handing over the host role with leaving. A generic “Continue” would hide half the result.
- **[Shortcuts for Mac](https://support.apple.com/en-ie/guide/shortcuts-mac/apd961a4fc65/mac)** · “Allow Once”, “Always Allow” and “Don’t Allow” put duration directly in the choice.
- **[Google Calendar](https://support.google.com/calendar/answer/37115?hl=en)** · “This event”, “This and following events” and “All events” are parallel scope options. Nouns work when the surrounding prompt already supplies the verb.
- **[Stripe Dashboard](https://docs.stripe.com/billing/subscriptions/cancel)** · “Cancel subscription” appears before and after timing and refund choices. Keep the selected date and refund visible. A repeated label can be useful at commitment.

## Files, deletion and recovery

- **[Zed](https://github.com/zed-industries/zed/blob/main/crates/workspace/src/pane.rs#L1853-L1868)** · App source. “Save all”, “Discard all” and “Cancel” distinguish three outcomes. Cancel stops closing. Discard closes without saving.
- **[VS Code](https://github.com/microsoft/vscode/blob/main/src/vs/workbench/services/dialogs/browser/abstractFileDialogService.ts#L174-L200)** · App source. The prompt switches from a filename to a count and list. “Save” becomes “Save All”. Check singular, plural and long names.
- **[GitHub Desktop](https://github.com/desktop/desktop/blob/development/app/src/ui/discard-changes/discard-changes-dialog.tsx)** · App source. The dialog identifies files and explains recovery from the platform’s trash. Replace generic warnings with verified recovery facts.
- **[GitHub on the web](https://docs.github.com/en/repositories/creating-and-managing-repositories/deleting-a-repository)** · Repository deletion includes a review of consequences and a typed name check. Preserve deliberate checks when editing surrounding text.
- **[Dropbox](https://help.dropbox.com/share/leave-shared-folder)** · A cautionary example. “Delete” appears in temporary folder removal, while “Remove me” appears in permanent departure. Short labels alone can leave permanence unclear.
- **[iPhone](https://support.apple.com/en-mt/guide/iphone/iph248b543ca/27/ios/27)** · “Remove from Home Screen” keeps the app available. “Delete App” removes the app. Keep the longer label when it identifies what survives.

## Utilities and feedback

- **[Raycast](https://manual.raycast.com/clipboard-history)** · “Paste as…” leads to a format choice. “Paste as Plain Text” names a specific operation. Follow the host’s convention for a command that requires input.
- **[Alfred](https://www.alfredapp.com/help/features/clipboard/)** · The clear command offers recent time windows or the full history. Put the range in the choice instead of explaining every option in advance.
- **[Voice Memos](https://support.apple.com/guide/voice-memos/edit-a-recording-vmac7e39c22e/mac)** · “Save as New Recording” keeps both versions. “Save Recording” overwrites. Check whether a reader can tell which action preserves the original.
- **[Gmail](https://support.google.com/mail/answer/2819488?hl=en)** · “Message sent” sits beside “Undo” and “View message”. Status can be brief when the recovery action is available. Only promise undo during a real cancellation window.
- **[Excalidraw](https://github.com/excalidraw/excalidraw/blob/master/packages/excalidraw/locales/en.json#L509-L533)** · App strings. “Enter a valid URL” addresses the field. Public distribution and licensing belong to the submission decision. Give each fact a home.
