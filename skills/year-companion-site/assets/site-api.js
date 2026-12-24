// Experimental ChatGPT Sites storage adapter. Local and browser storage do not use it.
//
//   import { api } from "./site-api.js";
//   const answer = await api(request, env.DB, {
//     ownerEmail: env.OWNER_EMAIL, ownerId: env.OWNER_ID, authMode: env.SITE_AUTH_MODE
//   });
//   if (answer) return answer;            // otherwise serve the page
//
// Configure ownerEmail and the authenticated stable Site-specific ownerId as server settings.
// Never put either in source or the page. Rows are keyed by the ID, not by mutable email.
// By default the adapter is off. See references/chatgpt.md for the empty-Site identity and
// authentication probes required before the owner may explicitly enable persistent storage.
// These headers are safe to use only behind the platform's confirmed private access boundary.

export const TABLE = `CREATE TABLE IF NOT EXISTS docs (
  owner TEXT NOT NULL,
  key TEXT NOT NULL,
  value TEXT NOT NULL,
  revision INTEGER,
  updated_at TEXT NOT NULL,
  PRIMARY KEY (owner, key)
)`;

const KEY = /^(plan|(day|review)-\d{4}-\d{2}-\d{2})$/;
const LIMIT = 256 * 1024;
const DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"];

const reply = (status, body) => new Response(JSON.stringify(body), {
  status, headers: {"content-type": "application/json; charset=utf-8", "cache-control": "no-store", "x-content-type-options": "nosniff"}
});
const isObject = x => !!x && typeof x === "object" && !Array.isArray(x);
const whole = n => Number.isSafeInteger(n) && n >= 1;
const email = x => String(x || "").trim().toLowerCase();
// Treat the stable ID as opaque, case-sensitive, and reject empty/duplicated header values.
const identity = x => typeof x === "string" && /^[!-~]{1,256}$/.test(x) && !x.includes(",") ? x : "";
const inOrder = x => JSON.stringify(x, (k, v) => isObject(v) ? Object.fromEntries(Object.entries(v).sort(([a], [b]) => a < b ? -1 : 1)) : v);

function isPlan(p) {
  if (!whole(p.revision) || !Array.isArray(p.goals) || !p.goals.length || !Array.isArray(p.actions) || !p.actions.length) return false;
  if (![...p.goals, ...p.actions].every(isObject)) return false;
  const ids = p.goals.map(g => g.id);
  return p.actions.every(a => a.id && a.title && ids.includes(a.goal) &&
    ((Array.isArray(a.days) && a.days.length > 0 && a.days.every(d => DAYS.includes(d))) || (whole(a.times_a_week) && a.times_a_week <= 7)));
}

// A browser sets these two headers itself, so another website can't fake them.
function fromThisSite(request) {
  const site = request.headers.get("sec-fetch-site");
  return site ? site === "same-origin" : request.headers.get("origin") === new URL(request.url).origin;
}

export async function api(request, db, {ownerEmail, ownerId, authMode} = {}) {
  const path = new URL(request.url).pathname;
  if (!path.startsWith("/api/")) return null;
  const owner = email(ownerEmail), visitor = email(request.headers.get("oai-authenticated-user-email"));
  const pinned = identity(ownerId), visitorId = identity(request.headers.get("oai-authenticated-user-id"));
  // Identify/probe modes never touch storage. No mode, invalid mode or missing owner settings
  // must fail closed; simply deploying the adapter cannot enable access to personal data.
  if (!["identify", "probe", "verified"].includes(authMode) || !owner) return reply(503, {error: "experimental site storage is off"});
  if (!visitor || !visitorId) return reply(401, {error: "sign in first"});
  if (visitor !== owner) return reply(403, {error: "not allowed"});
  if (authMode === "identify") {
    return path === "/api/identity" && request.method === "GET"
      ? reply(200, {id: visitorId}) : reply(503, {error: "storage is off"});
  }
  if (!pinned) return reply(503, {error: "OWNER_ID isn't set; storage is off"});
  if (visitorId !== pinned) return reply(403, {error: "not allowed"});
  if (authMode === "probe") {
    if (path === "/api/state" && request.method === "GET") return reply(200, {probe: true});
    if (path === "/api/doc" && request.method === "PUT") {
      if (!fromThisSite(request)) return reply(403, {error: "not allowed"});
      if (!/^application\/json\b/i.test(request.headers.get("content-type") || "")) return reply(415, {error: "send JSON"});
      return reply(200, {probe: true});
    }
    return reply(404, {error: "not found"});
  }
  try {
    if (path === "/api/state" && request.method === "GET") return await state(db, visitorId);
    if (path === "/api/doc" && request.method === "PUT") return await put(request, db, visitorId);
  } catch (e) {
    return reply(500, {error: "that didn't work, so read it again before you retry"});
  }
  return reply(404, {error: "not found"});
}

async function state(db, owner) {
  const {results} = await db.prepare("SELECT key, value FROM docs WHERE owner = ?").bind(owner).all();
  return reply(200, Object.fromEntries(results.map(r => [r.key, JSON.parse(r.value)])));
}

async function put(request, db, owner) {
  if (!fromThisSite(request)) return reply(403, {error: "not allowed"});
  if (!/^application\/json\b/i.test(request.headers.get("content-type") || "")) return reply(415, {error: "send JSON"});
  const length = request.headers.get("content-length");
  if (length !== null && (!/^\d{1,12}$/.test(length) || Number(length) > LIMIT)) return reply(413, {error: "too large"});
  if (!request.body) return reply(400, {error: "not readable"});
  const reader = request.body.getReader(), decoder = new TextDecoder();
  let count = 0, text = "";
  try {
    for (;;) {
      const {done, value} = await reader.read();
      if (done) break;
      count += value.byteLength;
      if (count > LIMIT) { await reader.cancel(); return reply(413, {error: "too large"}); }
      text += decoder.decode(value, {stream: true});
    }
    text += decoder.decode();
  } finally { reader.releaseLock(); }
  let got;
  try { got = JSON.parse(text); } catch (e) { return reply(400, {error: "not readable"}); }
  if (!isObject(got) || !("was" in got) || typeof got.key !== "string" || !KEY.test(got.key) || !isObject(got.value)) return reply(400, {error: "unknown key or value"});
  const {key, value, was} = got, forPlan = key === "plan";
  if (forPlan && !isPlan(value)) return reply(400, {error: "that isn't a finished plan"});

  const row = await db.prepare("SELECT value, revision FROM docs WHERE owner = ? AND key = ?").bind(owner, key).first();
  const now = row ? JSON.parse(row.value) : null;
  if (row && inOrder(now) === inOrder(value)) return reply(200, {ok: true});           // the same save, sent twice
  if (inOrder(now) !== inOrder(was)) return reply(409, {error: "this changed since you read it"});
  if (forPlan && row && value.revision <= row.revision) return reply(409, {error: "there's a newer plan"});

  // One statement checks and saves together. If anything saved in between, it changes no rows and nothing is lost.
  const next = [JSON.stringify(value), forPlan ? value.revision : null, new Date().toISOString()];
  const done = row
    ? await db.prepare("UPDATE docs SET value = ?, revision = ?, updated_at = ? WHERE owner = ? AND key = ? AND value = ?" + (forPlan ? " AND revision < ?" : ""))
        .bind(...next, owner, key, row.value, ...(forPlan ? [value.revision] : [])).run()
    : await db.prepare("INSERT INTO docs (value, revision, updated_at, owner, key) VALUES (?, ?, ?, ?, ?) ON CONFLICT (owner, key) DO NOTHING")
        .bind(...next, owner, key).run();
  return done.meta.changes === 1 ? reply(200, {ok: true}) : reply(409, {error: "this changed since you read it"});
}
