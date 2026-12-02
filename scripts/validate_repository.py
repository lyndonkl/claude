#!/usr/bin/env python3
"""Offline checks for tracked repository content; does not execute skills or agents."""

import argparse
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit
from xml.parsers import expat

from markdown_it import MarkdownIt
import yaml


FRONTMATTER = re.compile(r"\A---\n(.*?)\n---[ \t]*(?:\n|$)", re.S)
RETIRED = re.compile(r"readability-check|readability_hook|READABILITY_HOOK_", re.I)
XML_MARKUP = re.compile(r'''<(?:[^<>"']|"[^"]*"|'[^']*')*>''')
MARKDOWN = MarkdownIt("commonmark").enable("table")
EXCEPTIONS = "scripts/validation-link-exceptions.json"


class UniqueKeyLoader(yaml.SafeLoader):
    """Safe YAML loading that also rejects duplicate explicit mapping keys."""

    def construct_mapping(self, node, deep=False):
        seen = set()
        for key_node, _ in node.value:
            if key_node.tag == "tag:yaml.org,2002:merge":
                continue
            key = self.construct_object(key_node, deep=deep)
            if key in seen:
                raise ValueError(f"duplicate YAML key: {key}")
            seen.add(key)
        return super().construct_mapping(node, deep=deep)


def metadata(text):
    match = FRONTMATTER.match(text)
    if not match:
        raise ValueError("missing or unclosed YAML frontmatter")
    value = yaml.load(match[1], Loader=UniqueKeyLoader)
    if not isinstance(value, dict) or not all(isinstance(k, str) for k in value):
        raise ValueError("frontmatter must be a mapping with string keys")
    return value


def contains_xml_tag(text):
    """Recognize tag syntax without treating comparisons as XML."""
    for match in XML_MARKUP.finditer(text):
        token = match[0]
        if token.startswith(("<!", "<?")):
            continue
        if token.startswith("</"):
            token = "<" + token[2:]
        parser = expat.ParserCreate()
        names = []
        parser.StartElementHandler = lambda name, attrs: names.append(name)
        try:
            # A complete opening tag fires the handler without a closing tag.
            # Expat checks Unicode names and attributes; no DTD or file is read.
            parser.Parse(token, False)
        except expat.ExpatError:
            continue
        if names:
            return True
    return False


def markdown_links(text):
    # Preserve source line offsets while keeping metadata out of the Markdown parser.
    text = FRONTMATTER.sub(lambda m: "\n" * m[0].count("\n"), text, count=1)

    def walk(tokens, line=1):
        for token in tokens:
            start = token.map[0] + 1 if token.map else line
            if token.type in ("link_open", "image"):
                yield start, token.attrGet("href" if token.type == "link_open" else "src")
            if token.children:
                yield from walk(token.children, start)

    yield from walk(MARKDOWN.parse(text))


def validate(root, tracked):
    errors = []
    skills = {p.split("/")[1] for p in tracked
              if re.fullmatch(r"skills/[^/]+/SKILL\.md", p)}
    agents = sorted(p for p in tracked if re.fullmatch(r"agents/[^/]+\.md", p))
    entries = set(agents) | {f"skills/{name}/SKILL.md" for name in skills}
    if not agents or not skills:
        errors.append("repository: expected agents/*.md and skills/*/SKILL.md")
    for folder in sorted({p.split("/")[1] for p in tracked
                          if p.startswith("skills/") and len(p.split("/")) > 2}):
        if folder not in skills:
            errors.append(f"skills/{folder}/SKILL.md: missing tracked skill entry point")

    exceptions = {}
    try:
        config = root / EXCEPTIONS
        for item in json.loads(config.read_text()) if config.exists() else []:
            key = (item["path"], item["target"])
            if key in exceptions or not item["reason"].strip():
                raise ValueError("exceptions must be unique and have a reason")
            exceptions[key] = item["reason"]
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        errors.append(f"{EXCEPTIONS}: invalid exception configuration: {exc}")
    used_exceptions = set()
    destinations = set(tracked)
    for path in tracked:
        destinations.update(str(p) for p in PurePosixPath(path).parents)

    for path in sorted(tracked):
        file = root / path
        runtime = path.split("/")[0] in {"agents", "skills", "hooks", ".claude-plugin"}
        if runtime and RETIRED.search(path):
            errors.append(f"{path}: retired readability asset")
        if file.suffix not in {".md", ".json", ".yaml", ".yml", ".py", ".sh"}:
            continue
        try:
            text = file.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{path}: cannot read tracked file: {exc}")
            continue
        if runtime and RETIRED.search(text):
            errors.append(f"{path}: reference to retired readability feature")
        if path in entries:
            try:
                meta = metadata(text)
                expected = file.stem if path in agents else file.parent.name
                for key in ("name", "description"):
                    if not isinstance(meta.get(key), str) or not meta[key].strip():
                        errors.append(f"{path}: {key} must be a non-empty string")
                if meta.get("name") != expected:
                    errors.append(f"{path}: name must match {expected!r} (repository convention)")
                if path not in agents and not re.fullmatch(r"[a-z0-9-]{1,64}", expected):
                    errors.append(f"{path}: skill name must use 1–64 lowercase letters, digits, or hyphens")
                # Anthropic's portable skill-authoring contract is stricter than
                # Claude Code's tolerant loader. Apply these limits to skills,
                # not agent descriptions or Markdown bodies.
                # https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices#skill-structure
                if path not in agents:
                    if any(word in expected for word in ("anthropic", "claude")):
                        errors.append(f"{path}: skill name contains a reserved word (anthropic or claude)")
                    description = meta.get("description")
                    if isinstance(description, str):
                        if len(description) > 1024:
                            errors.append(f"{path}: skill description exceeds 1024 characters")
                        if contains_xml_tag(description):
                            errors.append(f"{path}: skill description must not contain XML-style tags; use brace placeholders")
                else:
                    # https://code.claude.com/docs/en/sub-agents#frontmatter-reference
                    name = meta.get("name")
                    if isinstance(name, str) and (len(name) > 256 or name.startswith("-") or ":" in name):
                        errors.append(f"{path}: agent name must be at most 256 characters, not start with '-', and not contain ':'")
                    if "model" in meta and (not isinstance(meta["model"], str) or not meta["model"].strip()):
                        errors.append(f"{path}: model must be a non-empty string")
                    # Both scalar and YAML-list forms are supported. Do not split
                    # tool rules on every comma: Agent(a, b) is one entry.
                    for key in ("tools", "disallowedTools"):
                        if key not in meta:
                            continue
                        value = meta[key]
                        if not (isinstance(value, str) or
                                isinstance(value, list) and all(isinstance(item, str) and item.strip() for item in value)):
                            errors.append(f"{path}: {key} must be a string or a list of non-empty strings")
                if path in agents and "skills" in meta:
                    refs = meta["skills"]
                    if isinstance(refs, str):
                        refs = [ref.strip() for ref in refs.split(",")]
                    if not isinstance(refs, list) or any(not isinstance(ref, str) or not ref for ref in refs):
                        errors.append(f"{path}: skills must be a list of names or a comma-separated string")
                    else:
                        for ref in refs:
                            if ref not in skills:
                                errors.append(f"{path}: unknown preloaded skill {ref!r}")
            except (yaml.YAMLError, ValueError, TypeError) as exc:
                errors.append(f"{path}: invalid frontmatter: {exc}")
        if file.suffix == ".json" and path.startswith(".claude-plugin/"):
            try:
                if not isinstance(json.loads(text), dict):
                    raise ValueError("manifest must be a JSON object")
            except ValueError as exc:
                errors.append(f"{path}: invalid JSON manifest: {exc}")
        if file.suffix != ".md":
            continue
        for line, target in markdown_links(text):
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path or url.path.startswith(("/", "~")):
                continue
            destination = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(url.path)))
            if destination in destinations and (root / destination).exists():
                continue
            key = (path, target)
            if key in exceptions:
                used_exceptions.add(key)
            else:
                errors.append(f"{path}:{line}: missing tracked link target {target!r}")
    for path, target in sorted(exceptions.keys() - used_exceptions):
        errors.append(f"{EXCEPTIONS}: unused exception for {path}: {target!r}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    root = parser.parse_args().root.resolve()
    try:
        paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")
        errors = validate(root, set(paths) - {""})
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"Cannot validate repository: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        print(f"Validation failed: {len(errors)} issue(s).", file=sys.stderr)
        return 1
    print("Repository structure checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
