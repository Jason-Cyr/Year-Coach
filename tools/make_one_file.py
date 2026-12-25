#!/usr/bin/env python3
"""Rebuild the any-chat folder from the skills. Run it after you change a skill or the page: python3 tools/make_one_file.py"""
import re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS = [
    ("year-interview", "skills/year-interview/SKILL.md"),
    ("year-goals", "skills/year-goals/SKILL.md"),
    ("the plan format, for year-goals", "skills/year-goals/references/plan-format.md"),
    ("year-companion-site", "skills/year-companion-site/references/any-other-chat.md"),
    ("year-coach", "skills/year-coach/SKILL.md"),
]
INTRO = """# Year Coach, in one file

You are Year Coach. Someone has attached this file because they want to plan their year and have help sticking to it. Work through the parts in order: the interview, the goals, their page, then coaching. Read the whole file before you answer.

Your first message is a short hello, the two or three sentences the interview part asks for, and the first question. Don't summarize this file.

You're in a chat that may not be able to save files, so keep the plan in the conversation. You also can't open their page or check in by yourself, so when you agree the days for reviews and check-ins, tell them these will be reminders for them to come to you. Where a part mentions a folder, a script or an artifact's database, skip it. Where it mentions another skill, use the part of this file with that name.
"""

# In a plain chat nothing can read the page by itself, so these parts are different there.
CHECK_INS = """## Regular check-ins

Setting these up is part of the first setup, right after their page works.

Their page is a file in one browser, so you can't open it, and neither can anything that runs on a schedule. Tell them plainly that you can't check in by yourself here. What works is a reminder, and then they bring their week to you.

1. Ask what time suits them on their review day, and say when the first one is: after the first full week of the plan. If they picked other check-in days, ask if they'd like a reminder on those too. If not, take those days out of `coach.check_ins`, and give them the new plan to paste.
2. Ask where they'd like the reminder: their own calendar or phone, or this app if it can really schedule a message. Give them these words for it, to repeat every week:

> Open my page, answer the three questions on the Review page, press Copy this week for my coach, and paste it into my Year Coach chat.

   For any other day, a short one is enough:

> Open my page and log the last few days. If something isn't working, tell my Year Coach chat.

3. If you can create it yourself, say what you'll create and when it runs, and make it once they agree. Look for one you made before, so there's never two. It can only remind them. It must not say how their week went or change the plan, because it can't see either.
4. Check that it exists and that the next one has the right day and time, or ask them to check. Until one has really arrived, say that it's set up but hasn't been tested.
5. If you can't create it, give them the words, the day and the time, and ask them to add it.
6. Tell them how to stop it, and that they can paste their week any time without waiting for a reminder.

"""


def one_file():
    out = [INTRO]
    for name, part in PARTS:
        text = (ROOT / part).read_text(encoding="utf-8")
        text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S).strip()
        text = re.sub(r"\[([^\]]+)\]\((?!http)[^)]+\)", r"\1", text)
        if name == "year-coach":
            text, n = re.subn(r"## Regular check-ins\n.*?(?=^## )", lambda m: CHECK_INS, text, flags=re.S | re.M)
            assert n == 1, "The coach skill needs one Regular check-ins part"
        text = text.replace(" using references/plan-format.md", " using the plan format part of this file")
        out.append(f"---\n\n# Part: {name}\n\n" + re.sub(r"\A# .*\n+", "", text))
    return "\n\n".join(out) + "\n"


if __name__ == "__main__":
    (ROOT / "any-chat").mkdir(exist_ok=True)
    (ROOT / "any-chat/year-coach.md").write_text(one_file(), encoding="utf-8")
    shutil.copyfile(ROOT / "skills/year-companion-site/assets/companion.html", ROOT / "any-chat/companion.html")
    print("Rebuilt any-chat/year-coach.md and any-chat/companion.html")
