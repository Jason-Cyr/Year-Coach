"""Checks for the kit. Run from its folder: python3 -m unittest discover tests"""
import copy, http.client, importlib.util, json, re, shutil, subprocess, tempfile, threading, unittest, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


site = load("skills/year-companion-site/scripts/build_site.py")
serve = load("skills/year-companion-site/scripts/serve.py")
one = load("tools/make_one_file.py")
PLAN = json.loads((ROOT / "examples/plan.json").read_text())


class Plans(unittest.TestCase):
    def test_example_is_ready(self):
        self.assertEqual(site.problems(PLAN), [])

    def test_format_page_example_is_ready(self):
        text = (ROOT / "skills/year-goals/references/plan-format.md").read_text()
        self.assertEqual(site.problems(json.loads(re.search(r"```json\n(.*?)```", text, re.S)[1])), [])

    def test_bad_plans_are_caught(self):
        def changed(f):
            p = copy.deepcopy(PLAN); f(p); return site.problems(p)
        self.assertTrue(changed(lambda p: p["goals"].append({**p["goals"][0], "id": "x"})))
        self.assertTrue(changed(lambda p: p["actions"][0].pop("busy_day")))
        self.assertTrue(changed(lambda p: p["actions"][1].update(times_a_week=3)))
        self.assertTrue(changed(lambda p: p["actions"][1].update(days=["funday"])))
        self.assertTrue(changed(lambda p: p["actions"][1].update(id="walk")))
        self.assertTrue(changed(lambda p: p["coach"].update(may_change=["title"])))
        self.assertTrue(site.problems([]))
        for d in ("soon", "2027-02-30", 5, ""):
            self.assertTrue(changed(lambda p: p.update(starts=d)), d)
        self.assertFalse(changed(lambda p: p.update(starts="2027-01-04")))
        self.assertTrue(changed(lambda p: p["coach"]["check_ins"].append(p["coach"]["review_day"])))

    def test_plan_text_cannot_break_the_page(self):
        p = copy.deepcopy(PLAN); p["focus"] = "</script><script>alert(1)</script> \\1"
        page = site.build(p, "browser")
        block = re.search(r'id="plan">(.*?)</script>', page, re.S)[1]
        self.assertEqual(json.loads(block)["focus"], p["focus"])

    def test_storage_is_set(self):
        for s in ("browser", "claude", "server"):
            self.assertIn(f'name="year-coach-storage" content="{s}"', site.build(None, s))


class Server(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.folder = Path(self.tmp.name)
        (self.folder / "plan.json").write_text(json.dumps(PLAN)); (self.folder / "index.html").write_text(site.build(None, "server"))
        self.s = serve.make_server(self.folder, 0); self.url = f"http://localhost:{self.s.server_address[1]}"
        threading.Thread(target=self.s.serve_forever, daemon=True).start()

    def tearDown(self):
        self.s.shutdown(); self.s.server_close(); self.tmp.cleanup()

    def call(self, path, body=None, **headers):
        r = urllib.request.Request(self.url + path, method="PUT" if body is not None else "GET", data=body and json.dumps(body).encode(), headers=headers)
        try:
            with urllib.request.urlopen(r) as got: return got.status, got.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()

    def test_saves_and_reads_back(self):
        self.assertEqual(self.call("/api/doc", {"key": "day-2027-01-04", "value": {"done": {"walk": "full"}}, "was": None})[0], 200)
        state = json.loads(self.call("/api/state")[1])
        self.assertEqual(state["day-2027-01-04"]["done"]["walk"], "full")
        self.assertEqual(state["plan"]["name"], "Noor")
        self.assertTrue((self.folder / "check-ins/2027-01-04.json").exists())

    def test_refuses_what_it_should(self):
        for key in ("../x", "day-2027-01-04/../../x", "notes", "day-2027-01-04\n"):
            self.assertEqual(self.call("/api/doc", {"key": key, "value": {}, "was": None})[0], 400, key)
        self.assertEqual(self.call("/api/doc", {"key": "plan", "value": [], "was": PLAN})[0], 400)
        self.assertEqual(self.call("/api/doc", {"key": "plan", "value": {}}, Origin="https://example.com")[0], 403)
        self.assertEqual(self.call("/api/state", Host="example.com")[0], 403)
        self.assertEqual(self.call("/plan.json")[0], 404)
        self.assertEqual(self.call("/api/doc", {"key": "plan", "value": {**PLAN, "focus": "old"}, "was": PLAN})[0], 409)
        self.assertEqual(self.call("/api/doc", {"key": "plan", "value": {**PLAN, "revision": 2}, "was": PLAN})[0], 200)

    def saved(self):
        return json.loads(self.call("/api/state")[1])

    def race(self, bodies):
        """Send every body at the same moment and return the status codes."""
        gate, out = threading.Barrier(len(bodies)), [None] * len(bodies)
        def go(i):
            gate.wait(); out[i] = self.call("/api/doc", bodies[i])[0]
        ts = [threading.Thread(target=go, args=(i,)) for i in range(len(bodies))]
        for t in ts: t.start()
        for t in ts: t.join()
        return out

    def test_one_of_two_competing_plans_wins(self):
        now = PLAN
        for n in range(2, 22):
            plans = [{**PLAN, "revision": n, "focus": f"copy {i}"} for i in range(5)]
            codes = self.race([{"key": "plan", "value": p, "was": now} for p in plans])
            self.assertEqual(sorted(codes), [200, 409, 409, 409, 409])
            now = self.saved()["plan"]
            self.assertEqual(now, plans[codes.index(200)])

    def test_no_check_in_is_lost(self):
        """Five windows each add their own tick to the same day, reading again when they're told to."""
        key = "day-2027-01-05"
        def add(i):
            while True:
                was = self.saved().get(key)
                value = {"done": {**(was or {}).get("done", {}), f"a{i}": "full"}}
                code = self.call("/api/doc", {"key": key, "value": value, "was": was})[0]
                if code == 200: return
                self.assertEqual(code, 409)
        ts = [threading.Thread(target=add, args=(i,)) for i in range(5)]
        for t in ts: t.start()
        for t in ts: t.join()
        self.assertEqual(len(self.saved()[key]["done"]), 5)

    def test_same_save_twice_is_fine(self):
        body = {"key": "plan", "value": {**PLAN, "revision": 2}, "was": PLAN}
        self.assertEqual([self.call("/api/doc", body)[0] for _ in range(3)], [200, 200, 200])
        self.assertEqual(self.call("/api/doc", {"key": "plan", "value": {**PLAN, "revision": 3}, "was": PLAN})[0], 409)

    def test_bad_saves_leave_the_plan_alone(self):
        before = (self.folder / "plan.json").read_bytes()
        bad = [{**PLAN, "revision": r} for r in (2.5, "2", True, None, 0, -1)] + [{}, {**PLAN, "revision": 2, "goals": []}, {**PLAN, "revision": 2, "actions": [1]}, {**PLAN, "revision": 2, "focus": "\ud800"}]
        for value in bad:
            self.assertEqual(self.call("/api/doc", {"key": "plan", "value": value, "was": PLAN})[0], 400, value)
        self.assertEqual(self.call("/api/doc", {"key": "plan", "value": {**PLAN, "revision": 2}})[0], 400, "no was")
        self.assertEqual(self.call("/api/doc", {"key": "plan", "value": {**PLAN, "revision": 2, "focus": float("nan")}, "was": PLAN})[0], 400)
        for length in ("abc", "-5", "", "999999999"):
            c = http.client.HTTPConnection("localhost", self.s.server_address[1], timeout=5)
            c.putrequest("PUT", "/api/doc"); c.putheader("content-length", length); c.endheaders()
            self.assertEqual(c.getresponse().status, 413, length); c.close()
        self.assertEqual((self.folder / "plan.json").read_bytes(), before)
        self.assertEqual([f.name for f in self.folder.glob("*.tmp")], [])

    def test_a_plan_that_cannot_be_read_is_not_replaced(self):
        (self.folder / "plan.json").write_text('{"half": ')
        self.assertEqual(self.call("/api/doc", {"key": "plan", "value": {**PLAN, "revision": 9}, "was": None})[0], 500)
        self.assertEqual((self.folder / "plan.json").read_text(), '{"half": ')


class Site(unittest.TestCase):
    def test_site_api(self):
        """Who gets in, and competing saves, for the ChatGPT Sites route. Runs on this computer with a stand-in for D1."""
        node = shutil.which("node")
        if not node or subprocess.run([node, "-e", "require('node:sqlite')"], capture_output=True).returncode:
            self.skipTest("needs Node 22.13 or newer")
        got = subprocess.run([node, "--no-warnings", "--test", str(ROOT / "tests/test_site_api.mjs")], capture_output=True, text=True)
        self.assertEqual(got.returncode, 0, got.stdout + got.stderr)


class Files(unittest.TestCase):
    def test_any_chat_is_up_to_date(self):
        self.assertEqual((ROOT / "any-chat/year-coach.md").read_text(), one.one_file(), "Run python3 tools/make_one_file.py")
        self.assertEqual((ROOT / "any-chat/companion.html").read_bytes(), (ROOT / "skills/year-companion-site/assets/companion.html").read_bytes())

    def test_any_chat_stands_alone(self):
        """The one-file version can't send its reader to files that aren't attached."""
        text = one.one_file()
        for gone in ("references/", "schedule.md", "SKILL.md", "scripts/", "2000-01-01", "AGENTS.md"):
            self.assertNotIn(gone, text)
        for here in ("## Regular check-ins", "you can't check in by yourself here", "press Copy this week for my coach", "## Improving the system", '"revision": 1'):
            self.assertIn(here, text)

    def test_scheduled_test_is_read_only(self):
        """In every scheduled prompt, the test comes first and stops the run."""
        text = (ROOT / "skills/year-coach/references/schedule.md").read_text()
        first = re.search(r"^> First, look for a check-in dated 2000-01-01.*$", text, re.M)[0]
        for words in ("only a test", "and stop", "don't change or save anything"):
            self.assertIn(words, first)
        self.assertLess(text.index(first), text.index("> Use the year-coach skill"))

    def test_links_and_skill_names(self):
        for f in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\((?!https?:|#)([^)#]+)", f.read_text()):
                self.assertTrue((f.parent / link).exists(), f"{f}: {link}")
        for f in ROOT.glob("skills/*/SKILL.md"):
            head = f.read_text().split("---")[1]
            self.assertIn(f"name: {f.parent.name}\n", head)
            self.assertLess(len(head.split("description:")[1].strip()), 1024)


if __name__ == "__main__":
    unittest.main()
