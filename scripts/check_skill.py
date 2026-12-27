#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 SleepyLGod and contributors
# SPDX-License-Identifier: LicenseRef-MITNC-1.0
"""Check the distributable skill without opening local books or calling a model."""
from __future__ import annotations

import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/SleepyLGod/jinyong-fiction-craft-skill"
ISSUE = ".github/ISSUE_TEMPLATE/usage-feedback.yml"
WORKFLOW = ".github/workflows/check.yml"
CC = "LICENSES/CC-BY-4.0.txt"
CODE = "LICENSES/MITNC-1.0.txt"
CODE_ID = "LicenseRef-MITNC-1.0"
REQUIRED = {
    "README.md", "SKILL.md", ".gitignore", "LICENSE", "THIRD_PARTY_NOTICE.md",
    CC, CODE, ISSUE, WORKFLOW, "docs/installation.md", "docs/local-corpus.md",
    "examples/choosing-a-method.md", "scripts/analyze_corpus.py", "scripts/check_skill.py",
    "scripts/test_check_skill.py", "scripts/test_analyze_corpus.py",
}
CLASSICAL = {
    "guides/01-voice-and-lexicon.md",
    "guides/02-character-and-dialogue.md",
    "guides/03-action-and-scenery.md",
}
MODERN = {"guides/04-modern-adaptation.md"}
CLASSICAL_TOPICS = {
    "topics/classical/narrator-and-rhythm.md",
    "topics/classical/character-voice.md",
    "topics/classical/perception-and-details.md",
    "topics/classical/plot-and-chapters.md",
}
MODERN_TOPICS = {
    "topics/modern/narration-and-dialogue.md",
    "topics/modern/actions-and-details.md",
    "topics/modern/objects-and-plot.md",
}
BOOKS = {"lcj": 12, "sdyx": 40, "xajh": 40, "sdxl": 40, "tlbb": 50, "ldj": 50}
LINK = re.compile(r"\[[^]\n]*\]\(([^)\n]+)\)")
LOCATOR = re.compile(r"([a-z0-9]+):(part\d+):P(\d+)(?:[–-]P?(\d+))?")


def package_paths(root: Path) -> set[str]:
    """Include tracked files even when ignored. Also support unpacked archives."""
    if (root / ".git").exists() and shutil.which("git"):
        names = subprocess.check_output(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=root
        )
        return set(os.fsdecode(names).split("\0")) - {""}

    paths = set()
    for directory, dirs, names in os.walk(root):
        parent = Path(directory)
        for name in dirs.copy():
            if name in {".git", ".local", "__pycache__"} or (parent == root and name == "data"):
                dirs.remove(name)
            elif (parent / name).is_symlink():
                raise ValueError(f"unexpected directory symlink: {name}")
        for name in names:
            if name not in {".git", ".DS_Store"} and not name.endswith(".pyc"):
                paths.add((parent / name).relative_to(root).as_posix())
    return paths


def read_package(root: Path) -> dict[str, str]:
    """Validate the file list before reading any distributable content."""
    names = package_paths(root)
    required = REQUIRED | CLASSICAL | MODERN | CLASSICAL_TOPICS | MODERN_TOPICS
    missing = required - names
    if missing:
        raise ValueError(f"missing required files: {sorted(missing)}")
    for name in sorted(names):
        if name not in required and not re.fullmatch(
            r"(?:(?:chapters|docs|examples)/[^/]+\.md|sources/[a-z]+\.json)", name
        ):
            raise ValueError(f"unexpected package path: {name}")
        path = root / name
        if path.is_symlink() or path.resolve() != path or not path.is_file():
            raise ValueError(f"expected regular file: {name}")
    return {name: (root / name).read_text(encoding="utf-8") for name in names}


def check_metadata(files: dict[str, str]) -> str:
    """Check the entry's published fields, install references and license identifiers."""
    skill, readme = files["SKILL.md"], files["README.md"]
    header = re.match(r"\A---\n(.*?)\n---\n", skill, re.S)
    if not header:
        raise ValueError("missing SKILL.md frontmatter")
    lines = header[1].splitlines()
    if "name: jinyong-fiction-craft" not in lines or "metadata:" not in lines:
        raise ValueError("invalid skill name or missing metadata")
    # This skill uses quoted strings for these fields, so no YAML library is needed.
    for field in ("description", "license"):
        values = [line.partition(": ")[2] for line in lines if line.startswith(f"{field}: ")]
        value = json.loads(values[0]) if len(values) == 1 else None
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"invalid skill {field}")
    versions = re.findall(r'^metadata:\n  version: "(\d+\.\d+\.\d+)"$', header[1], re.M)
    if len(versions) != 1 or f"（v{versions[0]}）" not in skill:
        raise ValueError("SKILL.md version mismatch")
    tag = f"v{versions[0]}"
    release = f"{REPO}/releases/tag/{tag}"
    if release not in files["docs/installation.md"] or not all(s in readme for s in (
        release, f"{REPO}/archive/refs/tags/{tag}.zip",
        f"jinyong-fiction-craft-skill-{versions[0]}/SKILL.md",
        f"git clone --branch {tag} --depth 1 {REPO}.git .agents/skills/jinyong-fiction-craft",
        f"{REPO}/issues/new?template=usage-feedback.yml",
    )):
        raise ValueError("README release, installation or feedback link mismatch")
    if not {"/data/", ".local/"} <= set(files[".gitignore"].splitlines()):
        raise ValueError("local book or cache exclusion missing")
    for name in ("LICENSE", "README.md", "THIRD_PARTY_NOTICE.md", "SKILL.md"):
        if not all(term in files[name] for term in ("CC BY 4.0", "MITNC-1.0")):
            raise ValueError(f"missing license scope in {name}")
    if "Attribution 4.0 International" not in files[CC] or "NO CLAUDE EXCLUSION" not in files[CODE]:
        raise ValueError("unrecognized license texts")
    for name, text in files.items():
        if name.startswith("scripts/") or name in {CODE, WORKFLOW, ISSUE}:
            expected = "CC-BY-4.0" if name == ISSUE else CODE_ID
            if re.findall(r"^(?:# )?SPDX-License-Identifier: (.+)$", text, re.M) != [expected]:
                raise ValueError(f"expected {expected} in {name}")
    return tag


def heading_ids(text: str) -> set[str]:
    """Collect explicit HTML anchors and slugs for the headings used in this project."""
    anchors = set(re.findall(r"""<a\s+id=["']([^"']+)""", text))
    counts: Counter[str] = Counter()
    for title in re.findall(r"^#{1,6} +(.+)$", text, re.M):
        base = "".join(c for c in title.strip().lower()
                       if c in "-_ " or unicodedata.category(c)[0] in "LN").replace(" ", "-")
        anchors.add(f"{base}-{counts[base]}" if counts[base] else base)
        counts[base] += 1
    return anchors


def check_links(files: dict[str, str]) -> int:
    """Check local files, directories, anchors, mode routing and close reading access."""
    documents = {k: v for k, v in files.items() if k.endswith(".md") or k == "LICENSE"}
    anchors = {name: heading_ids(text) for name, text in documents.items()}
    directories = {posixpath.dirname(name) for name in files} - {""}
    links: dict[str, set[str]] = {name: set() for name in documents}
    classical = CLASSICAL | CLASSICAL_TOPICS
    modern = MODERN | MODERN_TOPICS
    count = 0
    for name, text in documents.items():
        if re.search(r"/Users/|/private/|/tmp/|file://", text):
            raise ValueError(f"machine-specific path in {name}")
        for match in LINK.finditer(text):
            ref = urlsplit(match[1])
            if ref.scheme in {"https", "http", "mailto"}:
                continue
            target = name
            if ref.path:
                target = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(ref.path)))
            if ref.scheme or ref.netloc or (target not in files and target not in directories):
                raise ValueError(f"{name}: invalid local link {match[1]}")
            if ref.fragment and unquote(ref.fragment) not in anchors.get(target, set()):
                raise ValueError(f"{name}: missing anchor {match[1]}")
            if (name in classical and target in modern) or (name in modern and target in classical):
                raise ValueError(f"cross-mode link: {name} -> {target}")
            links[name].add(target)
            count += 1
    direct = links["SKILL.md"]
    chapters = {p for p in files if p.startswith("chapters/")}
    if len(chapters) != 17 or not chapters <= direct:
        raise ValueError(f"expected 17 direct close readings, missing links: {sorted(chapters - direct)}")
    for mode, expected, topics in (
        ("古风", CLASSICAL, CLASSICAL_TOPICS),
        ("非古风", MODERN, MODERN_TOPICS),
    ):
        rows = [line for line in files["SKILL.md"].splitlines()
                if line.startswith("| **开关") and f"`{mode}`" in line]
        if len(rows) != 1 or {urlsplit(s).path for s in LINK.findall(rows[0])} != expected:
            raise ValueError(f"wrong guide selection for {mode}")
        # A README link or a link from another topic is not a guide entry point.
        missing = topics.difference(*(links[guide] for guide in expected))
        if missing:
            raise ValueError(f"{mode} topics missing guide links: {sorted(missing)}")
    return count


def chapter_label(number: int) -> str:
    """Format a chapter number in the range used by the six books (1–50)."""
    digits = "一二三四五六七八九"
    tens, ones = divmod(number, 10)
    prefix = "" if tens == 0 else "十" if tens == 1 else digits[tens - 1] + "十"
    return "第" + prefix + (digits[ones - 1] if ones else "") + "回"


def check_sources(files: dict[str, str]) -> tuple[int, int]:
    """Match chapter counts and full paragraph references to the six public manifests."""
    bounds: dict[tuple[str, str], int] = {}
    counts = {}
    for name, text in files.items():
        if not name.startswith("sources/"):
            continue
        data = json.loads(text)
        book = data["source_id"]
        if book not in BOOKS or book in counts:
            raise ValueError(f"{name}: unexpected or duplicate source {book}")
        numbers = []
        for item in data["coverage"]:
            part, limit = item["part"], item["paragraphs"]
            if not re.fullmatch(r"part\d{4}", part) or (book, part) in bounds:
                raise ValueError(f"{name}: invalid or duplicate part {part}")
            if type(limit) is not int or limit < 0 or not re.fullmatch(r"[a-f0-9]{64}", item["xhtml_sha256"]):
                raise ValueError(f"{name}: invalid paragraph count or fingerprint for {part}")
            bounds[book, part] = limit
            chapter = re.match(r"第[一二三四五六七八九十]+回", item["title"])
            if chapter:
                if limit <= 2:
                    raise ValueError(f"{name}: empty chapter {chapter[0]}")
                numbers.append(chapter[0])
        counts[book] = len(numbers)
        if data["reading"]["novel_chapters"] != len(numbers):
            raise ValueError(f"{name}: declared chapter count differs from coverage")
        if numbers != [chapter_label(i) for i in range(1, BOOKS[book] + 1)]:
            raise ValueError(f"{name}: chapter numbers are not consecutive")
    if counts != BOOKS:
        raise ValueError(f"unexpected book coverage: {counts}")
    refs = 0
    for name, text in files.items():
        if not name.endswith(".md"):
            continue
        for ref in LOCATOR.finditer(text):
            book, part, start, end = ref.groups()
            if not 1 <= int(start) <= int(end or start) <= bounds.get((book, part), 0):
                raise ValueError(f"{name}: source out of bounds: {ref[0]}")
            refs += 1
    return sum(counts.values()), refs


def check(root: Path = ROOT) -> dict[str, int | str]:
    """Run offline checks and return counts for the inspected package."""
    files = read_package(root.resolve())
    tag = check_metadata(files)
    links = check_links(files)
    chapters, refs = check_sources(files)
    return {"version": tag, "files": len(files), "local_links": links,
            "topics": sum(name.startswith("topics/") for name in files),
            "novel_chapters": chapters, "full_locators": refs}


if __name__ == "__main__":
    try:
        print(json.dumps(check(), indent=2))
    except (ValueError, OSError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Package check failed: {exc}")
