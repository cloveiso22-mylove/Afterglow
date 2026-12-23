# Changelog

## Keep follow-ups during quiet hours

The previous instructions told Muse to wait when a user seemed focused. Muse could interpret a class or study session as a reason to skip recording an event. The revised instructions separate saving a follow-up from deciding when to send it.

For example, if you mention tomorrow's exam during quiet hours and have enabled pre-exam encouragement, Muse should save that follow-up immediately. A later check can send it when due, even if you are still studying and have sent no new messages. If the exam has already started, Muse should skip the late encouragement.

### What changed

- **Contact preferences.** Studying, attending class, working, and silence no longer trigger a blanket delay. Quiet hours and explicit requests for quiet defer outreach. A full pause still stops collection.
- **Saving follow-ups.** Muse must save and read back eligible stages before advancing its position in a conversation. If a read or write fails, it must leave the affected message available for retry. Repeated checks reuse the same event and stage keys.
- **Scheduled checks.** Each check considers saved follow-ups even without new messages. Sending a link or deciding to stay quiet leaves unrelated follow-ups intact.
- **Recovery.** On explicit request, Muse can review a specified interval of authorized conversations for missed events. It must skip resolved, uncertain, or already handled stages. Recovery sends nothing and preserves the current read position.
- **Diagnostics.** The latest check records changes to pending items separately from the delivery decision. This helps distinguish an empty queue from a decision to wait.

### Verification

The [multi-run check](docs/acceptance.md#multi-run-check) follows one event from the first conversation through a quiet check, delivery, and a repeat check. The [local checker](tools/check_pending.py) verifies the bundle and checks redacted observations for missing records, premature delivery, and duplicates.

Local package checks and synthetic tests passed. This revision still needs verification in Muse using saved state across runs and an actual delivery receipt.

### Existing installations

Updating this repository does not change an installed copy. Back up the existing skill before applying the [updated bundle](Afterglow.txt). Preserve private state and preferences. Check that the scheduled task reads the updated skill. Review older omissions separately if needed.
