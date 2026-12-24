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

You're in a chat that may not be able to save files, so keep the plan in the conversation. Where a part mentions a folder or a script, skip it. Where it mentions another skill, use the part of this file with that name.
"""


def one_file():
    out = [INTRO]
    for name, part in PARTS:
        text = (ROOT / part).read_text(encoding="utf-8")
        text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S).strip()
        text = re.sub(r"\[([^\]]+)\]\((?!http)[^)]+\)", r"\1", text)
        out.append(f"---\n\n# Part: {name}\n\n" + re.sub(r"\A# .*\n+", "", text))
    return "\n\n".join(out) + "\n"


if __name__ == "__main__":
    (ROOT / "any-chat").mkdir(exist_ok=True)
    (ROOT / "any-chat/year-coach.md").write_text(one_file(), encoding="utf-8")
    shutil.copyfile(ROOT / "skills/year-companion-site/assets/companion.html", ROOT / "any-chat/companion.html")
    print("Rebuilt any-chat/year-coach.md and any-chat/companion.html")
