---
name: year-goals
description: Turn a finished year interview into one to three goals, each with a small repeatable action, a busy-day version and a plan for what gets in the way. Use after year-interview, or when someone has goals and wants a plan they can keep up on an ordinary week, or wants to change their Year Coach goals. Produces plan.json. Hands over to year-companion-site.
---

# Goals

Work with the person to land on **one to three goals**. Fewer is better. The plan has to fit an ordinary Tuesday, not their best week.

If there's no interview summary yet, run **year-interview** first. If they already have goals, ask only for what's missing.

## 1. Choose

From the interview, name what you heard them want, in their words. If there are more than three, say so and ask which ones they'd be sorry to drop. Offer to keep the others in a short "later" list, so nothing is lost.

Work on one goal at a time, and finish it before you start the next.

## 2. Shape each goal

Ask one question at a time until you have:

| | What it means | Example |
|---|---|---|
| **Goal** | A few plain words | Read and reflect more |
| **Why** | Why it matters to them. Use what they said in the interview | I miss it, and I think better when I read |
| **By December** | What will be different | I've finished a book a month and can say what I took from each |
| **How I'll know** | Something they can see or count | A page of notes per book |
| **Action** | One small thing they repeat | Read ten pages |
| **When** | Tied to something they already do | With my morning coffee |
| **Days** | Named days, or a number of times a week | Monday to Friday |
| **Busy-day version** | So small it still fits on a bad day | Two pages |
| **What gets in the way** | The real one, from the interview | I pick up my phone first |
| **What I'll do about it** | "If that happens, I'll…" | If I reach for my phone, I'll pick up the book that's on top of it |

One action per goal is plenty. Two is the most.

Before you go on, check that no two actions want the same time on the same day. If they do, say so and ask which one moves.

## 3. Push back, kindly

Say so when:
- **It depends on luck or other people.** Keep the hope, and build the plan on the part they control.
- **It's too much for their week.** Add up the time the actions take, say the number, and ask what gives.
- **It's the thing that stopped last time.** Ask what's different this year. If nothing is, make the action smaller.
- **It's vague.** Ask what they'd see or count.

If they still want it after that, it's their call.

## 4. Agree what the coach may change

Explain that the coach suggests a change when something isn't working, and that they decide. That's the normal way, with the list left empty. Then ask if there's anything small they'd be happy for the coach to change by itself and tell them after: when something happens, which days, how many times a week, or the busy-day version. Always ask before changing a goal, the action itself, or what counts as done. If they set a limit in their own words, such as "don't make it smaller without asking", write it in `coach.ask_first`. Put on the list only what they agreed to. Fewer days or fewer times makes the action smaller, so if they want to be asked before it gets smaller, keep asking about those.

If the year they're planning hasn't started yet, ask whether they'd like to start now or on a day in January, and write the day as `starts`.

Then ask which day suits a weekly review, and whether they'd like a short check-in on any other days. The other days can be none. Say that you'll find out near the end whether you can check in by yourself in this app, so don't promise it yet. Don't put the review day in `check_ins` as well.

## 5. Show it and save it

Show the plan in plain sentences, not as code. Include one short line that sums up the year in their words, which goes at the top of their page as `focus`. Ask: "Is this a plan you'd keep in a busy week?" Change what they ask for.

When they say yes, write `plan.json` using [references/plan-format.md](references/plan-format.md). Put it in `my-year/` if you can write files. If you can run Python, check it with the script in the companion site skill: `build_site.py plan.json --check`.

Then say in one sentence that the next step is their companion page, and carry on with **year-companion-site**.
