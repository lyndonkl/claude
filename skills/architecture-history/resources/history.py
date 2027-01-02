"""Local architecture memory. Only record and note open the database for writing."""

import argparse
import json
import os
from pathlib import Path, PurePosixPath
import sqlite3
import subprocess
import sys

from jsonschema import Draft202012Validator, ValidationError

import views


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate field {key}")
        result[key] = value
    return result


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


SCHEMA = load(Path(__file__).with_name("snapshot.schema.json"))
VALIDATOR = Draft202012Validator(SCHEMA)


def git(repo, *args):
    command = ["git", "--no-replace-objects", "--literal-pathspecs", "-C", str(repo), *args]
    proc = subprocess.run(command, capture_output=True, env=dict(os.environ, GIT_NO_LAZY_FETCH="1"))
    require(proc.returncode == 0, proc.stderr.decode(errors="replace").strip() or "Git failed")
    return proc.stdout


def lineage(repo, tip):
    commit = git(repo, "rev-parse", "--verify", "--end-of-options", tip + "^{commit}").decode().strip()
    return git(repo, "rev-list", "--reverse", "--first-parent", commit).decode().splitlines()


def read_blob(repo, commit, path):
    name = PurePosixPath(path)
    require(not name.is_absolute() and ".." not in name.parts and str(name) == path,
            f"expected a relative Git path: {path}")
    entry = git(repo, "ls-tree", "-z", commit, "--", path).partition(b"\t")
    parts = entry[0].split()
    require(parts and parts[0] in (b"100644", b"100755") and
            entry[2] == path.encode() + b"\0", f"missing or non-file evidence: {path}")
    blob = git(repo, "cat-file", "blob", parts[2].decode())
    require(b"\0" not in blob, f"binary evidence: {path}")
    return blob.decode("utf-8").splitlines()


def excerpts(repo, snapshot):
    cache = {}
    result = {}
    for key, item in snapshot["evidence"].items():
        path = item["path"]
        if path not in cache:
            cache[path] = read_blob(repo, snapshot["commit"], path)
        start, end = int(item["start"]), int(item["end"])
        require(start <= end <= len(cache[path]), f"invalid line range: {key}")
        text = "\n".join(cache[path][start-1:end])
        require(text.strip(), f"empty evidence: {key}")
        result[key] = text
    return result


def validate_graph(snapshot):
    VALIDATOR.validate(snapshot)
    elements, links = snapshot["elements"], snapshot["links"]
    evidence = snapshot["evidence"]

    def check_refs(row, kind=None):
        for key in row["refs"]:
            require(key in evidence, f"unknown evidence {key}")
        if kind:
            require(any(evidence[k]["kind"] == kind for k in row["refs"]),
                    f"expected {kind} evidence for {row['refs']}")

    parents = {"component": "container", "container": "system"}
    for key, element in elements.items():
        check_refs(element)
        expected = parents.get(element["kind"])
        parent = element.get("parent")
        if expected:
            require(parent in elements and elements[parent]["kind"] == expected,
                    f"wrong parent for {key}")
        else:
            require(parent is None, f"unexpected parent for {key}")
    for key, edge in links.items():
        check_refs(edge)
        require(edge["source"] in elements and edge["target"] in elements, f"broken link {key}")
    for key, rule in snapshot["rules"].items():
        check_refs(rule, "test" if rule["status"] == "supported" else None)
        if "rationale" in rule:
            reason = rule["rationale"]
            check_refs(reason)
            require(all(evidence[x]["kind"] == "document" for x in reason["refs"]),
                    f"rationale needs documentary evidence for {key}")
        seen = set()
        for role in rule["roles"]:
            element = role["element"]
            require(element in elements and element not in seen, f"invalid role for {element}")
            seen.add(element)
            check_refs(role, "source" if role["role"] != "unknown" else None)
    for key, route in snapshot["scenarios"].items():
        check_refs(route)
        require(route["rule"] in snapshot["rules"], f"missing rule for {key}")
        require(all(k in links for k in route["steps"]), f"missing step in {key}")
        steps = [links[k] for k in route["steps"]]
        require(all(a["target"] == b["source"] for a, b in zip(steps, steps[1:])),
                f"disconnected route {key}")


def memory(db, repo, create=False, write=False):
    path = db.resolve()
    require(not path.is_relative_to(repo), "keep the database outside the analyzed repository")
    if create:
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    else:
        require(path.is_file(), "no memory here, record the first milestone or locate the database")
    mode = "rwc" if create else ("rw" if write else "ro")
    con = sqlite3.connect(path.as_uri() + "?mode=" + mode, uri=True, isolation_level=None)
    con.execute("PRAGMA foreign_keys=ON")
    con.execute("BEGIN IMMEDIATE" if write else "BEGIN")
    if create and not con.execute("SELECT 1 FROM sqlite_master LIMIT 1").fetchone():
        con.execute("CREATE TABLE project(root TEXT PRIMARY KEY, version INTEGER)")
        con.execute("INSERT INTO project VALUES (?,1)", (str(repo),))
        con.execute("CREATE TABLE milestones(id TEXT PRIMARY KEY, snapshot TEXT NOT NULL)")
        con.execute("""CREATE TABLE notes(id TEXT PRIMARY KEY, about TEXT REFERENCES milestones,
                     known_at TEXT REFERENCES milestones, kind TEXT, body TEXT)""")
    require(con.execute("SELECT root,version FROM project").fetchall() == [(str(repo), 1)],
            "database belongs to another checkout or schema version")
    return con


def fetch(con, key=None):
    if key is None:
        row = con.execute("SELECT snapshot FROM milestones ORDER BY rowid DESC LIMIT 1").fetchone()
    else:
        row = con.execute("SELECT snapshot FROM milestones WHERE id=?", (key,)).fetchone()
    require(row, f"unknown milestone: {key}")
    return json.loads(row[0])


def save(db, repo, snapshot, tip, check_only):
    validate_graph(snapshot)
    key = snapshot["id"]
    commit = snapshot["commit"]
    history = lineage(repo, tip)
    require(commit in history, "commit outside first-parent history of tip")
    excerpts(repo, snapshot)
    if not db.exists():
        require(snapshot["previous"] is None, "first milestone needs null previous")
    con = None if check_only and not db.exists() else memory(
        db, repo, create=not check_only, write=not check_only)
    prior = list(con.execute("SELECT id, snapshot FROM milestones ORDER BY rowid")) if con else []
    if any(k == key for k, _ in prior):
        require(fetch(con, key) == snapshot, "milestone ID already used with different content")
        return {"id": key, "commit": commit, "status": "already recorded"}
    require(snapshot["previous"] == (prior[-1][0] if prior else None),
            "stale previous milestone, resume from status")
    if prior:
        old = json.loads(prior[-1][1])["commit"]
        require(old in history and history.index(old) <= history.index(commit),
                "history diverged or moved backwards, use another database")
    for _, body in prior:
        previous = json.loads(body)
        for name, rule in snapshot["rules"].items():
            old = previous["rules"].get(name)
            if old:
                changed = any(rule[f] != old[f] for f in ("contract", "obligation"))
                require(rule["version"] >= old["version"] + int(changed),
                        f"advance rule version for {name}")
    if check_only:
        return {"status": "checked", "id": key, "commit": commit}
    con.execute("INSERT INTO milestones VALUES (?,?)", (key, json.dumps(snapshot)))
    con.commit()
    require(fetch(con, key) == snapshot, "milestone readback failed")
    return {"status": "recorded", "id": key, "commit": commit, "next": snapshot["next"]}


def remember(con, args):
    head = fetch(con)["id"]
    fetch(con, args.about)
    record = (args.id, args.about, args.at, args.kind, args.body)
    require(args.body.strip() and args.id.strip(), "empty note or ID")
    existing = con.execute("SELECT * FROM notes WHERE id=?", (args.id,)).fetchone()
    if existing:
        require(existing == record, "note ID already used")
    else:
        require(head == args.at, "notes must be recorded at the current milestone")
        con.execute("INSERT INTO notes VALUES (?,?,?,?,?)", record)
        con.commit()
    require(con.execute("SELECT * FROM notes WHERE id=?", (args.id,)).fetchone() == record,
            "note readback failed")
    return {"id": args.id, "about": args.about, "known_at": args.at,
            "status": "already recorded" if existing else "recorded"}


def run(args):
    root = git(args.repo, "rev-parse", "--show-toplevel").decode().rstrip("\n")
    repo = Path(root).resolve()
    command = args.command
    if command == "timeline":
        require(args.limit > 0, "limit must be positive")
        sequence = lineage(repo, args.tip)
        if args.after:
            require(args.after in sequence, "cursor outside first-parent history")
            sequence = sequence[sequence.index(args.after)+1:]
        return {"commits": sequence[:args.limit], "more": len(sequence) > args.limit,
                "shallow": git(repo, "rev-parse", "--is-shallow-repository").strip() == b"true"}
    require(args.db, "--db is required for memory operations")
    if command in ("record", "check"):
        snapshot = load(args.file)
        if args.expect:
            require(isinstance(snapshot, dict) and
                    [snapshot.get("id"), snapshot.get("commit")] == args.expect,
                    "draft does not match the assigned milestone and commit")
        check_only = command == "check"
        return save(args.db, repo, snapshot, args.tip, check_only)
    con = memory(args.db, repo, write=command == "note")
    if command == "note":
        return remember(con, args)
    if command == "notes":
        fetch(con, args.at)
        con.row_factory = sqlite3.Row
        return [dict(row) for row in con.execute("""
            SELECT n.* FROM notes n JOIN milestones m ON n.known_at=m.id
            WHERE m.rowid <= (SELECT rowid FROM milestones WHERE id=?) ORDER BY n.rowid
            """, (args.at,))]
    if command == "status":
        last = fetch(con)
        return {"head": last["id"], "commit": last["commit"], "next": last["next"],
                "milestones": [row[0] for row in con.execute("SELECT id FROM milestones ORDER BY rowid")]}
    snapshot = fetch(con, args.id)
    validate_graph(snapshot)
    if command == "view":
        if args.kind == "changes":
            require(snapshot["previous"], "first milestone has no predecessor")
            before = fetch(con, snapshot["previous"])
            validate_graph(before)
            return views.changes(before, snapshot)
        if args.kind == "matrix":
            return views.matrix(snapshot)
        require(args.scope, "supply a scope ID")
        return views.diagram(snapshot, args.kind, args.scope)
    if command == "packet":
        selected = (views.review_packet(snapshot, args.rule) if args.review
                    else views.packet(snapshot, args.rule))
        selected["excerpts"] = excerpts(repo, selected)
        return selected
    if args.excerpts:
        return {"snapshot": snapshot, "excerpts": excerpts(repo, snapshot)}
    return snapshot


def parser():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--repo", required=True, type=Path)
    cli.add_argument("--db", type=Path)
    commands = cli.add_subparsers(dest="command", required=True)
    timeline = commands.add_parser("timeline")
    timeline.add_argument("--tip", default="HEAD")
    timeline.add_argument("--after")
    timeline.add_argument("--limit", type=int, default=25)
    for key in ("record", "check"):
        cmd = commands.add_parser(key)
        cmd.add_argument("file", type=Path)
        cmd.add_argument("--tip", default="HEAD")
        cmd.add_argument("--expect", nargs=2, metavar=("ID", "FULL_COMMIT"),
                         help="match a draft against a separately chosen milestone and commit")
    commands.add_parser("status")
    recall = commands.add_parser("recall")
    recall.add_argument("id")
    recall.add_argument("--excerpts", action="store_true")
    packet = commands.add_parser("packet")
    packet.add_argument("id")
    packet.add_argument("rule")
    packet.add_argument("--review", action="store_true",
                        help="return only the claim, caller obligation and direct evidence for independent review")
    view = commands.add_parser("view")
    view.add_argument("id")
    view.add_argument("kind", choices=["context", "containers", "components", "scenario", "matrix", "changes"])
    view.add_argument("scope", nargs="?")
    note = commands.add_parser("note")
    note.add_argument("id")
    note.add_argument("--about", required=True)
    note.add_argument("--at", required=True)
    note.add_argument("--kind", required=True, choices=["prediction", "proposal", "interpretation", "review"])
    note.add_argument("--body", required=True)
    commands.add_parser("notes").add_argument("--at", required=True)
    return cli


if __name__ == "__main__":
    try:
        result = run(parser().parse_args())
        print(result if isinstance(result, str) else json.dumps(result, ensure_ascii=False, indent=2))
    except KeyError as error:
        sys.exit(f"history: unknown scope or rule {error}")
    except (OSError, ValueError, sqlite3.Error, ValidationError) as error:
        sys.exit(f"history: {error}")
