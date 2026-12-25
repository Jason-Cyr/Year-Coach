# On their computer: a page with files behind it

For Codex, the ChatGPT desktop app, Claude Code, Cursor, or any agent that can read and write files. Everything stays in one folder, and the coach can read the check-ins and adjust the plan without anyone copying text.

It needs Python 3, which many computers already have. Check with `python3 --version` (on Windows, `py --version`). If it isn't there, ask before you install it.

1. Use a folder of their own, outside this kit. `my-year` in their home folder is a good default. Say where it is.
2. Put these in it:
   - `plan.json`
   - `index.html`, built with `python3 scripts/build_site.py --blank --storage server --out ~/my-year/index.html`, run from this skill's folder
   - `serve.py`, copied from `scripts/`
   - the opener, copied from `assets/`: `Open my year.command` on a Mac, or `Open my year.bat` on Windows. On a Mac, make sure it can run: `chmod +x "Open my year.command"`. On Linux, copy `Open my year.command` as `open-my-year.sh` and make it runnable
   - a copy of the `skills` folder, in `.agents/skills` for Codex or `.claude/skills` for Claude Code, so the coach is there next time
3. Start it in the background from that folder with `python3 serve.py --open`. It prints the address, usually `http://localhost:2027`. If that one is taken, it picks the next free one.
4. Tick an action, and check that a file shows up in `check-ins`. Then untick it.

Leave it running when you finish. It stops when the computer restarts, and in some tools when this session closes. To open it again they double-click **Open my year** in the folder, so tell them that instead of giving them a command. If they'd like it to start by itself, offer to set that up, and ask first because it changes their computer's settings.

## What's in the folder

| | |
|---|---|
| `interview.md` | What they told you, in short |
| `plan.json` | The plan the page shows |
| `check-ins/2027-01-04.json` | One small file for each day they logged something |
| `reviews/2027-01-04.json` | One for each weekly review, named for that week's Monday |

## Good to know

- `serve.py` saves one thing at a time and refuses a save made to an older copy, so two open windows can't wipe out each other's check-ins. If you change `plan.json` yourself, read it again right before you write it, and raise `revision` by one.
- Only that computer can open the page. It isn't on the internet, and a phone can't reach it. If they want it on their phone, use the Claude or ChatGPT route instead.
- If they keep the folder in Git, the repository should be private.
- If Python isn't an option, build with the plan inside and storage left as `browser`, and open `index.html` by double-clicking it. Check-ins then stay in that browser, and the coach needs the copy button on the Review page.
