# What goes in plan.json

One JSON object. The companion page and the coach both read it, so keep these names exactly.

```json
{
 "revision": 1,
 "updated": "2027-01-02",
 "year": 2027,
 "name": "Noor",
 "focus": "Make room for what matters",
 "goals": [
  {
   "id": "read",
   "title": "Read and reflect more",
   "why": "I think better when I read, and I miss it.",
   "by_december": "I've finished a book a month and can say what I took from each.",
   "how_ill_know": "A page of notes for each book.",
   "obstacle": "I pick up my phone first.",
   "if_then": "If I reach for my phone, I pick up the book that's on top of it."
  }
 ],
 "actions": [
  {
   "id": "read-pages",
   "goal": "read",
   "title": "Read ten pages",
   "when": "Morning coffee",
   "busy_day": "Two pages",
   "days": ["mon", "tue", "wed", "thu", "fri"]
  }
 ],
 "coach": {
  "tone": "Direct and kind",
  "check_ins": ["mon", "wed", "fri"],
  "review_day": "sun",
  "may_change": ["when", "days"],
  "ask_first": "Before anything gets smaller, including fewer days",
  "message": { "date": "2027-01-02", "text": "Start with the reading. It's the easiest one to get going." }
 },
 "later": ["Learn to bake bread"],
 "changes": []
}
```

- **revision** goes up by one every time the plan changes. The page uses the plan with the highest number.
- **starts** is optional: the first day of the plan, such as `"starts": "2027-01-04"`. Before that day, the page says when it begins, and nothing counts against them. Leave it out if they're starting now.
- **goals:** one to three. **actions:** one or two for each goal.
- **id:** small letters, numbers and hyphens. Never change an action's id, because its check-ins are kept under it.
- **days** or **times_a_week**, never both. Days are `mon tue wed thu fri sat sun`. Use `times_a_week` (1 to 7) when any day will do.
- **may_change** can hold `when`, `days`, `times_a_week` and `busy_day`. An empty list means the coach asks every time. **ask_first** is any limit they set in their own words, and it wins over `may_change`. Leave it out if there isn't one.
- **check_ins** holds any days besides the review day. It can be empty.
- **message** is the short note from the coach that shows on the Today page.
- **changes** is a record of what the coach changed. Add to the end and never remove one:

```json
{ "date": "2027-02-07", "action": "read-pages", "field": "when", "from": "Before bed", "to": "Morning coffee", "why": "Evenings kept getting away from you." }
```

When an action moves between named days and a number of times a week, use the field `days` for both, as in `"from": 5, "to": ["mon", "wed"]`, so the person can put it back in one tap.

When the change is to a goal's `obstacle` or `if_then`, use `"goal": "read"` in place of `"action"`.

If a change has `"undone": true`, the person put it back. Leave it that way.

## Check-ins and reviews

The page writes these, one for each day and one for each week. A review is named for that week's Monday.

```
day 2027-01-05      { "done": { "read-pages": "full" }, "busy": false, "note": "Finished the chapter" }
review 2027-01-04   { "happened": "…", "in_the_way": "…", "changing": "…" }
```

`full` means they did the action, and `small` means the busy-day version. An action that isn't there wasn't logged.

Leave out health numbers, money figures and other people's private details. The page doesn't need them.
