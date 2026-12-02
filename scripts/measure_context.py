#!/usr/bin/env python3
"""Measure static instruction sizes, without pretending characters are tokens."""
import argparse
import json
from pathlib import Path
import re
import sys

import yaml


def read_component(path):
    with path.open(encoding="utf-8", newline="") as source:
        text = source.read()
    match = re.fullmatch(r"---\r?\n(.*?)\r?\n---(?:\r?\n|$)(.*)", text, re.S)
    if not match:
        raise ValueError(f"{path}: missing frontmatter")
    data = yaml.safe_load(match[1])
    if not isinstance(data, dict) or not isinstance(data.get("description"), str):
        raise ValueError(f"{path}: description must be a string")
    return data, match[2]


def measure(root):
    root = Path(root).resolve()
    if not (root / "agents").is_dir() or not (root / "skills").is_dir():
        raise ValueError(f"{root}: expected agents/ and skills/")
    skills = {}
    for path in sorted((root / "skills").glob("*/SKILL.md")):
        data, body = read_component(path)
        skills[path.parent.name] = {"description_chars": len(data["description"]),
                                    "body_chars": len(body), "body_utf8_bytes": len(body.encode("utf-8"))}
    agents = {}
    for path in sorted((root / "agents").glob("*.md")):
        data, body = read_component(path)
        refs = data.get("skills", [])
        if isinstance(refs, str):
            refs = [item.strip() for item in refs.split(",") if item.strip()]
        if not isinstance(refs, list) or not all(isinstance(item, str) for item in refs):
            raise ValueError(f"{path}: skills must be names")
        refs = list(dict.fromkeys(refs))
        missing = sorted(set(refs) - skills.keys())
        if missing:
            raise ValueError(f"{path}: missing preload(s): {', '.join(missing)}")
        preload_chars = sum(skills[name]["body_chars"] for name in refs)
        agents[path.stem] = {"description_chars": len(data["description"]),
                            "body_chars": len(body), "body_utf8_bytes": len(body.encode("utf-8")),
                            "preloads": refs, "preload_body_chars": preload_chars,
                            "agent_plus_declared_preloads_chars": len(body) + preload_chars}
    return {"schema_version": 1, "units": "Unicode characters and UTF-8 bytes; not tokens",
            "limits": "Static source sizes only. Excludes system/tool prompts, skill-list formatting, runtime caps, supporting files, history, and task data. No runtime visibility or behavior claim.",
            "totals": {"agents": len(agents), "skills": len(skills),
                       "agent_description_chars": sum(x["description_chars"] for x in agents.values()),
                       "skill_description_chars": sum(x["description_chars"] for x in skills.values()),
                       "agent_body_chars": sum(x["body_chars"] for x in agents.values()),
                       "distinct_skill_body_chars": sum(x["body_chars"] for x in skills.values()),
                       "declared_preload_edges": sum(len(x["preloads"]) for x in agents.values())},
            "agents": agents, "skills": skills}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path, help="Write JSON here instead of stdout")
    args = parser.parse_args()
    try:
        text = json.dumps(measure(args.repo), indent=2, ensure_ascii=False) + "\n"
        if args.output:
            args.output.write_text(text, encoding="utf-8")
        else:
            print(text, end="")
    except (ValueError, OSError, yaml.YAMLError) as error:
        print(f"Context measurement failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
