# Year Coach

Plan your year with AI, then build a system that helps you stick to it.

I really enjoy setting goals at the start of a new year, and the follow-through has always been the problem for me. So I used AI to help me plan 2027, and then I used it to build a system to keep me on track: a coach that checks in with me, and an app I can open every day to see what I should be doing.

This kit helps you build something similar for yourself. You give it to your own AI, and it interviews you, helps you land on up to three goals, builds you a companion page, and then coaches you through the year. It's a simpler version of the app you see in the video, and it starts empty, so everything in it will be yours.

**The video:** I Used AI to Plan 2027 Goals, Then Built a System to Stick to Them!, on [my YouTube channel](https://youtube.com/@Jason_Cyr).

## Start here

Copy this and give it to your AI:

> Set up my own Year Coach from https://github.com/Jason-Cyr/Year-Coach

That's all you need to do. It works out how to set things up in the app you're using, and it starts by asking you about your year. You don't need to know how to code. It'll check with you before it installs anything, sets up a schedule or puts your plan online.

### If your AI can't open the link

Some apps and plans can't read a GitHub link. If yours says so, or starts making up its own version, use these two files instead:

1. Download [year-coach.md](any-chat/year-coach.md) and [companion.html](any-chat/companion.html). Open each one here and use the download button.
2. Attach **year-coach.md** to a new chat and say: **Follow this file and interview me.**
3. At the end it gives you your plan as a block of text. Double-click **companion.html** on your computer and paste the plan into it.

### If you use Claude and want it there all year

You can also add the kit to Claude as a plugin, which means it's there in every new chat. On the web or in the desktop app, open **Plugins** (or **Customize**, then **Plugins**), choose **Add**, then **Add marketplace**, and paste `https://github.com/Jason-Cyr/Year-Coach`. Add **Year Coach**, start a new chat and say: **Interview me and help me plan my year.**

## What happens

1. **The interview.** It asks you about ten questions, one at a time, which takes 15 to 20 minutes. Agreeing on your goals usually takes about as long again, and you can stop and come back. You can skip any question, and paper is a good place for anything you'd rather not type.
2. **Your goals.** You'll land on one to three goals. Each one gets a small action or two that you repeat, a time to do it, a smaller version for busy days, and a plan for what usually gets in the way.
3. **Your page.** You open it to see what to do today and tick it off, and you can look back at your week, answer three questions for your weekly review, and see your whole plan along with anything your coach has changed.
4. **Your coach.** It looks at what you logged, helps you figure out what's getting in the way, and suggests a change to the plan. You make the decisions. If you'd like, you can let it change small things by itself, like the time of day, and you can always put those back.
5. **Your check-ins.** If your AI can run things on a schedule, it offers to set up a few short check-ins and a weekly review on the days you pick. It does a test run first, to make sure it can really read your page. If it can't, it sets up a reminder with you instead, and you ask for your review.
6. **Making it work better.** If you'd like, your coach can also look at how you're using the whole thing during your weekly review, and suggest one way to improve it. It only goes by what you've logged and what you tell it, and nothing changes until you say yes.

The page doesn't count streaks, and if you don't log anything for a few days, it treats those days as unknown and you pick it up again from today.

If you'd like to see a finished plan first, there's [an example here](examples/plan.md) for a made-up person called Noor, who runs a pottery studio.

## Coming back later

- **Claude:** open your page from your list of artifacts, and ask Claude for your weekly review in any chat.
- **On your computer:** double-click **Open my year** in your `my-year` folder. For a review, open your AI in that same folder and ask for one.
- **Any other AI:** open companion.html again in the same browser. For a review, go back to the same chat, or attach year-coach.md to a new one and paste in your week.

## What to expect in each app

Your AI picks the best option it has. This is what that usually comes to:

| | Your page | On your phone | Can the coach check in by itself? |
|---|---|---|---|
| **Claude** (web or desktop app) | A private page in your account | It should open, signed in to the same account | On a paid plan, if the test run can read your page |
| **ChatGPT desktop app or Codex** | A page on your computer | No | If your app has scheduled tasks and the test run can read your folder |
| **Claude Code or Cursor** | A page on your computer | No, unless Claude Code can make you a private page | Usually not, so you ask for your weekly review |
| **Any other chat** | A file you open in your browser | No | No, so you paste your week into the chat |

There's also a private website option for ChatGPT that would work on your phone. It's experimental and switched off, because nobody has tested it on a live site yet. The [setup page](skills/year-companion-site/references/chatgpt.md) has the privacy checks it needs first.

These apps change quickly, so here's what has been tried and what hasn't, as of December 2026:

- **Tested:** the interview and the coaching with Claude, the page saving in a browser and on a computer, a private page in Claude, and adding the kit to Claude Code from this link.
- **Not tested yet:** setting it up inside ChatGPT, Codex or Cursor, adding it as a plugin in the Claude app, check-ins that run by themselves, and opening your page on a phone.

If something doesn't work, the two files above are the fallback, and you can always paste your week into the chat and ask for your review.

## Where your answers go

There's no account to make and no tracking in this kit, and nothing you type is sent to me.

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
