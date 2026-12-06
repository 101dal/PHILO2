#!/usr/bin/env python3
"""Stage the public part of the vault into ``.site-src/`` for MkDocs.

The vault is written for Obsidian: ``[[wikilinks]]``, ``> [!note]`` callouts,
French filenames with accents, and a ``Œuvres/`` ligature. MkDocs understands
none of that, so this script produces a clean tree:

* only the folders listed in ``PUBLIC_DIRS`` (plus ``PUBLIC_FILES``),
* every path slugified to readable ASCII (``Notions/Écologie.md`` -> ``notions/ecologie.md``),
* wikilinks rewritten to relative ``.md`` links that MkDocs resolves,
* Obsidian callouts converted to Material admonitions,
* YAML front matter dropped (it only carries Obsidian metadata),
* links to pages that are not published turned into plain text.

Run from anywhere: ``python3 scripts/build_site.py``.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".site-src"

PUBLIC_DIRS = ["Auteurs", "Concepts", "Cours", "Exemples", "Notions", "Repères", "Œuvres"]
PUBLIC_FILES = ["Définitions.md"]

#: Public folders that may exist without any published page yet.
OPTIONAL_DIRS = {"Cours"}

#: Display title for each staged section (slug -> title).
SECTION_TITLES = {
    "auteurs": "Auteurs",
    "concepts": "Concepts",
    "cours": "Cours",
    "exemples": "Exemples",
    "notions": "Notions",
    "oeuvres": "Œuvres",
    "reperes": "Repères",
}

#: Top-level folders whose pages exist in the vault but are not published.
EXCLUDED_DIRS = {
    "Méthodologie",
    "Chapitres",
    "Archives",
    "Fiches révision",
    "Résumés de cours",
    "Travaux écrits",
    "Cours",
}
EXCLUDED_ROOT_FILES = {"Auteurs.md", "Exemples.md", "Résumé.md", "Tout.md"}

CALLOUT_TYPES = {
    "note": "note",
    "abstract": "abstract",
    "summary": "abstract",
    "tldr": "abstract",
    "info": "info",
    "todo": "info",
    "tip": "tip",
    "hint": "tip",
    "important": "tip",
    "success": "success",
    "check": "success",
    "done": "success",
    "question": "question",
    "help": "question",
    "faq": "question",
    "warning": "warning",
    "caution": "warning",
    "attention": "warning",
    "failure": "failure",
    "fail": "failure",
    "missing": "failure",
    "danger": "danger",
    "error": "danger",
    "bug": "bug",
    "example": "example",
    "quote": "quote",
    "cite": "quote",
}

CALLOUT_RE = re.compile(r"^>\s\[!(\w+)\]([+-])?\s*(.*)$")
WIKILINK_RE = re.compile(r"(!?)\[\[([^\]]+)\]\]")
FENCE_RE = re.compile(r"^(```|~~~)")


def slug(text: str) -> str:
    """Readable ASCII slug: 'Écologie' -> 'ecologie', 'Œuvres' -> 'oeuvres'."""
    text = (
        text.replace("Œ", "OE")
        .replace("œ", "oe")
        .replace("Æ", "AE")
        .replace("æ", "ae")
    )
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.lower().replace("'", "").replace("’", "")
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text or "x"


def strip_front_matter(text: str) -> str:
    if not text.startswith("---"):
        return text
    lines = text.splitlines(keepends=True)
    if not lines[0].strip() == "---":
        return text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "".join(lines[i + 1 :]).lstrip("\n")
    return text


def tracked_files() -> set[str] | None:
    """Paths Git knows about, so local previews match the CI build."""
    try:
        result = subprocess.run(
            ["git", "-c", "core.quotepath=false", "ls-files", "-z"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return {path for path in result.stdout.split("\0") if path}


def collect_sources() -> tuple[list[Path], list[Path]]:
    tracked = tracked_files()
    sources: list[Path] = []
    untracked: list[Path] = []
    for name in PUBLIC_DIRS:
        directory = ROOT / name
        if not directory.is_dir():
            if name in OPTIONAL_DIRS:
                continue
            raise SystemExit(f"missing public folder: {name}")
        for path in sorted(directory.rglob("*.md")):
            if tracked is not None and path.relative_to(ROOT).as_posix() not in tracked:
                untracked.append(path)
                continue
            sources.append(path)
    for name in PUBLIC_FILES:
        path = ROOT / name
        if not path.is_file():
            raise SystemExit(f"missing public file: {name}")
        if tracked is not None and path.relative_to(ROOT).as_posix() not in tracked:
            untracked.append(path)
            continue
        sources.append(path)
    return sources, untracked


def build_map(sources: list[Path]) -> dict[str, str]:
    """Map vault-relative path without .md -> staged path without .md."""
    mapping: dict[str, str] = {}
    taken: set[str] = set()
    for path in sources:
        src_rel = path.relative_to(ROOT).as_posix()[:-3]
        staged = "/".join(slug(part) for part in src_rel.split("/"))
        candidate, n = staged, 1
        while candidate in taken:
            n += 1
            candidate = f"{staged}-{n}"
        taken.add(candidate)
        mapping[src_rel] = candidate
    return mapping


def build_indexes(mapping: dict[str, str]) -> tuple[dict[str, str], dict[str, list[str]]]:
    lowered = {key.lower(): key for key in mapping}
    by_base: dict[str, list[str]] = {}
    for key in mapping:
        by_base.setdefault(key.rsplit("/", 1)[-1].lower(), []).append(key)
    return lowered, by_base


def resolve(
    target: str,
    current: str,
    mapping: dict[str, str],
    lowered: dict[str, str],
    by_base: dict[str, list[str]],
) -> tuple[str | None, bool]:
    """Return (staged target without .md, is_excluded)."""
    target = target.strip().strip("/")
    if target in mapping:
        return mapping[target], False
    if target.lower() in mapping:
        return mapping[target.lower()], False
    if target.lower() in lowered:
        return mapping[lowered[target.lower()]], False

    first = target.split("/")[0]
    if first in EXCLUDED_DIRS or target in EXCLUDED_ROOT_FILES:
        return None, True

    if "/" not in target:
        candidates = by_base.get(target.lower(), [])
        if candidates:
            same_dir = [
                c for c in candidates if c.rsplit("/", 1)[0] == current.rsplit("/", 1)[0]
            ]
            return mapping[(same_dir or candidates)[0]], False
    return None, False


def relative_link(from_file: str, to_file: str) -> str:
    import posixpath

    start = posixpath.dirname(from_file) or "."
    return posixpath.relpath(to_file, start)


def convert_callouts(text: str) -> str:
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        match = CALLOUT_RE.match(lines[i].strip())
        if not match:
            out.append(lines[i])
            i += 1
            continue
        kind, marker, title = match.groups()
        ad_type = CALLOUT_TYPES.get(kind.lower(), "note")
        body: list[str] = []
        i += 1
        while i < len(lines):
            line = lines[i]
            if line.startswith(">"):
                body.append(re.sub(r"^>\s?", "", line))
                i += 1
            elif not line.strip():
                body.append("")
                i += 1
            else:
                break
        while body and not body[-1]:
            body.pop()
        header = "???" if marker == "-" else "!!!"
        title_part = f' "{title.strip()}"' if title.strip() else ""
        out.append(f"{header} {ad_type}{title_part}")
        for line in body:
            out.append(f"    {line}" if line.strip() else "")
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def transform_file(
    text: str,
    current: str,
    mapping: dict[str, str],
    lowered: dict[str, str],
    by_base: dict[str, list[str]],
    stats: dict[str, int],
) -> str:
    text = strip_front_matter(text)
    text = convert_callouts(text)

    lines = text.splitlines(keepends=True)
    result: list[str] = []
    in_fence = False

    def replace(match: re.Match[str]) -> str:
        embed, inner = match.groups()
        target_part, _, label = inner.partition("|")
        target, _, fragment = target_part.partition("#")
        target = target.strip()
        label = label.strip()
        display = label or target.rsplit("/", 1)[-1]
        if not target and fragment:
            stats["self_fragment"] += 1
            return f"[{label or 'lien'}](#{slug(fragment)})"
        staged, excluded = resolve(target, current, mapping, lowered, by_base)
        if staged is None:
            if excluded:
                stats["excluded"] += 1
                return f"{display} *(non publié)*"
            stats["unresolved"] += 1
            return display
        url = relative_link(current, staged) + ".md"
        if fragment:
            url += "#" + slug(fragment)
        stats["rewritten"] += 1
        if embed:
            stats["embeds"] += 1
        return f"[{display}]({url})"

    for line in lines:
        if FENCE_RE.match(line.lstrip()):
            in_fence = not in_fence
            result.append(line)
            continue
        result.append(line if in_fence else WIKILINK_RE.sub(replace, line))
    return "".join(result)


def main() -> int:
    sources, untracked = collect_sources()
    mapping = build_map(sources)
    lowered, by_base = build_indexes(mapping)

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()

    stats = {
        "files": 0,
        "rewritten": 0,
        "unresolved": 0,
        "excluded": 0,
        "embeds": 0,
        "self_fragment": 0,
        "skipped": 0,
    }

    for path in sources:
        src_rel = path.relative_to(ROOT).as_posix()[:-3]
        staged_rel = mapping[src_rel] + ".md"
        dest = OUT / staged_rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        text = path.read_text(encoding="utf-8", errors="replace")
        dest.write_text(
            transform_file(text, staged_rel[:-3], mapping, lowered, by_base, stats),
            encoding="utf-8",
            newline="\n",
        )
        stats["files"] += 1

    for path in [ROOT / d for d in PUBLIC_DIRS]:
        for item in path.rglob("*"):
            if item.is_file() and item.suffix.lower() != ".md":
                stats["skipped"] += 1

    titles: dict[str, dict[str, str]] = {}
    for src_rel, staged in mapping.items():
        head = (OUT / f"{staged}.md").read_text(encoding="utf-8")[:2000]
        title = next(
            (
                m.group(1).strip()
                for m in (re.match(r"^#\s+(.+)$", line) for line in head.splitlines())
                if m
            ),
            staged.rsplit("/", 1)[-1].replace("-", " "),
        )
        titles.setdefault(staged.split("/")[0], {})[staged] = title

    for folder, title in SECTION_TITLES.items():
        (OUT / folder).mkdir(parents=True, exist_ok=True)
        (OUT / folder / ".pages").write_text(f"title: {title}\n", encoding="utf-8")
        entries = sorted(titles.get(folder, {}).items(), key=lambda item: item[1].lower())
        if entries:
            lines = [f"# {title}", "", f"{len(entries)} fiches.", ""]
        else:
            lines = [
                f"# {title}",
                "",
                "Aucune fiche publiée dans cette section pour l'instant.",
                "",
            ]
        letter = ""
        for staged, page_title in entries:
            initial = page_title[0].upper()
            if initial != letter:
                letter = initial
                lines += ["", f"## {letter}", ""]
            lines.append(f"- [{page_title}]({staged.rsplit('/', 1)[-1]}.md)")
        (OUT / folder / "index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    (OUT / ".pages").write_text(
        "nav:\n"
        "  - index.md\n"
        "  - definitions.md\n"
        "  - auteurs\n"
        "  - concepts\n"
        "  - cours\n"
        "  - exemples\n"
        "  - notions\n"
        "  - oeuvres\n"
        "  - reperes\n",
        encoding="utf-8",
    )

    counts = {folder: len(titles.get(folder, {})) for folder in SECTION_TITLES}
    home = [
        "# Vault de philosophie",
        "",
        "Notes de philosophie : notions, concepts, auteurs, repères et œuvres.",
        "",
    ]
    for folder, title in SECTION_TITLES.items():
        home.append(f"- **[{title}]({folder}/index.md)** — {counts[folder]} fiches")
    home += [
        "",
        "D'autres fiches du vault (méthodologie, archives) ne sont pas publiées ici.",
        "",
    ]
    (OUT / "index.md").write_text("\n".join(home), encoding="utf-8")

    print(f"staged {stats['files']} pages -> {OUT.relative_to(ROOT)}")
    print(f"  wikilinks rewritten: {stats['rewritten']}")
    print(f"  embeds flattened:    {stats['embeds']}")
    print(f"  self fragments:      {stats['self_fragment']}")
    print(f"  unpublished targets: {stats['excluded']}")
    print(f"  unresolved targets:  {stats['unresolved']}")
    if stats["skipped"]:
        print(f"  non-markdown files ignored: {stats['skipped']}")
    if untracked:
        print(f"  untracked files skipped:    {len(untracked)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
