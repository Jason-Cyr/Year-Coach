# In Claude: a private page on claude.ai

See [Claude's artifact help](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them). Artifacts are on every plan, and a new one starts out private to its owner. In a chat, making one needs **Cloud code execution and file creation** turned on in Settings. Go by the tools you really have.

## Set it up so check-ins are saved

The page can keep check-ins in the artifact's own database, so the coach can read them without anyone copying text.

1. Build the page without the plan inside it, because the plan goes in the database:
   `python3 scripts/build_site.py --blank --storage claude --out index.html`
2. Make `index.html` an artifact called "My year" (or the name they want). Leave it private. Don't share it or publish it to the web, and don't put it in an artifact that's already shared.
3. Turn on the artifact's database capability, `db`, and lock it to the owner. If your artifact tool describes how to declare capabilities, read that first. The declaration is:
   `{"db": {"rules": [{"path": "", "read": "owner", "write": "owner"}]}}`
4. Check it while it's empty, with what your tools can show you:
   - The artifact reads as private, or visible only to its owner.
   - The declaration you read back is the one in step 3.
   - A test document, `year/day-2000-01-01` with `{"note": "test"}`, can be written and read back. If your tool can read as someone with less access, that read finds nothing. Then delete the test document.

   You can't sign out and look at it as a stranger, so don't claim that you did. If the first two don't hold, or the test document can't be saved, use the next section.
5. Write the plan as the document `year/plan`, read it back, and give them the link. Ask them to tick something, then read `year/day-` for today to check that it was saved. Then have them untick it.

Check-ins are saved as `year/day-2027-01-04` and reviews as `year/review-2027-01-04` (the Monday of that week).

## If you can't use the database

Some Claude sessions can make an artifact but not give it a database. Then give them a file for their own computer. Build with the plan inside and leave storage as `browser`:
`python3 scripts/build_site.py plan.json --out index.html`

Say plainly that check-ins will stay in that one browser, that they may not be kept if the app clears its data, and that the coach will need the "Copy this week for my coach" button on the Review page.

## Good to know

- To change the plan later, write a new `year/plan` with a higher `revision`. The page updates by itself. There's no need to publish again.
- If they save on two devices in the same second, the later save is the one that stays.
- Keep it unshared. Someone they made an editor could change the page's code or its lock.
- On their phone, they can look for it in the Artifacts tab of the Claude app, signed in to the same account. Ask them to try it before you promise it.
