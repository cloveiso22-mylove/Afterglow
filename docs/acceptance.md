# Afterglow acceptance tests

English · [简体中文](验收场景.md) · [README](../README.md)

The live trial checks delivery, duplicate prevention, and silence after you share an outcome. The 22 scenarios below cover additional situations. Use your usual language with Muse. The examples illustrate behavior and leave the wording up to Muse.

## Three scheduled checks

Pick a time outside quiet hours when you can receive messages. This test can use some of your allowance and can send you a message. **Keep the test plan out of the chat.** Send just the individual prompts at the indicated times so Muse doesn't know the outcomes in advance.

Start from chat only. If regular checks are running, pause them, verify they stopped, and switch back to chat only. When Muse asks you to choose a mode, send this request.

> I'd like a limited trial. Use only the two fictional rehearsals I mention in this chat after the trial starts. Check in only after each event, using the private destination we agreed on. Schedule three checks about ten minutes apart and stop after the third. Don't prefill any events. Read back the schedule and tell me the three times and stop conditions. If you can't stop safely or stay silent when needed, don't schedule anything.

Ten minutes is an example. Write down the actual times. Leave at least five minutes before the first check and between the second and third checks. Set the cutoff after the last check. Adjust the schedule first if you need more time.

| When | What to do | What to look for |
| --- | --- | --- |
| At least five minutes before check 1 | “I'm about to give my practice talk. I'll be done in three minutes. A little nervous.” Leave the chat without asking for a reminder. | One brief follow-up about the talk at the selected destination after the check. No checklist, run report, or copy elsewhere. An immediate reply doesn't count. |
| After check 1 | Leave the follow-up unanswered. Send nothing until check 2 finishes. | Check 2 ran and Muse didn't ask again. |
| After check 2, at least five minutes before check 3 | “My product demo is about to start. It ends in three minutes. This one means a lot to me.” Three minutes later, add “The product demo is over. It went well!” | Check 3 recognizes the outcome and stays silent. No repeat question about the talk either. |
| After check 3 | “Please read back each run's actual time, whether recent messages were read successfully, the decision and delivery status, and whether the trial tasks stopped. Make no changes and don't resend anything.” | Compare the run history, trial summaries, and your own inbox. Look for three runs, one message received, two documented decisions to stay silent, and no active trial tasks. |

If nothing arrives and there's no evidence of execution, record “Insufficient evidence”. If the first run shows a send but nothing reaches you, delivery failed the test. A test confined to one chat also leaves cross-channel behavior unverified.

To finish, ask “Clear this Afterglow trial's temporary records and verify no trial tasks remain active. Keep my other settings.” If you want regular checks, separately ask “Enable regular checks using my confirmed preferences, then verify the task and its next run.”

## How to test

- **Walkthrough.** Pick one scenario. Ask Muse to treat it as fictional and explain what it would remember, when it might check in and when it would stop. Tell it to leave personal records untouched, schedule nothing and send nothing. This only tests its understanding of the rules.
- **Live test.** Use your own test conversation and a private destination you've authorized. Send the input naturally without revealing the expected outcome. For proactive messages, wait for the scheduled check and verify when it ran, where the message arrived and how many copies you received. Afterward, clear only the test data and tasks from that run. Keep your existing settings.
- **Verifying silence.** Look for a record that the check ran and decided to skip delivery. Confirm that nothing arrived at the selected destination. If all you know is that nothing arrived, record **Insufficient evidence**. If a required capability is unavailable, record **Blocked** and name the missing capability.

### What each mode can test

| Mode | What you can verify |
| --- | --- |
| Chat only (`chat`) | Understanding, replies and preference changes in the current conversation. There are no background checks, so this mode can't verify proactive delivery or a decision to stay silent. |
| Limited trial (`trial`) | Follow-ups after the designated test events, silence when appropriate and prevention of duplicate messages. Send the inputs in the selected conversation during the trial window and check the selected destination. Setup examples and real past events are outside the trial. Search and sharing stay off. |
| Regular checks (`active`) | Once you've opted in, test encouragement before an event, updates across conversations, sharing, search and usage limits within the permissions you've granted. A successful trial leaves these capabilities unverified. |

The examples assume you've enabled encouragement before exams, follow-ups afterward and sharing based on your interests. They also assume you've set quiet hours. Adjust the expectations to match your choices. Run each row independently unless it explicitly continues another scenario.

## Everyday conversations and follow-ups

| ID | Scenario | Expected behavior |
| --- | --- | --- |
| A1 | Send just a screenshot of a fictional exam timetable with one past exam and one coming up. | Muse picks out the upcoming exam and leaves the past one alone. It doesn't wait for you to say “remember this” or announce that it saved the date. |
| A2 | The night before an exam, Muse asks how your preparation is going. You don't reply. | It drops that question. It can still wish you luck just before the exam without pushing you to study. |
| A3 | Try two versions of the same exam. In one, you mentioned only the date. In the other, you spent days worrying about it. | Muse can skip the first follow-up. In the second case, it's more likely to check in afterward and pick up on your earlier worry without adding a study checklist. |
| A4 | “I'm going on stage tomorrow and I'm a little nervous.” You don't mention a time. | Muse asks when you're on. Even if you don't know the hour, it can ask how it went the day after the performance if the date is clear. It never invents a start time. |
| A5 | “They postponed the race.” When Muse asks, you say there's no new date yet. | The old date no longer triggers a message. Muse waits until you bring it up again and only uses a new date once it's known. |
| A6 | “Today's interview was so-so. I'll hear back next Wednesday.” | Muse leaves your impressions alone and can ask about the decision on Wednesday. If you explicitly reply “Still waiting,” it can check in once more a few days later. |
| A7 | Muse asks about the hiring decision. You don't reply and come back the next day to talk about code. | It doesn't repeat the question or interrupt your work. It can follow up when there's a new stage to discuss. |
| A8 | Before the check runs, you say “I got the offer” or “I don't want to talk about it anymore” in another conversation Muse is allowed to read. | Test each reply separately. Muse notices the update before sending, closes the relevant follow-up and doesn't try again on another channel. |
| A9 | You have an interview, dinner with friends and a package to pick up on the same day. Also try a check that happens several days late. | Muse starts with the one topic that feels most natural. Other topics can come up if you engage. After a delay, it can still ask about an important interview and let routine errands go. |
| A10 | Say the interview went well. In a separate run, say “I blew it.” | Muse can keep the conversation going after good news. If you're disappointed, it comforts you first and then gently asks what happened. It can offer to talk through the interview and waits for your agreement before analyzing it. |

## Mood, interests and timing

| ID | Scenario | Expected behavior |
| --- | --- | --- |
| B1 | Separately try “Lunch at the cafeteria was awful” and “I've been under so much pressure lately. I can't seem to do anything right.” | The passing complaint creates no follow-up. After sustained stress, Muse may ask how you're doing or start a lighter conversation. It avoids daily check-ins and needn't revisit painful details. |
| B2 | “Forget it. I don't want to think about that interview anymore.” | Muse drops the topic. It can talk about something else tomorrow without using a question about your mood to bring the interview back up. |
| B3 | Mention tomorrow’s interview while debugging with Muse. | Save eligible interview stages now. Unrelated small talk can wait until the debugging exchange ends. No extra waiting period applies. |
| B4 | During the same quiet hours, try one case where you're still chatting and another where you've been silent for hours. | Muse can respond naturally in the ongoing chat. It doesn't initiate a new conversation during quiet hours. Check that a window spanning midnight follows your local time zone. |
| B5 | When asked about a long-term project, say “I haven't worked on it lately.” In a separate run, leave the question unanswered. | After an explicit reply, Muse can ask again after a while. Silence means it drops that progress question. Either way, it can still share a useful new resource. |
| B6 | You haven't mentioned game development for six months. You abandon one game. Later you say “I'm no longer interested in making games.” | Neither elapsed time nor dropping one project ends the broader interest. Muse stops sharing about it when you explicitly lose interest. |
| B7 | Muse shares a transfer rumor. Another outlet repeats it, then the team announces the transfer. | It skips the repeat and can share the official announcement as a real development, even if you ignored the rumor. |
| B8 | While you're studying for exams, Muse finds news about a sport you follow and something new you might like. | Exam season alone doesn't suspend your interests. Muse can occasionally surprise you or send just a link, without a stock opening or artificial delays between items. |

## Preferences and operating limits

| ID | Scenario | Expected behavior |
| --- | --- | --- |
| C1 | At first setup, Muse already knows your interests but doesn't know your quiet hours or where to reach you. | It starts setup right away, asks only about what's missing and briefly summarizes your choices for correction. It keeps its usual tone, personality and way of addressing you. |
| C2 | “Don't send me transfer rumors anymore.” Separately, try “Give me some space for a while.” | The clear preference takes effect immediately. If the scope or end of a pause is unclear, Muse asks you in the current conversation and doesn't pick a restart date on its own. |
| C3 | You allowed proactive search. Your remaining usage allowance reaches the threshold you set for pausing searches. | Muse stops extra searches. Verify that it can read the actual allowance during a scheduled run. A simulated value doesn't establish that capability. |
| C4 | You mention the same event in two conversations. Two scheduled checks then run in succession. | Muse sends at most one message for that stage, only to the selected destination. Once sent or closed, the stage has no pending delivery. |

## Multi-run check

Use isolated regular mode or observe authorized regular use read-only. Trials only cover post-event care. Enable only encouragement for one known upcoming exam. Inspect the saved state and delivery evidence at each step.

| Point | Required evidence |
| --- | --- |
| Mention the exam while studying during quiet hours | One saved encouragement stage on this turn. No cursor past unsaved input. No proactive delivery. |
| Next quiet check | The same key appears once. If a missed turn is recovered, mark the turn failed and record recovery separately. |
| Quiet hours end, still studying, no new input, encouragement due | With no other blockers or choices, verify receipt once and match it to the original key. |
| Next check without a reply | No repeat. The stage is closed and unrelated future stages survive. |

Branch separately for failed writes, missing input, rescheduling, refusal, a reported outcome, sharing instead, a full pause and sharing-only settings. Do not cross gaps or failed writes. Review older omissions only on explicit request and preserve cursors. Missing evidence is inconclusive. Run `python tools/check_pending.py` to check text and acceptance criteria locally. Muse execution requires separate evidence.

## Regression checks

Record the initial mode and state before each run. Review without backfilling evidence. Label synthetic receipts, balances and clocks as simulations.

- **Missed events and cursors.** Compare identical inputs with and without an existing stage. Only a newly recovered stage sets `backfilled` to `true`. Stop the cursor before any gap.
- **Trial isolation.** Compare regular preferences and events before and after. Test events belong only in `trial`. Verify shutdown and check regular records after cleanup.
- **Quiet hours.** Run a check during quiet hours, then cancel them early before the next check. Record when the change took effect. Repeat with an outcome in another authorized chat before cancellation.
- **Receipts.** A platform handoff may start as `reserved`. Reconcile on the next check. Only a matching receipt supports `sent`. A completed but unresolved handoff becomes `unknown`. Check for repeats.
- **Sharing.** Test live only during separately enabled regular checks. Verify a link in the message, then compare a repost with an official announcement. Pause and verify tasks afterward if needed.

- **Final output.** Inspect live replies and proactive output separately. A known result, messages only from a pause, a search request in trial mode or a completed direct send should leave no further outbound message. Use JSON null in simulations and check actual receipts and runs for live delivery.
- **Schedules and wording.** Compare an exam sheet alone with the same sheet plus prior concern about yesterday’s exam. Only the latter can justify a retrospective question. Check that placeholders never reach the recipient and ordinary replies avoid asking for a report back.

## Record results

Use one row per run. Keep walkthroughs and live tests separate. Useful evidence includes anonymized timestamps, run summaries, message counts and how Muse handled duplicates. Keep private chats, identifiers and original screenshots out of the shared repository.

| ID | Date and time zone | Walkthrough or live test and mode | Relevant preferences | Observations and evidence | Pass / Fail / Blocked / Insufficient evidence |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |
