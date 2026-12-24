---
name: year-companion-site
description: Build a private companion page from a Year Coach plan, in whichever AI tool the person uses (Claude, ChatGPT or Codex, Claude Code, Cursor, or a plain chat). Use after year-goals, or when someone asks for their Year Coach site, app, dashboard or page, wants it on their phone, or wants to move it to another tool.
---

# Companion site

The page is already written and tested: [assets/companion.html](assets/companion.html). It has four parts: **Today**, **Week**, **Review** and **Plan**. Your job is to put their plan in it and set it up where they'll use it. Don't design a new one unless they ask, because every extra feature is one more thing to keep up with.

You need a finished `plan.json`. If there isn't one, run **year-goals** first.

## 1. Work out where it should live

Ask one question first: "Where would you open this most: your phone, or this computer?" Use a local or browser page first unless they specifically want hosted phone access. If they say phone, use a hosted route only if its access checks pass. If they cannot use one, tell them before you build that the page will only open on this computer.

| You are running in | Do this |
|---|---|
| Claude, with artifacts (the Claude app and Cowork, or Claude Code on a paid plan when they want it on their phone) | [references/claude.md](references/claude.md): an owner-private page on claude.ai when the available tool supports it and the access and storage checks pass |
| ChatGPT, with Sites (experimental, off by default) | [references/chatgpt.md](references/chatgpt.md): optional, only if the person opts in and a blank owner-private Site passes all its identity and access checks |
| Codex, Claude Code, Cursor or another agent that can use files on their computer | [references/on-your-computer.md](references/on-your-computer.md): a page on that computer, with check-ins saved as files the coach can read |
| A chat that can't make files or pages | [references/any-other-chat.md](references/any-other-chat.md): they open a ready-made page and paste their plan into it |

Go by the tools you really have in this session. If something named here isn't available to you, use the next row down and tell them why in one sentence.

## 2. Check the plan, then build

If you can run Python, check the plan first:

```
python3 scripts/build_site.py ~/my-year/plan.json --check
```

Paths that start with `scripts/` or `assets/` are inside this skill's folder. `my-year` is in the person's home folder. The reference page for each route has the exact build command, because the options differ.

The script stops and says what's missing when a plan isn't ready. Fix the plan with the person. Don't change the script to let it through.

If you can't run Python, copy `companion.html` exactly and change two things only: replace `null` in the `id="plan"` block with the plan, writing every `<` as `\u003c`, and set `year-coach-storage` as the reference page says.

## 3. Keep it private

- The plan and check-ins are personal. Leave the page visible to them only, and never publish or share it unless they ask.
- Never put `plan.json`, `interview.md` or check-ins in a public place, such as a public GitHub repository or a copy of this kit.

## 4. Check it before you say it's ready

Open it if you can, and try it the way they will:
1. Today shows the right actions for today.
2. Tick one, reload, and it's still ticked. Then untick it, so their record starts clean.
3. It reads well at phone width.

Do this yourself where you can. If you couldn't see the page, say so in one sentence and ask them to have a look.

## 5. Hand it over

Tell them, in four short lines or fewer, with no commands to type:
- where the page is, and how to open it on their phone if it works there
- where their check-ins are saved, and who can see them
- anything you couldn't check

Then ask whether they'd like the coach set up now, and carry on with **year-coach**.

## If they ask for changes to the page

Keep it as simple as it is. Change words, colours or one part at a time. Keep the ids and the names of saved items, so nothing they've logged is lost. Don't add streaks, scores or red marks for empty days: an empty day only means nothing was logged.
