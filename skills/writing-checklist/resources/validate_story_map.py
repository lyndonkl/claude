"""Read-only structural checks for one local story map. No draft or source reads."""

import argparse
from functools import lru_cache
from graphlib import CycleError, TopologicalSorter
import json
from pathlib import Path
import re
import sys


PHASES = ["exposition", "rising_action", "crisis", "resolution", "falling_action"]


def require(ok, problem):
    if not ok:
        raise ValueError(problem)


def valid_id(value):
    require(isinstance(value, str) and re.fullmatch("[a-z0-9][a-z0-9_-]*", value),
            f"invalid ID {value!r}")
    return value


def reject_constant(value):
    raise ValueError(f"invalid JSON constant {value}")


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate key or ID {key!r}")
        result[key] = value
    return result


def fields(doc, *names):
    require(isinstance(doc, dict), "expected an object")
    for name in names:
        require(isinstance(doc.get(name), str) and doc[name].strip(), f"missing text for {name}")


def table(doc, name):
    value = doc.get(name)
    require(isinstance(value, dict), f"expected object for {name}")
    for key in value:
        valid_id(key)
    return value


def rows(doc, name):
    value = doc.get(name)
    require(isinstance(value, list), f"expected list for {name}")
    return value


def indexed(doc, name):
    items = rows(doc, name)
    for item in items:
        fields(item, "id")
    return unique((valid_id(item["id"]), item) for item in items)


def read(path, piece):
    require(not path.is_symlink() and path.is_file(), f"expected a regular file at {path}")
    doc = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique,
                     parse_constant=reject_constant)
    fields(doc, "draft_version")
    require(type(doc.get("schema_version")) is int and doc["schema_version"] == 1,
            f"unknown schema version in {path}")
    require(doc.get("piece_id") == piece, f"piece ID mismatch in {path}")
    require(type(doc.get("revision")) is int and doc["revision"] > 0, f"bad revision in {path}")
    return doc


def source(item, sources, allow_gap=True):
    if allow_gap and "source" not in item:
        fields(item, "reporting_gap")
    else:
        fields(item, "source")
        require(item["source"].split()[0] in sources, f"unknown source {item['source']!r}")


def check_reporting(book):
    if "reporting" not in book:
        return
    for qid, question in table(book, "reporting").items():
        fields(question, "kind", "note", "question", "state")
        source(question, book["sources"], allow_gap=False)
        require(question["kind"] in ("observation", "record", "interview", "recollection",
                                      "inference", "reaction"), f"invalid note kind in {qid}")
        state = question["state"]
        require(state in ("open", "answered", "disputed", "unavailable"),
                f"invalid reporting state in {qid}")
        if state in ("open", "disputed") or "next" in question:
            fields(question, "next")
        if state != "open":
            fields(question, "finding")
        else:
            require("finding" not in question, f"open question {qid} has a finding")
        if state in ("answered", "disputed") or "evidence" in question:
            locators = set()
            for ref in rows(question, "evidence"):
                source({"source": ref}, book["sources"])
                locator = " ".join(ref.split())
                require(locator not in locators, f"duplicate evidence in {qid}")
                locators.add(locator)
            minimum = 2 if state == "disputed" else 1
            require(len(locators) >= minimum, f"missing evidence in {qid}")


def check_questions(item, book):
    if "question_ids" not in item:
        return
    seen = set()
    for ref in rows(item, "question_ids"):
        require(valid_id(ref) in book.get("reporting", {}), f"unknown reporting question {ref}")
        require(ref not in seen, f"repeated reporting question {ref}")
        seen.add(ref)

def check_theme(theme, points):
    fields(theme, "statement", "basis")
    for key in ("limit", "form"):
        if key in theme:
            fields(theme, key)
    if "point_ids" in theme:
        seen = set()
        for ref in rows(theme, "point_ids"):
            require(valid_id(ref) in points, f"unknown theme point {ref}")
            require(ref not in seen, f"repeated theme point {ref}")
            seen.add(ref)


def check_account(detail, characters):
    account = detail["account"]
    fields(detail, "access")
    fields(account, "person", "occasion", "kind", "basis", "treatment")
    key = detail["id"]
    require(valid_id(account["person"]) in characters, f"unknown local speaker or thinker in {key}")
    kind, basis, treatment = account["kind"], account["basis"], account["treatment"]
    require(kind in ("speech", "interview", "writing", "thought"), f"invalid account kind in {key}")
    require(basis in ("verbatim", "self_report", "recollection", "disputed"), f"invalid account basis in {key}")
    require(treatment in ("quote", "paraphrase", "hold"), f"invalid account treatment in {key}")
    if basis == "self_report":
        require(kind == "thought", f"self_report requires a thought in {key}")
    if kind == "thought":
        require(basis != "verbatim", f"identify recorded words as speech or writing in {key}")
    if treatment == "quote":
        require(basis == "verbatim", f"quotation needs a verbatim record in {key}")
    if basis == "disputed":
        require(treatment == "hold", f"hold disputed wording in {key}")


@lru_cache(maxsize=1)
def story_model():
    path = Path(__file__).with_name("story-model.json")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def check_narrative(owner, book, local=False):
    if "narrative" not in owner:
        return
    config = owner["narrative"]
    fields(config, "basis")
    check_questions(config, book)
    options = story_model()["narrative"]
    require(any(key in config for key in options), "missing narrative choice")
    for key, values in options.items():
        if key in config and not (local and config[key] is None):
            require(config[key] in values, f"invalid narrative {key}")


def check_action(action, characters, points, location):
    fields(action)
    for field, allowed in (("character_ids", characters), ("point_ids", points)):
        if field == "point_ids" and field not in action:
            continue
        refs = rows(action, field)
        if field == "character_ids":
            require(refs, f"missing actor in {location}")
        seen = set()
        for ref in refs:
            require(valid_id(ref) in allowed and ref not in seen,
                    f"unknown or repeated {field} reference {ref} in {location}")
            seen.add(ref)


def check_scene(scene, sid, book, scenes, points):
    check_narrative(scene, book, local=True)
    check_questions(scene, book)
    require(scene.get("scene_id") == sid, f"scene ID mismatch in {sid}")
    require(scene.get("status") in ("candidate", "active", "parked", "superseded"),
            f"invalid status for {sid}")
    require(isinstance(scene.get("overrides"), dict), f"invalid overrides in {sid}")
    for cid in table(scene, "characters"):
        require(cid in book["characters"], f"unknown character {cid} in {sid}")
    if scene["status"] == "superseded" or "superseded_by" in scene:
        require(scene["status"] == "superseded", f"{sid} is not superseded")
        require(rows(scene, "superseded_by"), f"missing replacement for {sid}")
        for ref in scene["superseded_by"]:
            require(valid_id(ref) in scenes and ref != sid, f"invalid replacement for {sid}")
    details = indexed(scene, "details")
    if "plot" in scene:
        plot = scene["plot"]
        fields(plot, "focus")
        check_questions(plot, book)
        if "turn_detail_id" in plot:
            require(valid_id(plot["turn_detail_id"]) in details, f"unknown local turn in {sid}")
    for detail in details.values():
        fields(detail, "observation")
        check_questions(detail, book)
        if "access" in detail:
            fields(detail, "access")
        source(detail, book["sources"], allow_gap=False)
        if "action" in detail:
            check_action(detail["action"], scene["characters"], points, f"{sid}/{detail['id']}")
        if "account" in detail:
            check_account(detail, scene["characters"])
    if "sequence" in scene:
        for ref in rows(scene, "sequence"):
            require(valid_id(ref) in details, f"unknown detail {ref} in {sid}")
    if "theme_link" in scene:
        require(book["story"].get("theme") is not None, f"theme_link without a story theme in {sid}")
    for name in ("texture", "atmosphere", "theme_link"):
        if name in scene:
            reading = scene[name]
            fields(reading, "reading")
            support = rows(reading, "support")
            require(support, f"{name} has no support in {sid}")
            for ref in support:
                require(isinstance(ref, str) and ref.strip() and
                        (ref in details or ref.split()[0] in book["sources"]),
                        f"unknown support for {name} in {sid}")
    return set(details)


def check_scope(scope, book, passages, order):
    fields(scope, "scale", "focus", "basis")
    require(scope["scale"] in ("short", "long"), "invalid narrative scale")
    check_questions(scope, book)
    if "target_words" in scope:
        target = scope["target_words"]
        require(type(target) is int and target > 0, "invalid word target")

    treatments = {bid: block["form"] for bid, block in passages.items()}
    if "choices" in scope:
        for bid, choice in table(scope, "choices").items():
            require(bid in passages, f"unknown scope passage {bid}")
            fields(choice, "treatment", "reason")
            check_questions(choice, book)
            how = choice["treatment"]
            require(how in ("scene", "summary", "explanation", "candidate", "hold"),
                    f"invalid treatment for {bid}")
            require(how != "scene" or passages[bid]["form"] == "scene",
                    f"propose an unconfirmed scene as a candidate in {bid}")
            require(passages[bid]["form"] != "candidate" or how in ("candidate", "hold"),
                    f"unconfirmed candidate in {bid}")
            if "words" in choice:
                words = choice["words"]
                require(how != "hold" and type(words) is int and words > 0,
                        f"invalid word estimate for {bid}")
            treatments[bid] = how

    if "subplots" in scope:
        positions = {bid: i for i, bid in enumerate(order)}
        for key, subplot in indexed(scope, "subplots").items():
            fields(subplot, "question", "return_at", "effect")
            check_questions(subplot, book)
            visits = rows(subplot, "passage_ids")
            require(visits, f"missing passages for subplot {key}")
            previous = -1
            for bid in [*visits, subplot["return_at"]]:
                require(valid_id(bid) in passages and treatments[bid] not in ("hold", "candidate"),
                        f"missing or unconfirmed passage {bid} in subplot {key}")
                require(previous < positions[bid], f"check order and return for subplot {key}")
                previous = positions[bid]


def check_pause(bid, block, passages, positions):
    require(block["form"] == "explanation", f"pause outside explanation in {bid}")
    pause = block["pause"]
    fields(pause, "after", "question", "resume_at")
    if "claim" in pause:
        fields(pause, "claim")
        require("source" in block, f"missing source for explanation in {bid}")
    start, end = pause["after"], pause["resume_at"]
    for ref in (start, end):
        require(ref in passages and passages[ref].get("form") in ("scene", "summary"),
                f"invalid action passage {ref} for pause in {bid}")
    require(positions[start] < positions[bid] < positions[end],
            f"pause in {bid} must fall between its actions in telling")


def check_handoff(bid, block, passages, positions, book):
    link = block["handoff"]
    fields(link, "from", "cue")
    start = link["from"]
    for ref in (start, bid):
        require(ref in passages and passages[ref]["form"] in ("scene", "summary"),
                f"invalid action passage {ref} for handoff in {bid}")
    require(positions[start] < positions[bid], f"handoff out of order in {bid}")
    require(("source" in link) != ("reporting_gap" in link),
            f"give one source or reporting gap for handoff in {bid}")
    source(link, book["sources"])
    check_questions(link, book)


def check_bookends(arc, passages, positions, book):
    pair = arc["bookends"]
    fields(pair, "opening", "return_at", "change")
    check_questions(pair, book)
    require(arc.get("narrative", {}).get("frame") == "bookend", "missing bookend frame")
    start, end = pair["opening"], pair["return_at"]
    for ref in (start, end):
        require(ref in passages and passages[ref]["form"] in ("scene", "summary"),
                f"invalid bookend passage {ref}")
    require(positions[start] + 1 < positions[end], "bookends need a middle in telling")


def outline_view(arc, points, passages, scenes):
    """Compute a read-only index. Keep notes, prose and source material out of it."""
    model = story_model()
    choices = {k: v for k, v in arc.get("narrative", {}).items() if k in model["narrative"]}
    groups = {phase: [] for phase in PHASES}
    groups["unassigned"] = []
    for bid, block in passages.items():
        phases = [points[pid]["phase"] for pid in block["point_ids"]] or [block.get("phase")]
        for phase in dict.fromkeys(phases):
            groups[phase or "unassigned"].append(bid)

    local = {}
    for sid, scene in scenes.items():
        config = {k: v for k, v in choices.items() if k in model["inherit"]}
        config.update({k: v for k, v in scene.get("narrative", {}).items() if k in model["narrative"]})
        local[sid] = {
            "status": scene["status"], "narrative": config,
            "characters": list(scene["characters"]),
            "turn_detail_id": scene.get("plot", {}).get("turn_detail_id"),
            "sequence": scene.get("sequence", []),
            "actions": {d["id"]: {"character_ids": d["action"]["character_ids"],
                                  "point_ids": d["action"].get("point_ids", [])}
                        for d in scene["details"] if "action" in d},
        }
    view = {
        "narrative": choices, "visits_by_phase": groups,
        "points": {pid: point["phase"] for pid, point in points.items()},
        "passages": {bid: {k: block[k] for k in ("form", "point_ids", "scene_id", "detail_ids")
                           if k in block} for bid, block in passages.items()},
        "scenes": local,
    }
    if "bookends" in arc:
        view["bookends"] = {k: arc["bookends"][k] for k in ("opening", "return_at")}
    return view


def validate(root, outline=None):
    require(not root.is_symlink() and not root.parent.is_symlink(), "linked map directory")
    piece = valid_id(root.name)
    book = read(root / "story.json", piece)
    fields(book, "title", "basis")
    for item in table(book, "sources").values():
        fields(item, "title", "locator")
        if "access" in item:
            fields(item, "access")
    check_reporting(book)
    for item in table(book, "characters").values():
        fields(item, "name", "role")
        check_questions(item, book)
        source(item, book["sources"])
    for key in ("story", "defaults", "structure"):
        require(isinstance(book.get(key), dict), f"expected object for {key}")
    lead = book["story"].get("protagonist")
    if lead is not None:
        require(valid_id(lead) in book["characters"], "unknown protagonist")
    for name, states in (("decisions", ("open", "settled")),
                         ("checks", ("checked", "needs_evidence", "unassessed", "outside_scope", "revisit"))):
        for item in rows(book, name):
            fields(item, "subject", "basis")
            check_questions(item, book)
            require(item.get("state") in states, f"invalid state in {name}")

    arc = book["structure"]
    check_narrative(arc, book)
    if "explanation" in arc:
        fields(arc["explanation"], "question", "thread", "basis")
        check_questions(arc["explanation"], book)
    require(arc.get("phases") == PHASES, "expected the five ordered phases")
    points = indexed(arc, "points")
    theme = book["story"].get("theme")
    if theme is not None:
        check_theme(theme, points)
    for pid, point in points.items():
        fields(point, "label", "before", "after")
        if "arc_effect" in point:
            fields(point, "arc_effect")
            require(point["before"].strip() != point["after"].strip(),
                    f"unchanged before and after in {pid}")
        check_questions(point, book)
        require("phase" in point and point["phase"] in [None, *PHASES], f"invalid phase in {pid}")
        if "order" in point:
            require(point["order"] in ("parallel", "disputed", "unknown"), f"invalid order for {pid}")
            fields(point, "order_note")
        source(point, book["sources"])
    require("climax_point" in arc, "missing climax_point")
    climax = arc["climax_point"]
    if climax is not None:
        require(points.get(valid_id(climax), {}).get("phase") == "resolution",
                "climax must identify a resolution point")

    scenes = table(arc, "scenes")
    folder = root / "scenes"
    require(not folder.is_symlink(), "linked scenes folder")
    stale = []
    statuses, linked = {}, set()
    scene_details = {}
    scene_maps = {}
    replacements = TopologicalSorter()
    for sid, title in scenes.items():
        require(isinstance(title, str) and title.strip(), f"missing scene title for {sid}")
        require(not (folder / sid).is_symlink(), f"linked scene folder {sid}")
        scene = read(folder / sid / "scene.json", piece)
        scene_details[sid] = check_scene(scene, sid, book, scenes, points)
        if outline is not None:
            scene_maps[sid] = scene
        statuses[sid] = scene["status"]
        replacements.add(sid, *scene.get("superseded_by", []))
        if scene["draft_version"] != book["draft_version"]:
            stale.append(sid)
    try:
        replacements.prepare()
    except CycleError as error:
        raise ValueError(f"circular scene replacements {error.args[1]}") from error
    if folder.exists():
        for path in folder.iterdir():
            if not path.is_symlink() and not (path / "scene.json").is_symlink() and (path / "scene.json").is_file():
                require(path.name in scenes, f"unindexed scene {path.name}")

    passages = indexed(arc, "telling")
    positions = {bid: i for i, bid in enumerate(passages)}
    if "planned_order" in arc:
        order = [valid_id(item) for item in rows(arc, "planned_order")]
        require(sorted(order) == sorted(passages), "planned_order must list each passage once")
    for bid, block in passages.items():
        fields(block, "job")
        check_questions(block, book)
        if "source" in block:
            source(block, book["sources"])
        form = block.get("form")
        require(form in ("scene", "summary", "explanation", "candidate"), f"invalid form in {bid}")
        if form == "scene" or "scene_id" in block:
            require(form in ("scene", "candidate") and valid_id(block.get("scene_id")) in scenes,
                    f"invalid scene link in {bid}")
            sid = block["scene_id"]
            expected = "active" if form == "scene" else "candidate"
            require(statuses[sid] == expected, f"{sid} must be {expected} for {bid}")
            linked.add(sid)
        if "time_cue" in block:
            fields(block, "time_cue")
        if "detail_ids" in block:
            refs = rows(block, "detail_ids")
            require("scene_id" in block and refs, f"expected a scene and detail IDs in {bid}")
            for ref in refs:
                require(valid_id(ref) in scene_details[block["scene_id"]],
                        f"unknown scene detail {ref} in {bid}")
        if "pause" in block:
            check_pause(bid, block, passages, positions)
        if "handoff" in block:
            check_handoff(bid, block, passages, positions, book)
        point_ids = rows(block, "point_ids")
        if "phase" in block:
            require(not point_ids and block["phase"] in PHASES,
                    f"use the point phase when a passage has points in {bid}")
        for ref in point_ids:
            require(valid_id(ref) in points, f"unknown point {ref} in {bid}")
    if "bookends" in arc:
        check_bookends(arc, passages, positions, book)
    if "scope" in arc:
        check_scope(arc["scope"], book, passages, arc.get("planned_order", list(passages)))
    for sid, status in statuses.items():
        require(status != "active" or sid in linked, f"active scene {sid} has no passage")
    if outline is not None:
        outline.update(outline_view(arc, points, passages, scene_maps))
        outline["revisit"] = stale
    return stale


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("piece", type=Path, help="piece folder containing story.json")
    parser.add_argument("--outline", action="store_true", help="show linked IDs and narrative choices as JSON")
    args = parser.parse_args()
    outline = {} if args.outline else None
    try:
        revisit = validate(args.piece.absolute(), outline)
    except (ValueError, OSError, RecursionError) as error:
        sys.exit(f"Story map error: {error}")
    if outline is not None:
        print(json.dumps(outline, indent=2))
        sys.exit(0)
    print("Story map structure checked. Content and sources still need review.")
    if revisit:
        print("Recheck draft versions for " + ", ".join(revisit))
