#!/usr/bin/env python3
"""Run the companion page on this computer and keep its check-ins as plain files.

  python3 serve.py ~/my-year            then open the address it prints, usually http://localhost:2027
  python3 serve.py ~/my-year --open     opens it in your browser too

The folder needs plan.json and index.html (built with --storage server).
Check-ins go in <folder>/check-ins and reviews in <folder>/reviews, one small file each.
Only this computer can open the page. Stop it with Ctrl+C. Uses only Python's standard library.
"""
import argparse, hashlib, json, os, re, sys, tempfile, threading, urllib.request, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

KEY = re.compile(r"plan|(day|review)-\d{4}-\d{2}-\d{2}")
LIMIT = 256 * 1024
DAYS = {"mon", "tue", "wed", "thu", "fri", "sat", "sun"}


def whole(n):
    return type(n) is int and 1 <= n < 2**53


def is_plan(p):
    """The least the page needs to show a plan. build_site.py --check is the full check."""
    goals, actions = p.get("goals"), p.get("actions")
    if not whole(p.get("revision")) or not isinstance(goals, list) or not goals or not isinstance(actions, list) or not actions:
        return False
    if not all(isinstance(x, dict) for x in goals + actions):
        return False
    ids = [g.get("id") for g in goals]
    for a in actions:
        days, times = a.get("days"), a.get("times_a_week")
        if not a.get("id") or not a.get("title") or a.get("goal") not in ids:
            return False
        if not (isinstance(days, list) and days and all(isinstance(d, str) and d in DAYS for d in days)) and not (whole(times) and times <= 7):
            return False
    return True


def no_constants(name):
    raise ValueError(name + " isn't valid JSON")


def path_for(folder, key):
    if key == "plan":
        return folder / "plan.json"
    kind, date = key.split("-", 1)
    return folder / ("check-ins" if kind == "day" else "reviews") / f"{date}.json"


def read_all(folder):
    docs = {}
    for key, files in (("day", (folder / "check-ins").glob("*.json")), ("review", (folder / "reviews").glob("*.json"))):
        for f in files:
            if KEY.fullmatch(f"{key}-{f.stem}"):
                docs[f"{key}-{f.stem}"] = json.loads(f.read_text(encoding="utf-8"))
    if (folder / "plan.json").exists():
        docs["plan"] = json.loads((folder / "plan.json").read_text(encoding="utf-8"))
    return docs


def write(folder, key, value):
    """Write the whole new file beside the old one, then swap them, so a save that stops halfway leaves the old file as it was."""
    data = json.dumps(value, ensure_ascii=False, indent=1).encode("utf-8")
    target = path_for(folder, key)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=target.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, target)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def save(folder, lock, key, value, was):
    """Save one item, unless it changed after the page read it. Returns a status code and a reply."""
    with lock:
        target = path_for(folder, key)
        try:
            now = json.loads(target.read_text(encoding="utf-8")) if target.exists() else None
        except ValueError:
            return 500, {"error": f"{target.name} can't be read, so it was left as it is"}
        if now is not None and value == now:
            return 200, {"ok": True}
        if was != now:
            return 409, {"error": "this changed since you read it"}
        if key == "plan" and now is not None and value["revision"] <= (now.get("revision") or 0):
            return 409, {"error": "there's a newer plan"}
        write(folder, key, value)
        return 200, {"ok": True}


def mark_of(folder):
    return hashlib.sha256(str(folder).encode()).hexdigest()[:16]


def already_open(folder, port):
    """True when this same folder is already being served on this port."""
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/state", timeout=2) as r:
            return r.headers.get("x-year-coach") == mark_of(folder)
    except OSError:
        return False


def make_server(folder, port):
    folder = Path(folder).expanduser().resolve()
    lock = threading.Lock()

    class Page(BaseHTTPRequestHandler):
        timeout = 20

        def reply(self, code, body, kind="application/json"):
            body = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
            self.send_response(code)
            self.send_header("content-type", kind + "; charset=utf-8")
            self.send_header("content-length", str(len(body)))
            self.send_header("cache-control", "no-store")
            self.send_header("x-year-coach", mark_of(folder))
            self.end_headers()
            self.wfile.write(body)

        def ours(self):
            """Refuse other websites that try to reach this page through the browser."""
            port = self.server.server_address[1]
            hosts = {f"localhost:{port}", f"127.0.0.1:{port}"}
            origin = self.headers.get("origin")
            return self.headers.get("host") in hosts and (origin is None or origin.split("://")[-1] in hosts)

        def do_GET(self):
            where = self.path.split("?")[0]
            if not self.ours():
                return self.reply(403, {"error": "not allowed"})
            if where in ("/", "/index.html") and (folder / "index.html").exists():
                return self.reply(200, (folder / "index.html").read_bytes(), "text/html")
            if where == "/api/state":
                try:
                    return self.reply(200, read_all(folder))
                except ValueError as e:
                    return self.reply(500, {"error": f"A file can't be read: {e}"})
            self.reply(404, {"error": "not found"})

        def do_PUT(self):
            length = self.headers.get("content-length") or ""
            size = int(length) if re.fullmatch(r"[0-9]{1,12}", length) else 0
            if not self.ours() or self.path != "/api/doc":
                return self.reply(403, {"error": "not allowed"})
            if not 0 < size <= LIMIT:
                return self.reply(413, {"error": "too large or empty"})
            try:
                got = json.loads(self.rfile.read(size), parse_constant=no_constants)
                key, value, was = got["key"], got["value"], got["was"]
                json.dumps(value, ensure_ascii=False).encode("utf-8")
            except (ValueError, KeyError, TypeError, RecursionError):
                return self.reply(400, {"error": "not readable"})
            if not isinstance(key, str) or not KEY.fullmatch(key) or not isinstance(value, dict):
                return self.reply(400, {"error": "unknown key"})
            if key == "plan" and not is_plan(value):
                return self.reply(400, {"error": "that isn't a finished plan"})
            self.reply(*save(folder, lock, key, value, was))

        def log_message(self, *args):
            pass

    return ThreadingHTTPServer(("127.0.0.1", port), Page)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", nargs="?", default=".")
    ap.add_argument("--port", type=int, default=2027)
    ap.add_argument("--open", action="store_true", help="open the page in your browser")
    a = ap.parse_args()
    folder = Path(a.folder).expanduser().resolve()
    for name in ("plan.json", "index.html"):
        if not (folder / name).exists():
            sys.exit(f"There's no {name} in {folder}. Point this at your my-year folder.")
    server = None
    for port in range(a.port, a.port + 10):
        if already_open(folder, port):
            print(f"Your year is already open at http://localhost:{port}")
            if a.open:
                webbrowser.open(f"http://localhost:{port}")
            sys.exit()
        try:
            server = make_server(folder, port)
            break
        except OSError:
            continue
    if not server:
        sys.exit(f"Ports {a.port} to {a.port + 9} are all in use. Try another, like --port 3027.")
    print(f"Your year is open at http://localhost:{port}  (Ctrl+C to stop)", flush=True)
    if a.open:
        webbrowser.open(f"http://localhost:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped. Your files are still in the folder.")
