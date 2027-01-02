#!/usr/bin/env python3
"""Check this repository's native Codex ports; never execute an agent or skill.

The required fields and optional feature reductions follow Codex's agent format. Source/skill
comments are repository maintenance metadata, not Codex configuration. These
checks detect structural drift; they do not establish semantic or live parity.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import tomllib

import yaml

from validate_repository import metadata


FIELDS = {"name", "description", "developer_instructions"}
# Accept only reductions documented for custom agents. Never treat a
# sandbox override or a Claude tool list as a native permission control.
REDUCIBLE_FEATURES = {"shell_tool", "apps", "plugins", "memories", "request_permissions_tool"}
COMMENT_FIELDS = {"source", "source_sha256", "required_skills"}
OBSOLETE_LAUNCH = re.compile(r"\b(?:claude|codex)\s+--agent\b|@agent-")


def skill_names(value):
    if isinstance(value, str):
        return [name.strip() for name in value.split(",") if name.strip()]
    if isinstance(value, list) and all(isinstance(name, str) for name in value):
        return value
    raise ValueError("source skills must be a comma-separated string or string list")


def provenance(text):
    result = {}
    for line in text.splitlines():
        if line.strip() and not line.startswith("#"):
            break
        match = re.fullmatch(r"# (source|source_sha256|required_skills): (.+)", line)
        if match:
            key, value = match.groups()
            if key in result:
                raise ValueError(f"duplicate provenance comment: {key}")
            result[key] = value
    if result.keys() != COMMENT_FIELDS:
        raise ValueError("expected source, source_sha256 and required_skills comments")
    return result


def validate(root, *, allow_partial=False):
    root = Path(root)
    errors = []
    sources = {path.stem: path for path in (root / "agents").glob("*.md")}
    ports = sorted((root / ".codex" / "agents").glob("*.toml"))
    if not sources:
        errors.append("agents/: no Claude source definitions found")
    if not allow_partial:
        missing = sorted(set(sources) - {path.stem for path in ports})
        if missing:
            errors.append("missing Codex counterparts: " + ", ".join(missing))
    for path in ports:
        label = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
            data = tomllib.loads(text)
            if data.keys() - {"features"} != FIELDS:
                raise ValueError("expected name, description, developer_instructions and optional features")
            if "features" in data:
                flags = data["features"]
                if (not isinstance(flags, dict) or not flags or flags.keys() - REDUCIBLE_FEATURES
                        or any(value is not False for value in flags.values())):
                    raise ValueError("features may only disable supported custom-agent capabilities")
            if any(not isinstance(data[key], str) or not data[key].strip() for key in FIELDS):
                raise ValueError("all runtime fields must be nonempty strings")
            if data["name"] != path.stem or path.stem not in sources:
                raise ValueError("name/filename must match an existing Claude agent")
            comments = provenance(text)
            source = sources[path.stem]
            if comments["source"] != source.relative_to(root).as_posix():
                raise ValueError("source comment must identify the corresponding Claude agent")
            digest = hashlib.sha256(source.read_bytes()).hexdigest()
            if comments["source_sha256"] != digest:
                raise ValueError("Claude source changed: review the native port before updating its source hash")
            required = json.loads(comments["required_skills"])
            expected = skill_names(metadata(source.read_text(encoding="utf-8")).get("skills", []))
            if not isinstance(required, list) or required != expected:
                raise ValueError("required_skills must preserve the source's declared skill list and order")
            instructions = data["developer_instructions"]
            for name in required:
                if not (root / "skills" / name / "SKILL.md").is_file():
                    raise ValueError(f"required skill does not exist: {name}")
                if not re.search(r"(?<![a-z0-9-])" + re.escape(name) + r"(?![a-z0-9-])", instructions):
                    raise ValueError(f"required skill is absent from runtime instructions: {name}")
            if OBSOLETE_LAUNCH.search(instructions):
                raise ValueError("Claude invocation or unsupported Codex --agent syntax remains")
        except (OSError, UnicodeError, ValueError, yaml.YAMLError) as exc:
            errors.append(f"{label}: {exc}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--allow-partial", action="store_true",
                        help="Check existing ports while a focused migration branch is incomplete")
    args = parser.parse_args()
    errors = validate(args.repo.resolve(), allow_partial=args.allow_partial)
    if errors:
        for error in errors:
            print(error)
        return 1
    qualifier = " (partial inventory allowed)" if args.allow_partial else ""
    print("Codex agent structure and declared skill parity checks passed" + qualifier + ".")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
