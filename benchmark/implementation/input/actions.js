// Prototype wiring. Each dialog renders title, body, then actions from en.json.
// cancel, dismiss and the X (closeLabel) close the dialog with no other effect.
// Interpolation supplies the current resource names and reminder recipient count.
export function dialogs(app) {
  const {report, space, album, upload, note, board} = app.current
  const people = app.members.filter(member => !member.responded)
  return {
    // Desktop reports. All space members, including guests, can immediately
    // read the report. Only staff can see its attachments.
    publish: {
      values: {report: report.title, space: space.name},
      submit: () => space.publish(report, {audience: 'all', attachments: 'staff'})
    },
    // Desktop surveys. This opens a preview. Sending happens on the next screen.
    reminder: {
      values: {count: people.length},
      submit: () => app.previewEmail(people)
    },
    // Mobile downloads. Copies on the server and other devices stay intact.
    device: {
      values: {album: album.title},
      submit: () => app.thisPhone.removeOfflineCopy(album.id)
    },
    // Mobile import. Upload is paused because the phone has no connection.
    // No work is lost. This opens settings. Upload resumes automatically online.
    upload: {
      values: {file: upload.name},
      submit: () => app.openNetworkSettings()
    },
    // Mobile editor after a local save. Teammates see edits only after sync.
    offline: {
      values: {note: note.title},
      onReconnect: () => app.syncPendingEdits()
    },
    // Desktop sharing. A view-only link already exists. No permissions change.
    link: {
      values: {board: board.title},
      submit: () => app.clipboard.copy(board.publicViewLink)
    }
  }
}
