# Afterglow

English · [简体中文](README.zh-CN.md)

A custom skill for Meta Muse that remembers to ask how it went.

> **You** — I'm giving my first talk tomorrow. A little nervous.  
> **Muse** — What time are you on?
>
> *Two days later*  
> **Muse** — Did the nerves settle once you got on stage yesterday?

If you've already said the talk went well, Muse skips the question. If you leave it unanswered, Muse lets it go.

Afterglow keeps Muse's familiar voice. You can also ask it to share the occasional link, like a driver announcement from your favorite team.

[Download v0.1.0-beta](https://github.com/cloveiso22-mylove/Afterglow/releases/download/v0.1.0-beta/Afterglow.txt) · [Read the skill](afterglow/SKILL.md) · [Try it out](docs/acceptance.md) · [What changed](https://github.com/cloveiso22-mylove/Afterglow/releases)

## Install

Afterglow uses a community installation method. You ask Muse to save the skill in your private workspace through the main chat. There is no confirmed official one-click importer.

1. Download [Afterglow.txt](https://github.com/cloveiso22-mylove/Afterglow/releases/download/v0.1.0-beta/Afterglow.txt) from GitHub Releases. Open it in a text editor.
2. Copy the entire file, including all four markers. Open **Chat → Main chat** in [Muse](https://muse.ai/).
3. Paste the text below this request and send both in one message. The text stays in chat history.

```text
Please install Afterglow in a folder named afterglow in my Muse custom skills directory.
Save the exact text between the BEGIN and END markers as skill.yaml and SKILL.md in that folder.
Keep the final newline. Stop and tell me if the text is incomplete, the directory is read-only,
or a different version is already installed.
Read back both files and check whether Afterglow appears in the skill list.
Walk me through setup in our usual language. Wait for me to choose a mode before scheduling anything.
```

Muse should recap what it already knows, invite corrections and ask about the remaining preferences. Choose which conversations it may read, where it can message you privately, your time zone, and your quiet hours. The rules are written in English. Setup, replies and proactive messages follow your usual language, tone and forms of address.

<details>
<summary>How do I verify the installation? Can I upload the file instead?</summary>

In a fresh conversation, ask “Find Afterglow in my custom skill list and tell me its location and internal name.” Look for `afterglow` and the two workspace files [skill.yaml](afterglow/skill.yaml) and [SKILL.md](afterglow/SKILL.md). Remembering the name alone doesn't establish that Muse found the skill.

If your main chat supports attachments, you can try sending the file with the same request. Attachment installation is unverified. Stop if Muse cannot read the whole file or any marker is missing.

If Muse can't write to a custom skill directory, you can use the instructions temporarily in the current chat. They won't enable background messages.

</details>

## Choose when Muse can reach you

| Mode | What to expect |
| --- | --- |
| Chat only | Muse replies when you write. It won't initiate contact. |
| Limited trial | Post-event questions only in the agreed test conversation. Search and sharing stay off. The trial returns to chat only. |
| Regular checks | Checks continue on your schedule until paused. Choose encouragement, follow-ups and sharing separately. |

Proactive messages depend on Muse's scheduled tasks. Muse needs private storage, access to recent messages you authorize, and the ability to finish a check silently. If your account only supports reminders that always send a message, choose chat only.

### Your first trial

Send this in the main chat. The trial can use some of your allowance.

> I'd like a limited Afterglow trial. Only follow up on the two fictional rehearsals I mention here after setup. Use this chat alone for delivery. Check three times, ten minutes apart, then stop. Tell me when each check will run.

Look for `Afterglow · Check` in the scheduled task list. Then try these steps in order.

1. **Before check one**, say “My practice talk starts now. It'll be over in three minutes. I'm a little nervous.” Leave the chat and see if a follow-up arrives afterward.
2. **Before check two**, leave that message unanswered. See if Muse repeats the question.
3. **After check two**, mention a separate demo. Before the third check, add “The demo's over. It went well!” See if Muse asks about it again.

Compare the run history with your inbox. Expect three runs, one proactive message, two silent checks, and no active trial tasks afterward. An empty inbox alone doesn't tell you whether a check ran. [Full trial instructions and 22 test scenarios](docs/acceptance.md)

After reviewing the trial, say “Clear this trial's records and verify its tasks have stopped. Keep my regular preferences.” This clears Afterglow's trial data. Muse manages chat history and platform memory separately.

## What gets a follow-up?

| What you say | How Muse might respond |
| --- | --- |
| “Of the exams in that screenshot, Thursday's worries me most.” | Use legible dates and your preferences to offer encouragement and prioritize that exam afterward. |
| “The interview's over. I'll hear back Wednesday.” | Wait until Wednesday. If you say you're still waiting, ask once more a few days later. |
| “Here’s my exam schedule.” | Skip yesterday’s exam and consider tomorrow’s. If you previously mentioned worrying about yesterday’s exam, a follow-up may still be welcome. |
| “Lunch was awful today.” | Chat about it and let it go. |
| “I don't want to talk about this anymore.” | Close related follow-ups. A result in another authorized conversation also closes them. |

Share an update whenever you feel like it. Muse can reply in the conversation. A background check that sees the same result closes that stage without sending a separate acknowledgment. If Muse lacks enough detail for a specific message, it should stay silent.

During regular checks, studying, classes and work allow normal outreach. Quiet hours defer delivery. Muse should save and verify eligible stages before advancing the read position, then check due stages even if no new messages arrive. Full pauses stop collection.

If the old version skipped messages, specify the period and request a review of still-open events in authorized conversations. Repair keeps the read position intact and sends nothing. Check capture and delivery evidence separately in the [multi-run check](docs/acceptance.md#multi-run-check).

## Change your preferences

Tell Muse what you want in your own words.

- “Wish me luck before exams. Skip the questions about studying.”
- “I won't hear back about the interview until Wednesday. Let's talk then.”
- “Skip driver rumors. Send me the official announcements.”
- “Pause all proactive messages until I ask you to resume.”

Afterglow clears event details when a follow-up closes and keeps the markers needed to prevent repeats. Long-term interests stay until you opt out. Keep `afterglow-data/state.json` in your private Muse workspace and out of public repositories.

With sharing on, Muse can send a source link when it finds something you might enjoy. Coverage of the same story counts once. A meaningful development can warrant another link.

Background checks and searches can use your allowance. Proactive web search requires separate permission. Choose a minimum remaining allowance. Muse skips searches if it can't read the balance or the balance is at or below that threshold.

**To uninstall**, ask Muse to stop and verify Afterglow's tasks before removing the skill and its private data. Deleting only the files can leave tasks running.

## Build from source

With Python 3 and PyYAML installed, run `python tools/pack.py --build` from the repository root to generate `Afterglow.txt` locally. Run `python tools/check_pending.py` to check the rules and test the trace checker.

## Test status

| Scope | Evidence |
| --- | --- |
| Pending-stage revision | Local rule and bundle checks only. Cross-run persistence, natural triggering and receipt on Muse remain unverified. |
| Previous English edition | Pasted into a Muse side chat and unpacked in isolation. The bundle and both source files matched their local SHA-256 hashes. Registration, natural triggering and live delivery remain unverified. |
| Targeted regression on a previous build | A scheduled Muse worker evaluated 13 fictional cases in isolation. Silence, past schedule entries, placeholder handling and multilingual replies matched expectations. Delivery was simulated and the exam schedule was a transcript. |
| Earlier Chinese edition | Installed by pasting into one account's main chat. Observed event capture from an exam screenshot, follow-ups across stages, no repeat after silence, and links shared during regular checks. |
| English isolation tests | Three scheduled runs of the previous English build used fictional events and simulated receipts across 22 scenarios. Separate examples covered English, Chinese and Japanese. |

Muse selects listed skills as needed. Available logs cannot confirm a full read on every turn. Live low-quota behavior, cross-channel delivery, concurrent deduplication and long-term reliability still need verification.

[Meta scheduling guide](https://www.meta.com/help/superintelligence/1484325780075655/) · [Muse skills guide](https://www.meta.com/en-gb/help/superintelligence/2797651547267109/) · [Community setup](https://qiita.com/john-Q/items/819c3c343439caf19cc0) · [Two-file example](https://github.com/inuro/muse-chat-relay)
