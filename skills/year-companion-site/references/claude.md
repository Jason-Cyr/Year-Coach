# In Claude: a private page on claude.ai

See [Claude's artifact help](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them). Creation, personal storage and phone access depend on the account and tools available. Use this route only if the actual artifact is owner-private and supports a verified owner-only personal database. Never use shared storage or a publicly published artifact with a personal plan.

## Set it up so check-ins are saved

The page can keep check-ins in the artifact's own database if the supported personal storage and permissions work. Test these on an empty artifact before you put a real plan inside; do not assume cross-device saving or coach access.

1. Build the page without the plan inside it, because the plan goes in the database:
   `python3 scripts/build_site.py --blank --storage claude --out index.html`
2. Create an unshared owner-private artifact called "My year" (or the name they want). If the available tool requires publishing a legacy artifact to turn on storage, explain the access implications and ask before doing it. Never publish to a public audience.
3. Turn on the artifact's database capability, `db`, and lock it to the owner. If your artifact tool describes how to declare capabilities, read that first. The declaration is:
   `{"db": {"rules": [{"path": "", "read": "owner", "write": "owner"}]}}`
4. Verify owner-only access while empty, including refusal of a signed-out viewer, and verify the owner-only personal database with a synthetic record. Test that the coach can read it if you intend to claim this. If you cannot verify storage and sharing, use the local/browser route. Only after verification and agreement write the plan as the document `year/plan`.
5. Read it back, and give them the link.

Check-ins are saved as `year/day-2027-01-04` and reviews as `year/review-2027-01-04` (the Monday of that week).

## If you can't use the database

Some Claude sessions can make an artifact but not give it a database. Use a local browser page, not a hosted or shared artifact containing the plan. Build with the plan inside and leave storage as `browser`:
`python3 scripts/build_site.py plan.json --out index.html`

Say plainly that check-ins will stay in that one browser, that they may not be kept if the app clears its data, and that the coach will need the "Copy this week for my coach" button on the Review page.

## Good to know

- To change the plan later, write a new `year/plan` with a higher `revision`. The page updates by itself. There's no need to publish again.
- If they save on two devices in the same second, the later save is the one that stays.
- Keep the artifact unshared. Even personal storage may be accessible to the owner or an editor who can change the code. Do not broaden access or attach information to a shared artifact.
- They may be able to open it from the Artifacts list on their phone, signed in to the same account; verify this before promising it.
