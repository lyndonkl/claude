"""Small deterministic projections from validated architecture snapshots."""


def packet(snapshot, key):
    """Select only this rule, its participants, routes, containers and references."""
    rule = snapshot["rules"][key]
    scenarios = {k: s for k, s in snapshot["scenarios"].items() if s["rule"] == key}
    links = {step: snapshot["links"][step] for s in scenarios.values() for step in s["steps"]}
    ids = {r["element"] for r in rule["roles"]}
    for link in links.values():
        ids.update([link["source"], link["target"]])
    elements = snapshot["elements"]
    for node in list(ids):
        while "parent" in elements[node]:
            node = elements[node]["parent"]
            ids.add(node)
    nodes = {k: v for k, v in elements.items() if k in ids}
    refs = set(rule["refs"]) | set(rule.get("rationale", {}).get("refs", []))
    for rows in (scenarios.values(), links.values(), nodes.values(), rule["roles"]):
        for row in rows:
            refs.update(row["refs"])
    return {"id": snapshot["id"], "commit": snapshot["commit"], "schemaVersion": 1,
            "rules": {key: rule}, "elements": nodes, "links": links, "scenarios": scenarios,
            "evidence": {k: snapshot["evidence"][k] for k in sorted(refs)}}


def review_packet(snapshot, key):
    """Keep the rule author's interpretation out of the reviewer's evidence."""
    rule = snapshot["rules"][key]
    refs = set(rule["refs"]) | set(rule.get("rationale", {}).get("refs", []))
    for role in rule["roles"]:
        refs.update(role["refs"])
    return {"id": snapshot["id"], "commit": snapshot["commit"], "rule": key,
            "claim": rule["contract"], "obligation": rule["obligation"],
            "evidence": {k: snapshot["evidence"][k] for k in sorted(refs)}}


def changes(before, after):
    def compare(a, b):
        return {key: {"before": a.get(key), "after": b.get(key)}
                for key in sorted(a.keys() | b.keys()) if a.get(key) != b.get(key)}

    def fields(rows, names):
        return {k: {f: row[f] for f in names if f in row} for k, row in rows.items()}

    def roles(rows):
        return {k: {r["element"]: r["role"] for r in v["roles"]} for k, v in rows.items()}

    result = {"before": before["id"], "after": after["id"]}
    for category, names in [
        ("elements", ("kind", "parent", "name", "technology")),
        ("links", ("source", "target", "label")),
        ("rules", ("version", "status", "contract", "obligation", "detail")),
        ("scenarios", ("steps", "rule")),
        ("evidence", ("kind", "path", "start", "end", "symbol")),
    ]:
        result[category] = compare(fields(before[category], names), fields(after[category], names))
    result["roles"] = compare(roles(before["rules"]), roles(after["rules"]))
    return result


def label(value):
    # Keep source text out of Mermaid syntax and Markdown markup.
    return " ".join("".join(c if c.isalnum() or c in " .,:/_()?-"
                            else " " for c in value).split()) or "unnamed"


def matrix(m):
    rules = sorted(m["rules"])
    if not rules:
        raise ValueError("no rules to compare")
    roles = {k: {r["element"]: r["role"] for r in m["rules"][k]["roles"]} for k in rules}
    ids = sorted(set().union(*(row.keys() for row in roles.values())))
    lines = [f"### Responsibility by rule · {m['id']}", "",
             "| Element | " + " | ".join(rules) + " |", "|" + "---|" * (len(rules)+1)]
    for key in ids:
        name = label(m["elements"][key]["name"])
        cells = [roles[r].get(key, "unknown") for r in rules]
        lines.append(f"| {name} ({key}) | " + " | ".join(cells) + " |")
    return "\n".join(lines + ["", "Unknown means the record does not establish a role."])


def diagram(m, kind, scope):
    elements = m["elements"]
    if kind == "scenario":
        scenario = m["scenarios"][scope]
        title = "Illustrated scenario · " + label(scenario["name"])
        edges = [(m["links"][step], i) for i, step in enumerate(scenario["steps"], 1)]
        nodes = {e[k] for e, _ in edges for k in ("source", "target")}
        arrows = [(e["source"], e["target"], f"{i}. {label(e['label'])}") for e, i in edges]
        inside = set()
    else:
        expected = "container" if kind == "components" else "system"
        if elements[scope]["kind"] != expected:
            raise ValueError(f"{kind} requires a {expected} ID")
        title = f"C4 {kind} · {label(elements[scope]['name'])}"
        inside = {scope} if kind == "context" else {
            k for k, v in elements.items() if v.get("parent") == scope}
        if not inside:
            raise ValueError("no modeled children in this scope")
        nodes = set(inside)
        arrows = []

        def visible(key):
            # Collapse parts of other systems to their parent system. In a
            # component view, also expose neighboring containers of this system.
            while key not in inside and "parent" in elements[key]:
                parent = elements[key]["parent"]
                if kind == "components" and parent == elements[scope]["parent"]:
                    break
                key = parent
            return key

        for e in m["links"].values():
            a, b = visible(e["source"]), visible(e["target"])
            if a != b and (a in inside or b in inside):
                nodes.update([a, b])
                arrows.append((a, b, label(e["label"])))
    # Synthetic node IDs never interpolate labels into DSL identifiers.
    names = {key: f"n{i}" for i, key in enumerate(sorted(nodes))}
    lines = [f"### {title} · {m['id']} · {m['commit'][:10]}", "", "```mermaid", "flowchart TD"]
    for key in names:
        e = elements[key]
        info = " / ".join(label(e[f]) for f in ("kind", "technology") if f in e)
        lines.append(f'  {names[key]}["{label(e["name"])} ({key})<br/>{info}<br/>{label(e["description"])}"]')
    for a, b, text in dict.fromkeys(arrows):
        lines.append(f'  {names[a]} -->|"{text}"| {names[b]}')
    return "\n".join(lines + ["```", "", "Arrows show directed interactions. Scope and revision are in the title."])
