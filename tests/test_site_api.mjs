// Checks for skills/year-companion-site/assets/site-api.js. Run: node --test tests/test_site_api.mjs
// It uses SQLite, which is what D1 is built on, as a stand-in. It can't show that a real site's sign-in works.
import {test} from "node:test";
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {DatabaseSync} from "node:sqlite";

const root = new URL("../", import.meta.url);
const source = readFileSync(new URL("skills/year-companion-site/assets/site-api.js", root), "utf8");
const {api, TABLE} = await import("data:text/javascript;base64," + Buffer.from(source).toString("base64"));
const PLAN = JSON.parse(readFileSync(new URL("examples/plan.json", root), "utf8"));
const OWNER = "noor@example.com", OWNER_ID = "user_test_noor_site_opaque", SITE = "https://noor-year.example", DAY = "day-2027-01-04";

function setup() {
  const sql = new DatabaseSync(":memory:"); sql.exec(TABLE);
  const later = () => new Promise(r => setTimeout(r, Math.random() * 3));   // let other requests in between, as a network does
  const db = {prepare: q => ({bind: (...v) => ({
    async first() { await later(); return sql.prepare(q).get(...v) ?? null; },
    async all() { await later(); return {results: sql.prepare(q).all(...v)}; },
    async run() { await later(); const r = sql.prepare(q).run(...v); await later(); return {meta: {changes: Number(r.changes)}}; }
  })})};
  const call = async (path, {body, who = OWNER, whoId = OWNER_ID, owner = OWNER, ownerId = OWNER_ID, mode = "verified", method, headers = {}, raw} = {}) => {
    const h = {...(who ? {"oai-authenticated-user-email": who} : {}), ...(whoId ? {"oai-authenticated-user-id": whoId} : {}), ...(body || raw ? {"content-type": "application/json", "sec-fetch-site": "same-origin"} : {}), ...headers};
    for (const k in h) if (h[k] === null) delete h[k];
    const r = await api(new Request(SITE + path, {method: method || (body || raw ? "PUT" : "GET"), headers: h, body: raw || (body && JSON.stringify(body))}), db, {ownerEmail: owner, ownerId, authMode: mode});
    return r && {status: r.status, body: await r.json(), headers: r.headers};
  };
  return {sql, call, put: (key, value, was = null, o) => call("/api/doc", {body: {key, value, was}, ...o}), all: async () => (await call("/api/state")).body, rows: () => sql.prepare("SELECT * FROM docs").all()};
}

test("only the owner gets in, on both addresses", async () => {
  const s = setup(); await s.put("plan", PLAN);
  const before = s.rows();
  for (const [o, code] of [[{who: null}, 401], [{who: "  "}, 401], [{who: "someone@example.com"}, 403], [{who: OWNER + ".example"}, 403], [{whoId: null}, 401], [{whoId: " "}, 401], [{whoId: "other_id"}, 403], [{whoId: OWNER_ID + ", other"}, 401], [{owner: null}, 503], [{owner: ""}, 503], [{ownerId: null}, 503], [{mode: "off"}, 503], [{mode: "unexpected"}, 503]]) {
    const read = await s.call("/api/state", o), write = await s.put("plan", {...PLAN, revision: 2}, PLAN, o);
    assert.equal(read.status, code); assert.equal(write.status, code);
    assert.deepEqual(Object.keys(read.body), ["error"]);
  }
  assert.deepEqual(s.rows(), before);
  assert.equal((await s.call("/api/state", {who: "Noor@Example.com "})).status, 200);
  assert.equal(await s.call("/"), null);
});

test("nobody can say who they are in the request, and rows stay with their owner", async () => {
  const s = setup(); await s.put(DAY, {done: {walk: "full"}});
  assert.equal((await s.call("/api/state?owner=" + OWNER, {who: "x@example.com"})).status, 403);
  await s.call("/api/doc", {body: {key: DAY, value: {note: "mine"}, was: null, owner: OWNER}, who: "x@example.com", owner: "x@example.com", whoId: "other_id", ownerId: "other_id"});
  assert.deepEqual((await s.all())[DAY], {done: {walk: "full"}});
  assert.equal(s.rows().length, 2);
  assert.equal(s.rows().find(r => r.owner === OWNER_ID).owner, OWNER_ID);
  assert.equal((await s.call("/api/state", {who: "new@example.com", owner: "new@example.com"})).body[DAY].done.walk, "full");
  assert.deepEqual((await s.call("/api/state", {whoId: "new_account_id", ownerId: "new_account_id"})).body, {});
});

test("answers aren't kept by the browser", async () => {
  const s = setup();
  for (const r of [await s.call("/api/state"), await s.call("/api/state", {who: null}), await s.put(DAY, {})]) assert.equal(r.headers.get("cache-control"), "no-store");
});

test("other websites can't save", async () => {
  const s = setup();
  for (const headers of [{"sec-fetch-site": "cross-site"}, {"sec-fetch-site": "same-site"}, {"sec-fetch-site": "none"}, {"sec-fetch-site": null}, {"sec-fetch-site": null, origin: "https://evil.example"}])
    assert.equal((await s.put(DAY, {}, null, {headers})).status, 403);
  assert.equal((await s.put(DAY, {}, null, {headers: {"content-type": "text/plain"}})).status, 415);
  assert.equal(s.rows().length, 0);
  assert.equal((await s.put(DAY, {}, null, {headers: {"sec-fetch-site": null, origin: SITE}})).status, 200);
});

test("one of several competing plans wins", async () => {
  const s = setup(); await s.put("plan", PLAN); let now = PLAN;
  for (let n = 2; n < 22; n++) {
    const plans = [0, 1, 2, 3, 4].map(i => ({...PLAN, revision: n, focus: "copy " + i}));
    const codes = (await Promise.all(plans.map(p => s.put("plan", p, now)))).map(r => r.status);
    assert.deepEqual([...codes].sort(), [200, 409, 409, 409, 409]);
    now = (await s.all()).plan; assert.deepEqual(now, plans[codes.indexOf(200)]);
  }
  assert.equal((await s.put("plan", {...PLAN, focus: "old"}, now)).status, 409);
  assert.equal(s.rows()[0].revision, 21);
});

test("the first save of a day can't be overwritten by another first save", async () => {
  const s = setup();
  const codes = (await Promise.all([0, 1, 2].map(i => s.put(DAY, {note: "n" + i})))).map(r => r.status);
  assert.deepEqual([...codes].sort(), [200, 409, 409]);
});

test("no check-in is lost when windows save together", async () => {
  const s = setup();
  await Promise.all([0, 1, 2, 3, 4].map(async i => {
    for (;;) {
      const was = (await s.all())[DAY] ?? null, r = await s.put(DAY, {done: {...was?.done, ["a" + i]: "full"}}, was);
      if (r.status === 200) return; assert.equal(r.status, 409);
    }
  }));
  assert.equal(Object.keys((await s.all())[DAY].done).length, 5);
});

test("the same save sent twice is fine", async () => {
  const s = setup(); await s.put("plan", PLAN); const next = {...PLAN, revision: 2};
  for (let i = 0; i < 3; i++) assert.equal((await s.put("plan", next, PLAN)).status, 200);
});

test("bad saves change nothing", async () => {
  const s = setup(); await s.put("plan", PLAN); const before = s.rows();
  for (const revision of [2.5, "2", true, null, 0, -1]) assert.equal((await s.put("plan", {...PLAN, revision}, PLAN)).status, 400);
  for (const p of [{}, [], "x", {...PLAN, revision: 2, goals: []}, {...PLAN, revision: 2, actions: [1]}]) assert.equal((await s.put("plan", p, PLAN)).status, 400);
  for (const key of ["../x", "notes", DAY + "\n", "__proto__", 5]) assert.equal((await s.put(key, {})).status, 400);
  assert.equal((await s.call("/api/doc", {body: {key: "plan", value: {...PLAN, revision: 2}}})).status, 400);
  assert.equal((await s.call("/api/doc", {raw: "{"})).status, 400);
  assert.equal((await s.put(DAY, {note: "x".repeat(300000)})).status, 413);
  assert.equal((await s.call("/api/doc", {method: "DELETE"})).status, 404);
  assert.deepEqual(s.rows(), before);
});

test("fresh deployment is disabled; identify and probe cannot read or write any records", async () => {
  const s = setup(); await s.put("plan", PLAN);
  const before = s.rows();
  for (const mode of ["", null, "disabled"]) {
    assert.equal((await s.call("/api/state", {mode})).status, 503);
    assert.equal((await s.put(DAY, {}, null, {mode})).status, 503);
  }
  assert.deepEqual((await s.call("/api/identity", {mode: "identify", ownerId: null})).body, {id: OWNER_ID});
  assert.equal((await s.call("/api/identity", {mode: "identify", whoId: null})).status, 401);
  assert.equal((await s.call("/api/identity", {mode: "identify", who: "someone@example.com"})).status, 403);
  assert.equal((await s.call("/api/state", {mode: "identify"})).status, 503);
  assert.equal((await s.put(DAY, {}, null, {mode: "identify"})).status, 503);
  assert.deepEqual((await s.call("/api/state", {mode: "probe"})).body, {probe: true});
  assert.deepEqual((await s.put(DAY, {}, null, {mode: "probe"})).body, {probe: true});
  assert.equal((await s.call("/api/state", {mode: "probe", whoId: "someone-else"})).status, 403);
  assert.equal((await s.put(DAY, {}, null, {mode: "probe", whoId: null})).status, 401);
  assert.equal((await s.put(DAY, {}, null, {mode: "probe", headers: {"sec-fetch-site": "cross-site"}})).status, 403);
  assert.equal((await s.call("/api/identity", {mode: "verified"})).status, 404);
  assert.deepEqual(s.rows(), before);
});
