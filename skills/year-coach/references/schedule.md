# Check-ins that happen by themselves

See [Claude's scheduled task guide](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) and [ChatGPT's scheduled task guide](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt). These features change. This kit does not install a task, supply a running agent, or give a task access to personal data by itself. Look at what this session really offers before you promise anything.

| Tool | What it needs | What to know |
|---|---|---|
| Claude app and Cowork | A paid plan | Ask for a scheduled task in a chat. Cloud tasks can run without the computer, but a task that needs the local folder requires supported local access and the desktop app connected. Test the actual task. |
| ChatGPT desktop app and Codex | A supported local task/automation | Access to a folder depends on the selected environment and permissions. Test the actual task; do not assume a cloud task can see local files. |
| ChatGPT dot | An eligible plan where dots are available | Can run repeating checks. Whether it can read this plan depends on what it's connected to. |
| Claude Code | Depends on where it runs | A schedule inside a session stops when the session closes. One that runs in the cloud can't open a folder on their computer. |
| Anything else, such as Cursor | A repeating calendar event | "Open my page, answer the three questions, then ask my coach for my weekly review." |

## Set it up

1. Use the days in `coach.check_ins` and `coach.review_day`. Ask what time suits them.
2. Say what you'll create and when it runs, and make it once they agree.
3. Put the whole instruction in the task, because each run may start without this conversation. Use an owner-private task and the minimum necessary access; never paste private plan details into a shared task link. Fill in the real place:

> Use the year-coach skill. My plan and check-ins are in [the folder path, or the link to my page]. Do a short check-in: read what I logged since the last one, tell me one useful thing, and ask at most one question. Change the plan only in the ways it says you may, and tell me what you changed. If you can't open my plan, say so and stop. If there's nothing worth saying, say that in one line.

For the review day:

> Use the year-coach skill. My plan and check-ins are in [the folder path, or the link to my page]. Start my weekly review. If I've answered the three questions on the Review page, use my answers, and suggest one change at most.

4. Run it once now, while they're here. If the run can't open the plan, don't leave it on. Fall back to a reminder to paste the week.
5. Tell them where to change or stop it.

Two or three short check-ins a week and one review is plenty. If they stop reading them, suggest fewer.
