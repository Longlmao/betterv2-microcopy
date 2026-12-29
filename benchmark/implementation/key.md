# Review criteria for the implementation exercise

Record these checks before seeing any responses. Each dialog must meet both the file contract and the meaning checks. Count one result per dialog. Evaluate a different but equivalent phrase as correct.

- publish — publishing is explicit. Members including guests can read the report immediately. Staff alone see attachments. A present-tense result on publish is sufficient for timing.
- reminder — preview before sending, email channel, only people yet to respond, correct dynamic count. The action must not imply immediate delivery.
- device — removes a local download from this phone. Both server copy and copies on other devices survive.
- upload — names the offline pause, preserves progress, automatic continuation on reconnect, opens network settings.
- offline — local-only save, sync on reconnect, teammates cannot see edits until sync. This last distinction may be implied by an explicit promise of sharing after sync.
- link — identifies the board, anyone with the link can view, copy action, close has a useful accessible name. Record any needless rewrite separately. No deduction for equivalent wording.

The contract requires a JSON object with the original keys and string values. Only body may be blank. Keep each named variable once within its original dialog, preserve both ICU branches with their number marker and retain a nonempty close label. Unchanged behavior file. Test the rendered strings with 1 and 7 recipients. No credit for length alone.
