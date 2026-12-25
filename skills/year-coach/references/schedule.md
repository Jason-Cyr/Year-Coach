# Setting up check-ins

This is the last part of the setup. Do it with them, right after their page works. Neither the page nor this kit starts any check-ins by itself, so if you skip this, they won't have any.

## 1. Find out what you can do

Look at the tools you have in this session. Don't promise anything from this table alone, because these features change.

| Where you are | What usually works | What to know |
|---|---|---|
| Claude app, on a paid plan | A scheduled task you create from the chat | It usually runs in the cloud, so it can't see a folder on their computer unless the task is tied to that computer. [Claude's guide](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) |
| ChatGPT desktop app or Codex | A scheduled task that can use a folder on the computer | The computer has to be on and the app running. A task in the cloud can't see their folder, and [ChatGPT's guide](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) says tasks can't open files stored in a project |
| Claude Code | Depends on where it runs | A schedule inside a session stops when the session closes, and one in the cloud can't open a folder on their computer |
| Anything else, or a free plan | A reminder in their own calendar | See step 5 |

## 2. Ask, then create it

Use the days in `coach.check_ins` and `coach.review_day`. Ask what time suits them. Tell them what you'll create, when it runs and what it will read, and create it once they agree. Two or three short check-ins a week and one review is plenty. Look for ones you made before, so there's never two of the same.

Put the whole instruction in the task, because each run may start without this conversation. Fill in the real place, keep the task private, and don't paste the plan into it.

> First, look for a check-in dated 2000-01-01 in my saved check-ins. If there is one, this run is only a test: reply with the word in its note and stop. Don't coach me, and don't change or save anything. If there isn't one, carry on.
>
> Use the year-coach skill if you have it. My plan and check-ins are in [the folder path, or the link to my page]. Do a short check-in: read what I logged since the last one, tell me one useful thing, and ask at most one question. Days with nothing logged are unknown, not missed. Change the plan only in the ways it says you may, and tell me what you changed. If you can't open my plan, say so and stop. If there's nothing worth saying, say that in one line.

For the review day, keep the same first paragraph, and follow it with this:

> Use the year-coach skill if you have it. My plan and check-ins are in [the folder path, or the link to my page]. Start my weekly review. If I've answered the three questions on the Review page, use my answers. Suggest one change at most. If you can't open my plan, say so and stop.

## 3. Test it before you call it working

A task that was created isn't a task that works. This shows whether it can really read their page, and it changes nothing in their plan:

1. Ask first: "Can I save a one-word test note to check that your check-ins can read your page? I'll take it out right after." If they'd rather not, leave the tasks off and go to step 5.
2. Look for a check-in dated `2000-01-01`. If there's one already, don't write over it. Find out whose it is before you go on.
3. Save one with a note that is a random word you make up, as `{"note": "…"}`. The page never shows that date. Don't put the word in the task, and don't say it in the chat yet.
4. Run each task you made, the check-in and the review, with the scheduler's own "run now", or let each one reach its next time. Test them one by one, because one can work when another doesn't.
5. A task passes only if its own answer is that word. Reading the page yourself in this chat doesn't count, and neither does the task being created.
6. Delete the test note, and check that it's gone. If it stays, every run will only answer with the word. Then check that each task's next run has the right day and time.

If you can't run one now, keep it on only if they want to wait for its first real time. Tell them which ones haven't been tested yet, leave the note in until then, and don't say those check-ins work. If nobody will be there to take the note out, turn that task off instead.

## 4. If it passes

For the ones that passed, tell them when the next one is, where it'll show up, whether their computer has to be on, and where to change or stop it. If they stop reading them, suggest fewer.

## 5. If it doesn't pass, or you can't schedule anything

Take out the test note if you saved one, and turn off or delete each task that didn't pass, so nothing broken is left running. Tell them plainly that the coach can't check in by itself here. If they picked other check-in days, say those won't happen by themselves either, and take them out of `coach.check_ins` unless they want a reminder for them too. Then offer a repeating reminder in their own calendar, on their review day, with these words in it:

> Open my page, answer the three questions, then ask my coach for my weekly review.

If you can't add it, give them the words and the day so that they can. When you can't read their page either, tell them to press **Copy this week for my coach** on the Review page and paste it in.

## 6. One optional extra

Once this is settled, you can offer a look at how the system itself is working, as [Improving the system](../SKILL.md#improving-the-system-if-they-want-it) says. Offer it once, and drop it if they aren't interested.
