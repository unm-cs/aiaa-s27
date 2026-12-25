#!/usr/bin/env python3
"""Validate the docs/ tree against Open Knowledge Format (OKF) v0.3.

Specification:
https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md

Errors (exit code 1)

  Bundle conformance, spec §11.1:
    1. A frontmatter block that does not parse as a YAML mapping, or that
       repeats a key (§4).
    2. A reserved file that does not follow its section:
       - index.md below the bundle root with frontmatter (§8);
       - log.md with frontmatter, or with a `## ` heading that is not an
         ISO 8601 `## YYYY-MM-DD` date (§9).

  Rules of this site, which are stricter than the specification:
    3. Every other .md file is a concept: it has frontmatter with a non-empty
       `type`. (Under §3.2 a consumer skips such a file; this site has none.)
    4. `status` is draft, stable or deprecated (§5.4).
    5. Every timestamp (`generated.at`, `verified[].at`, `stale_after`,
       `sources[].last_modified`, `usage_window.from` / `.to`) is an RFC 3339
       date-time with an offset, or a date (§5).

Warnings (never fail the build)

  - The bundle root index.md has no `okf_version`, or it is not the quoted
    string "0.3" (§8.1).
  - log.md does not put the newest date first (§9).
  - `generated` has no `by`, or `generated.by` / `verified[].by` is not an
    actor: `<producer>/<version>` or `<scheme>:<id>` (§5.2, §7).
  - A `verified` event without `by` and `at`; a `sources` entry without
    `resource`; a repeated `sources[].id` (§5.1, §5.2).
  - `tags` is not a list of strings (§4.1).
  - `superseded_by` on a page that is not deprecated, or a `superseded_by`
    that does not resolve to a file in the bundle (§5.4, §6.2). A value with
    a leading `/` resolves from the bundle root, and any other value resolves
    from the directory of its file.
  - A footnote whose label is not the `id` of a `sources` entry (§5.1).
  - A page that is stale: now >= `stale_after` (§5.5).

Notes (printed once for the bundle, never annotated)

  - `sources[].author` values that are not actors (§7).
  - Extension keys without the `x-` prefix (§4.1).

Files and directories whose names start with `.` are not part of the bundle
(§3.2) and are not read.

Under GitHub Actions (the GITHUB_ACTIONS environment variable is set) every
error and warning is additionally printed as a workflow command annotation,
`::error file=docs/<rel>::<msg>` / `::warning file=docs/<rel>::<msg>`, so
it shows up inline on the pull request's Files tab. The plain lines are
always printed.

Adapted from UNM-CARC/docs (scripts/okf_validate.py). The v0.3 checks follow
the reference validator of the specification's repository
(skills/okf-generate/scripts/validate.py).

Usage: python scripts/okf_validate.py docs
Exit code 1 on errors; warnings and notes never fail the build.
Exit code 2 when the docs directory does not exist.
"""

from __future__ import annotations

import datetime
import os
import re
import sys
import urllib.parse
from pathlib import Path

import yaml

OKF_VERSION = "0.3"
RESERVED = {"index.md", "log.md"}
STATUSES = ("draft", "stable", "deprecated")
# Frontmatter keys that OKF v0.3 defines for a concept (§4.1, §5, §10).
DEFINED_KEYS = {
    "type", "title", "description", "resource", "tags",
    "sources", "usage_window", "generated", "verified",
    "status", "superseded_by", "stale_after",
    "runtime", "parameters", "computation", "executor", "attester",
}
# §7: <producer>/<version> for agents and tools, or <scheme>:<id>.
ACTOR_RE = re.compile(r"^([^\s/:]+/\S+|[A-Za-z][A-Za-z0-9+.-]*:\S+)$")
DATE_HEADING_RE = re.compile(r"^##\s+(\d{4}-\d{2}-\d{2})\s*$")
# §5: an RFC 3339 date-time (with an offset) or a full-date.
DATETIME_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(\.\d+)?([Zz]|[+-]\d{2}:\d{2})$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FOOTNOTE_RE = re.compile(r"\[\^([^\]\s]+)\]")
FENCE_RE = re.compile(r"^(```|~~~)")

# (relative path, message) pairs; formatted once at the end.
errors: list[tuple[str, str]] = []
warnings: list[tuple[str, str]] = []
notes: list[str] = []
# Collected across the bundle and reported once, as notes.
non_actor_authors: dict[str, int] = {}
unprefixed_keys: set[str] = set()


class _Loader(yaml.SafeLoader):
    """A safe loader that rejects duplicate keys and keeps timestamps as text.

    §4 forbids duplicate keys. A timestamp stays a string so that the check
    can see whether it carries an offset (§5).
    """

    def construct_mapping(self, node, deep=False):
        seen = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=True)
            try:
                if key in seen:
                    raise yaml.constructor.ConstructorError(
                        None, None, f"duplicate key {key!r}", key_node.start_mark)
                seen.add(key)
            except TypeError:
                pass  # an unhashable key; the base class reports it
        return super().construct_mapping(node, deep=deep)


_Loader.yaml_implicit_resolvers = {
    ch: [(tag, rx) for tag, rx in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for ch, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def split_frontmatter(text: str):
    """Return (mapping or None, body). Raises ValueError on a bad block.

    §4: the file starts with a line that is exactly `---`, and the block
    ends at the next line that is exactly `---`.
    """
    lines = text.split("\n")
    first = lines[0].rstrip("\r") if lines else ""
    if first != "---":
        if first.startswith("---"):
            raise ValueError("the first line must be exactly `---` to open a frontmatter block (§4)")
        return None, text
    end = next((i for i in range(1, len(lines)) if lines[i].rstrip("\r") == "---"), None)
    if end is None:
        raise ValueError("the frontmatter block has no closing `---` line (§4)")
    block = "\n".join(lines[1:end])
    try:
        data = yaml.load(block, Loader=_Loader)
    except yaml.YAMLError as e:
        problem = getattr(e, "problem", None) or str(e).splitlines()[0]
        mark = getattr(e, "problem_mark", None)
        where = f" at line {mark.line + 2}" if mark is not None else ""
        raise ValueError(f"unparseable YAML frontmatter: {problem}{where} (§4)")
    if data is None:
        data = {}
    if not isinstance(data, dict):
        raise ValueError("the frontmatter does not parse as a YAML mapping (§4)")
    return data, "\n".join(lines[end + 1:])


def parse_timestamp(value) -> datetime.datetime | None:
    """Return the instant of a §5 timestamp, or None when it is not valid."""
    s = str(value).strip()
    try:
        if DATETIME_RE.match(s):
            return datetime.datetime.fromisoformat(
                s.upper().replace("Z", "+00:00"))
        if DATE_RE.match(s):
            return datetime.datetime.fromisoformat(s).replace(tzinfo=datetime.timezone.utc)
    except ValueError:
        return None
    return None


def check_timestamp(rel: str, field: str, value) -> datetime.datetime | None:
    if value is None or value == "":
        return None
    when = parse_timestamp(value)
    if when is None:
        errors.append((rel, f"{field} {value!r} is not an RFC 3339 date-time with an offset "
                            f"(2026-06-30T14:00:00Z) or a date (2026-06-30) (§5)"))
    return when


def as_list(value) -> list:
    """§11.2: null and empty are absent; one item is a list with one item."""
    if value is None or value == "" or value == []:
        return []
    return value if isinstance(value, list) else [value]


def is_actor(value) -> bool:
    return isinstance(value, str) and bool(ACTOR_RE.match(value))


def resolve_in_bundle(docs: Path, path: Path, value: str) -> Path | None:
    """Resolve a path field (§6). None when it is a URL or leaves the bundle."""
    if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", value):
        return None
    clean = urllib.parse.unquote(value.split("#", 1)[0].split("?", 1)[0])
    base = docs if clean.startswith("/") else path.parent
    target = (base / clean.lstrip("/")).resolve()
    try:
        target.relative_to(docs.resolve())
    except ValueError:
        return None
    return target


def check_concept(docs: Path, path: Path, rel: str):
    try:
        fm, body = split_frontmatter(path.read_text(encoding="utf-8"))
    except ValueError as e:
        errors.append((rel, str(e)))
        return
    if fm is None:
        errors.append((rel, "missing YAML frontmatter block (every page of this site is a concept; §3.2)"))
        return
    t = fm.get("type")
    if not t or not str(t).strip():
        errors.append((rel, "frontmatter missing non-empty `type` (§4.1)"))

    unprefixed_keys.update(k for k in fm if isinstance(k, str)
                           and k not in DEFINED_KEYS and not k.startswith("x-"))

    tags = fm.get("tags")
    if tags not in (None, "", []) and not (
            isinstance(tags, list) and all(isinstance(x, str) for x in tags)):
        warnings.append((rel, "write `tags` as a YAML list of strings (§4.1)"))

    # Trust: generated and verified (§5.2).
    gen = fm.get("generated")
    if gen not in (None, "", []):
        if not isinstance(gen, dict) or not gen.get("by"):
            warnings.append((rel, "`generated` is a mapping with a `by` field (§5.2)"))
        else:
            if not is_actor(gen["by"]):
                warnings.append((rel, f"generated.by {gen['by']!r} does not follow the actor convention (§7)"))
            check_timestamp(rel, "generated.at", gen.get("at"))
    for i, event in enumerate(as_list(fm.get("verified"))):
        field = f"verified[{i}]"
        if not isinstance(event, dict) or not event.get("by") or not event.get("at"):
            warnings.append((rel, f"{field} needs `by` and `at`; consumers ignore it (§5.2)"))
            continue
        if not is_actor(event["by"]):
            warnings.append((rel, f"{field}.by {event['by']!r} does not follow the actor convention (§7)"))
        check_timestamp(rel, f"{field}.at", event["at"])

    # Provenance: sources and usage_window (§5.1).
    ids: set[str] = set()
    for i, entry in enumerate(as_list(fm.get("sources"))):
        field = f"sources[{i}]"
        if not isinstance(entry, dict) or not entry.get("resource"):
            warnings.append((rel, f"{field} needs a `resource`; consumers ignore it (§5.1)"))
            continue
        sid = entry.get("id")
        if sid is not None:
            if str(sid) in ids:
                warnings.append((rel, f"{field}.id {sid!r} is not unique on the page (§5.1)"))
            ids.add(str(sid))
        author = entry.get("author")
        if author not in (None, "") and not is_actor(author):
            non_actor_authors[rel] = non_actor_authors.get(rel, 0) + 1
        check_timestamp(rel, f"{field}.last_modified", entry.get("last_modified"))
        window = entry.get("usage_window")
        if isinstance(window, dict):
            check_timestamp(rel, f"{field}.usage_window.from", window.get("from"))
            check_timestamp(rel, f"{field}.usage_window.to", window.get("to"))
    window = fm.get("usage_window")
    if isinstance(window, dict):
        check_timestamp(rel, "usage_window.from", window.get("from"))
        check_timestamp(rel, "usage_window.to", window.get("to"))

    # Lifecycle: status, superseded_by, stale_after (§5.4, §5.5).
    status = fm.get("status")
    if status not in (None, "") and status not in STATUSES:
        errors.append((rel, f"status {status!r} not in draft|stable|deprecated (§5.4)"))
    sup = fm.get("superseded_by")
    if sup not in (None, ""):
        if status != "deprecated":
            warnings.append((rel, "`superseded_by` has a meaning only with `status: deprecated` (§5.4)"))
        target = resolve_in_bundle(docs, path, str(sup))
        if target is None or not target.is_file():
            warnings.append((rel, f"superseded_by {sup!r} does not resolve to a file in the bundle; "
                                  f"a leading `/` resolves from the bundle root, any other value "
                                  f"from the directory of this file (§6.2)"))
    stale = fm.get("stale_after")
    if stale not in (None, ""):
        when = check_timestamp(rel, "stale_after", stale)
        if when is not None and datetime.datetime.now(datetime.timezone.utc) >= when:
            warnings.append((rel, f"stale (stale_after {stale}): check the page again (§5.5)"))

    # Per-claim attribution: a footnote label is a sources[].id (§5.1).
    in_fence = False
    for line in body.splitlines():
        if FENCE_RE.match(line.lstrip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for label in FOOTNOTE_RE.findall(line):
            if label not in ids:
                warnings.append((rel, f"footnote [^{label}] has no `sources` entry with that id (§5.1)"))


def check_index(path: Path, rel: str, is_root: bool):
    try:
        fm, _ = split_frontmatter(path.read_text(encoding="utf-8"))
    except ValueError as e:
        errors.append((rel, str(e)))
        return
    if fm is None:
        if is_root:
            warnings.append((rel, f'give the bundle root index.md frontmatter with okf_version: "{OKF_VERSION}" (§8.1)'))
        return
    if not is_root:
        errors.append((rel, "an index.md below the bundle root has no frontmatter (§8)"))
        return
    version = fm.get("okf_version")
    if version in (None, ""):
        warnings.append((rel, f'add okf_version: "{OKF_VERSION}" to the bundle root index.md (§8.1)'))
    elif not isinstance(version, str):
        warnings.append((rel, f'quote okf_version as a string, "{OKF_VERSION}" (§8.1); found {version!r}'))
    elif version != OKF_VERSION:
        warnings.append((rel, f'okf_version is "{version}"; this validator checks OKF v{OKF_VERSION} (§12)'))
    for key in ("title", "description"):
        if not fm.get(key):
            warnings.append((rel, f"the bundle root index.md has no `{key}` (§8.1)"))


def check_log(path: Path, rel: str):
    text = path.read_text(encoding="utf-8")
    if text.startswith("---"):
        errors.append((rel, "log.md has no frontmatter (§9)"))
    previous = None
    for line in text.splitlines():
        if not line.startswith("## "):
            continue
        m = DATE_HEADING_RE.match(line)
        if not m:
            errors.append((rel, f"log heading {line!r} is not ISO 8601 `## YYYY-MM-DD` (§9)"))
            continue
        if previous is not None and m.group(1) > previous:
            warnings.append((rel, f"log.md puts the newest date first (§9); {m.group(1)} follows {previous}"))
        previous = m.group(1)


def annotation_escape(msg: str) -> str:
    """Escape a message for a GitHub workflow command (single line only)."""
    return msg.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def report(kind: str, rel: str, msg: str, docs: Path, annotate: bool):
    label = "ERROR" if kind == "error" else "WARN "
    print(f"{label} {rel}: {msg}")
    if annotate:
        # Path relative to the working directory, i.e. docs/<rel> when run
        # from the repository root as CI does.
        file = Path(os.path.relpath(docs / rel)).as_posix()
        print(f"::{kind} file={file}::{annotation_escape(msg)}")


def main():
    docs = Path(sys.argv[1] if len(sys.argv) > 1 else "docs")
    if not docs.is_dir():
        print(f"error: {docs} is not a directory", file=sys.stderr)
        sys.exit(2)
    annotate = bool(os.environ.get("GITHUB_ACTIONS"))
    n = 0
    for path in sorted(docs.rglob("*.md")):
        rel_path = path.relative_to(docs)
        # §3.2: dot-files and dot-directories are not part of the bundle, and
        # a consumer does not follow symbolic links out of the bundle root.
        if any(part.startswith(".") for part in rel_path.parts) or path.is_symlink():
            continue
        rel = rel_path.as_posix()
        n += 1
        if path.name == "index.md":
            check_index(path, rel, is_root=(path.parent == docs))
        elif path.name == "log.md":
            check_log(path, rel)
        else:
            check_concept(docs, path, rel)
    if non_actor_authors:
        notes.append(f"{sum(non_actor_authors.values())} `sources[].author` value(s) on "
                     f"{len(non_actor_authors)} page(s) are names, not actors "
                     f"(`<producer>/<version>` or `<scheme>:<id>`, such as human:<id> or team:<id>; §7)")
    if unprefixed_keys:
        notes.append(f"extension keys without the `x-` prefix: {', '.join(sorted(unprefixed_keys))} (§4.1)")
    for rel, msg in warnings:
        report("warning", rel, msg, docs, annotate)
    for rel, msg in errors:
        report("error", rel, msg, docs, annotate)
    for msg in notes:
        print(f"NOTE  {msg}")
    print(f"\nChecked {n} markdown files: {len(errors)} error(s), {len(warnings)} warning(s).")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
