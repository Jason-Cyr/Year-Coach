# In ChatGPT: an experimental private site

Start with [on-your-computer.md](on-your-computer.md) or [any-other-chat.md](any-other-chat.md). The ChatGPT Sites route is **experimental, off by default and not tested on a real hosted Site**. Offer it only if the person wants a hosted page on their phone, has Sites and explicitly agrees to creating and testing an empty private Site. Do not put a real plan in an unverified Site.

See [OpenAI's Sites guide](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites) for availability, sharing, hosting usage and current setup. Go by the tools actually available in the session.

## Set up the empty test Site

Keep `assets/companion.html` as the page, and use `assets/site-api.js` as it is for saving.

1. Build the page without the plan inside it: `python3 scripts/build_site.py --blank --storage server --out index.html`
2. Add a D1 database to the Site, and create the table in `TABLE` in `site-api.js`. Start with no records.
3. Set the Site to owner-only access. Check its sharing settings before any deployment, because deployment can make it live. Never broaden access just to make a test or coach work.
4. Add server-only settings `OWNER_EMAIL` (the email the owner signs in to ChatGPT with), `OWNER_ID` (initially unset) and `SITE_AUTH_MODE` (initially unset). Keep them out of the code, browser, logs and public repository. Route every API request through `api(request, database, {ownerEmail: OWNER_EMAIL, ownerId: OWNER_ID, authMode: SITE_AUTH_MODE})` first. When it returns an answer, send that. Otherwise serve the blank page at `/`. Without explicit mode settings, storage is off.
5. With the owner's approval, deploy the empty owner-only Site in `identify` mode (`SITE_AUTH_MODE=identify`). Have them open `/api/identity` while signed in. The adapter returns only the ID in that request, if its authenticated email matches `OWNER_EMAIL`. Store that opaque ID in the private server-side `OWNER_ID` setting, then set `SITE_AUTH_MODE=probe`. Do not log or share the ID. If you cannot obtain it reliably from the actual signed-in Site, stop. Do not ask the model to guess it or copy a different Site's ID. The ID is stable within a Site and different across Sites.

Both identity headers (`oai-authenticated-user-id` and `oai-authenticated-user-email`) must be present. The pinned Site-specific ID controls record ownership, and the email is an additional owner guard. Neither an ID nor an email supplied by a browser or script proves authentication. Rely on those headers only after verifying the hosting platform's private access boundary on this actual, empty Site. The local tests cannot prove how the host handles a forged header.

## Check access before storing anything

6. In `probe` mode, both `GET /api/state` and `PUT /api/doc` should return `{"probe": true}` to the signed-in owner. They must not read or save records in this mode. Use a same-origin JSON PUT with synthetic data and no personal information. Verify that:
   - Signed out, `GET /api/state`, `PUT /api/doc`, `GET /api/identity` and `/` do not provide API access or the page. A sign-in redirect or refusal is expected; do not follow redirects to treat a login page as a successful API response.
   - Signed out, repeat both API GET and PUT with **both** `oai-authenticated-user-email` and `oai-authenticated-user-id` manually set to the configured owner values. Neither may return success or data. Do not use a bypass token, cookies or an authenticated session. For PUT, also set a valid same-origin Origin and JSON content type so this tests the identity guard rather than merely failing the content-type check.
   - If an independent non-owner session is already available with permission, it must be refused even when claiming those owner headers. Do not share the Site to arrange this test.
   - If a check fails, is blocked, or you cannot independently check signed-out and forged headers, leave storage off, take down the empty test Site with the owner's approval if needed, and use another route. No real plan goes in.

7. Only after those checks pass and the owner explicitly agrees, set `SITE_AUTH_MODE=verified`. Retest signed-out and forged headers against the same endpoints in this mode **before** importing a plan. Use a fictional test record to verify owner-only reading, writing, conflict handling and persistence. If any check fails, disable storage again. Remove only synthetic records with the owner's approval, or start an empty database and repeat the checks. Leave the Site owner-only. Do not import any personal information until verification is complete.
8. Have the person open the Site signed in, and paste their real plan into the box. Tick an action, reload, and check that it's still ticked. Then untick it. Have them open it on their phone signed in to the same account. Tell them which parts you couldn't check.

| Address | What it does in verified mode |
|---|---|
| `GET /api/state` | Returns everything the pinned owner has saved, or `{}` |
| `PUT /api/doc` | Takes `{"key": "…", "value": {…}, "was": {…}}` and saves it. `was` is the copy the change was made to, or `null` if there wasn't one. Conflicting updates return 409 and change nothing. |

## Good to know

- **Cost:** check the current hosting limits and usage in the official Sites guide before enabling hosting or spending credits.
- **The coach:** this kit does not create a scheduled task or an unattended connection to the Site. Until a scheduled run has been separately set up with consent and proven to read the right plan, use the "Copy this week for my coach" button on the Review page. The coach gives back an updated plan, and they paste it on the Plan page.
- **If they change the email on their ChatGPT account:** verify it is still the same stable Site-specific owner ID before updating only `OWNER_EMAIL`. Never reassign records to a new account or assume two Sites share IDs. Have them copy a backup from the Plan page first.
- **If access or sharing settings change:** disable storage, verify owner-only access again and repeat the probes before restoring it.

## If the checks don't pass, or you can't do them

- **On their computer:** [on-your-computer.md](on-your-computer.md), when they have an agent that can read and write local files.
- **In one browser:** give them `companion.html` and their plan as a block of text, as [any-other-chat.md](any-other-chat.md) says. Nothing from the page goes online, and check-ins stay in that one browser.
