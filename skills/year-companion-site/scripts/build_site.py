#!/usr/bin/env python3
"""Check a Year Coach plan and put it into the companion page.

  python3 build_site.py plan.json --check
  python3 build_site.py plan.json --out index.html
  python3 build_site.py plan.json --out index.html --storage server
  python3 build_site.py --blank --out index.html --storage claude

Storage: browser (default), claude (a private Claude artifact), server (serve.py or a hosted site with the same two addresses).
Uses only Python's standard library.
"""
import argparse, json, re, sys
from datetime import date
from pathlib import Path

DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
MAY_CHANGE = ["when", "days", "times_a_week", "busy_day"]
TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "companion.html"


def problems(plan):
    """Return plain-language problems. An empty list means the plan is ready."""
    if not isinstance(plan, dict):
        return ["The plan should be one JSON object."]
    out = []
    goals, actions = plan.get("goals"), plan.get("actions")
    if not isinstance(plan.get("revision"), int) or plan["revision"] < 1:
        out.append("revision should be a whole number, starting at 1.")
    if not isinstance(goals, list) or not goals:
        return out + ["There are no goals."]
    if not isinstance(actions, list) or not actions:
        return out + ["There are no actions."]
    if len(goals) > 3:
        out.append(f"There are {len(goals)} goals. Keep it to three, and park the rest.")
    ids = [g.get("id") for g in goals]
    if len(set(ids)) != len(ids) or not all(ids):
        out.append("Every goal needs its own id.")
    for g in goals:
        for field in ("title", "by_december", "how_ill_know", "obstacle", "if_then"):
            if not str(g.get(field) or "").strip():
                out.append(f'The goal "{g.get("title", "?")}" has no {field}.')
        n = sum(a.get("goal") == g.get("id") for a in actions)
        if n == 0:
            out.append(f'The goal "{g.get("title", "?")}" has no action.')
        if n > 2:
            out.append(f'The goal "{g.get("title", "?")}" has {n} actions. Keep it to two.')
    seen = set()
    for a in actions:
        name = a.get("title", "?")
        if not re.fullmatch(r"[a-z0-9-]{1,40}", str(a.get("id") or "")) or a["id"] in seen:
            out.append(f'The action "{name}" needs its own id, in small letters, numbers and hyphens.')
        seen.add(a.get("id"))
        if a.get("goal") not in ids:
            out.append(f'The action "{name}" is not tied to a goal.')
        for field in ("title", "when", "busy_day"):
            if not str(a.get(field) or "").strip():
                out.append(f'The action "{name}" has no {field}.')
        days, times = a.get("days"), a.get("times_a_week")
        if bool(days) == bool(times):
            out.append(f'The action "{name}" needs either days or times_a_week, and not both.')
        elif days and (not isinstance(days, list) or any(d not in DAYS for d in days) or len(set(days)) != len(days)):
            out.append(f'The days for "{name}" should come from {", ".join(DAYS)}.')
        elif times and (not isinstance(times, int) or not 1 <= times <= 7):
            out.append(f'times_a_week for "{name}" should be from 1 to 7.')
    starts = plan.get("starts")
    try:
        if starts is not None and (not isinstance(starts, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", starts) or not date.fromisoformat(starts)):
            raise ValueError
    except ValueError:
        out.append("starts should be a real date, like 2027-01-04. Leave it out to start now.")
    coach = plan.get("coach") or {}
    if coach.get("review_day") and coach["review_day"] in coach.get("check_ins", []):
        out.append("The review day is also in check_ins. Take it out of check_ins, so they don't get both on one day.")
    for f in coach.get("may_change", []):
        if f not in MAY_CHANGE:
            out.append(f'The coach can\'t be given "{f}" to change alone. Use {", ".join(MAY_CHANGE)}.')
    for d in coach.get("check_ins", []) + ([coach["review_day"]] if coach.get("review_day") else []):
        if d not in DAYS:
            out.append(f'"{d}" is not a day this page knows.')
    return out


def build(plan, storage, template=TEMPLATE):
    page = Path(template).read_text(encoding="utf-8")
    # "<" is written as \u003c so nothing in a plan can end the script block early.
    data = "null" if plan is None else json.dumps(plan, ensure_ascii=False, indent=1).replace("<", "\\u003c")
    page, a = re.subn(r'(<script type="application/json" id="plan">).*?(</script>)', lambda m: m[1] + data + m[2], page, count=1, flags=re.S)
    page, b = re.subn(r'(<meta name="year-coach-storage" content=")\w+(")', lambda m: m[1] + storage + m[2], page, count=1)
    if a != 1 or b != 1:
        sys.exit("companion.html is missing its plan block or its storage line. Fetch a fresh copy of the kit.")
    return page


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan", nargs="?")
    ap.add_argument("--blank", action="store_true", help="build the page with no plan inside it")
    ap.add_argument("--check", action="store_true", help="only check the plan")
    ap.add_argument("--out", default="index.html")
    ap.add_argument("--storage", choices=["browser", "claude", "server"], default="browser")
    a = ap.parse_args()
    if not a.plan and not a.blank:
        ap.error("give a plan file, or use --blank")
    plan = None
    if a.plan:
        try:
            plan = json.loads(Path(a.plan).read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            sys.exit(f"Can't read {a.plan}: {e}")
        bad = problems(plan)
        if bad:
            sys.exit("The plan isn't ready yet:\n- " + "\n- ".join(bad))
        print(f"The plan is ready: {len(plan['goals'])} goals, {len(plan['actions'])} actions.")
    if a.check:
        return
    Path(a.out).write_text(build(None if a.blank else plan, a.storage), encoding="utf-8")
    print(f"Wrote {a.out}")


if __name__ == "__main__":
    main()
