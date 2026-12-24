# Year Coach

Plan your year with AI, then build a system that helps you stick to it.

I really enjoy setting goals at the start of a new year, and the follow-through has always been the problem for me. So I used AI to help me plan 2027, and then I used it to build a system to keep me on track: a coach that checks in with me, and an app I can open every day to see what I should be doing.

This kit gives you the building blocks to build something similar for yourself. You give it to your own AI, and it interviews you, helps you land on up to three goals, builds you a companion page, and helps you through the year. It is a starter, not my personal Fieldnotes app. The page does not contain my private data, usage analytics, a built-in AI coach, or an automatic app-improvement agent. Your own AI can coach you when you ask it; setting up unattended check-ins is a separate step, and needs access to the plan and a successful test run.

**The video:** I Used AI to Plan 2027, Then Built a System to Stick to It, on [my YouTube channel](https://youtube.com/@Jason_Cyr).

## Start here

Find the AI you use and follow that part. You don't need to know how to code, because your AI does the technical parts for you.

### Claude, on a paid plan

1. In Claude on the web or the desktop app, open **Plugins** (or **Customize**, then **Plugins**).
2. Choose **Add**, then **Add marketplace**, and paste `https://github.com/Jason-Cyr/Year-Coach`. Then add **Year Coach**.
3. Start a new chat and say: **Interview me and help me plan my year.**

If your version of Claude supports an owner-private artifact with personal storage, ask it to set that up and verify privacy before adding your answers. Otherwise use a local or browser page. See [Claude's plugin help](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) and [artifact help](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them); if you cannot use plugins, the two-file option below works without them.

### The ChatGPT desktop app, Codex, Claude Code or Cursor

Start in an empty folder and paste this:

> Set up my own Year Coach from https://github.com/Jason-Cyr/Year-Coach. Follow its AGENTS.md. Interview me first, one question at a time, then build my companion page and open it for me.

Your page runs on your computer, and your check-ins are saved there as small files. It doesn't open on your phone. If you want it on your phone, say so. A private Claude artifact may be an option if your account supports it. The [ChatGPT Sites route](skills/year-companion-site/references/chatgpt.md) is experimental and disabled by default; opt in only after the owner-private empty Site passes every access check.

### Any free plan, or any other AI

1. Download two files from this kit: [year-coach.md](any-chat/year-coach.md) and [companion.html](any-chat/companion.html). Open each one here and use the download button.
2. Attach **year-coach.md** to a new chat and say: **Follow this file and interview me.**
3. At the end it gives you your plan as a block of text. Double-click **companion.html** on your computer and paste the plan into it.

## What happens

1. **The interview.** It asks you about ten questions, one at a time, which takes 15 to 20 minutes. You can skip any of them, and paper is a good place for anything you'd rather not type.
2. **Your goals.** You'll land on one to three goals. Each one gets a small action or two that you repeat, a time to do it, a smaller version for busy days, and a plan for what usually gets in the way.
3. **Your page.** You open it to see what to do today and tick it off, and you can look back at your week, answer three questions for your weekly review, and see your whole plan along with anything your coach has changed.
4. **Your coach.** It looks at what you logged, helps you figure out what's getting in the way, and suggests a change to the plan. You make the decisions. If you'd like, you can let it change small things by itself, like the time of day, and you can always put those back.

The page doesn't count streaks, and if you don't log anything for a few days, it treats those days as unknown and you pick it up again from today.

If you'd like to see a finished plan first, there's [an example here](examples/plan.md) for a made-up person called Noor, who runs a pottery studio.

## Coming back later

- **Claude:** open your page from your list of artifacts, and ask Claude for your weekly review in any chat.
- **On your computer:** double-click **Open my year** in your `my-year` folder. For a review, open your AI in that same folder and ask for one.
- **Any other AI:** open companion.html again in the same browser. For a review, go back to the same chat, or attach year-coach.md to a new one and paste in your week.

## What each AI can do

| | Your page | On your phone | Can the coach check in by itself? |
|---|---|---|---|
| **Claude** (eligible plans) | A private page with personal storage, if supported and checked | Try signed in to the same account | Only if a separate scheduled task can open your plan and a trial succeeds |
| **ChatGPT with Sites** (experimental) | Off by default; only after the access checks | Try signed in after verifying the Site | You paste your week into the chat |
| **ChatGPT desktop app or Codex** | A page on your computer | No | If your tool offers local scheduled tasks and a trial can read your plan |
| **Claude Code or Cursor** | A page on your computer | Only if a separately verified hosted page is supported | You ask for your weekly review |
| **Any other chat** | A file you open in your browser | No | You paste your week into the chat |

This comes from each company's help pages in December 2026, and not every one of these has been tried from start to finish. Here's where that stands:

- **Tested in development:** the interview and coaching with Claude, the page saving in a browser, the page running on a computer, and a private page in Claude. The latest release checks cover local and browser storage and simulated hosted access; they do not certify any hosted Site.
- **Not tested yet:** setting it up inside ChatGPT, Codex or Cursor, the ChatGPT site once it's online, check-ins that run by themselves, and opening your page on a phone.

If something on the second list doesn't work for you, use the two files for any other AI instead, and you can always paste your week into the chat and ask for your review. The experimental ChatGPT Site is disabled until its privacy checks pass. If you cannot test signed-out and forged-header access, use the local or browser version instead. Neither the page nor the kit itself creates schedules: see the [coaching schedule guide](skills/year-coach/references/schedule.md).

## Where your answers go

There's no separate Year Coach account to make and no tracking in this kit. It does not send your answers to me.

- **What you say in the interview** goes to the AI you're using, so check that company's privacy settings before you start.
- **Your plan and check-ins** are saved where your page lives: your Claude account, your ChatGPT site, a folder on your computer, or one browser. The Plan page tells you which.
- **Keep them out of public places.** Don't put your plan in a public GitHub repository, and don't share your page unless you mean to.

To keep a copy, use **Copy a backup of everything** on the Plan page.

This is a planning tool. It isn't medical, mental health or financial advice.

## What's in the kit

| | |
|---|---|
| [skills/year-interview](skills/year-interview/SKILL.md) | Asks about your year |
| [skills/year-goals](skills/year-goals/SKILL.md) | Turns the answers into a plan |
| [skills/year-companion-site](skills/year-companion-site/SKILL.md) | Sets up your page in the AI you use |
| [skills/year-coach](skills/year-coach/SKILL.md) | Checks in, runs the weekly review and helps you adjust the plan |
| [any-chat](any-chat) | The two files for any other AI |
| [AGENTS.md](AGENTS.md) | Instructions your AI reads first |

If you change a skill, run `python3 tools/make_one_file.py` to update the any-chat files, and `python3 -m unittest discover tests` to check the kit (the hosted adapter tests also need Node 22.13 or newer).

You're welcome to use, change and share it under the [MIT License](LICENSE).
