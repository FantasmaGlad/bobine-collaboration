#!/usr/bin/env python3
"""Writes one page per Stable release from the notes of Bobine and lists them in SUMMARY.md.

Prints the date of each page as JSON.

usage: releases.py BOBINE_RELEASES_DIR SOURCE_DIR
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

RELEASE_URL = "https://github.com/FantasmaGlad/Bobine/releases/tag"
ASSETS_URL = "https://raw.githubusercontent.com/FantasmaGlad/Bobine/main/docs/releases/assets/"
SITE_PAGE = re.compile(r"\]\(https://docs\.bobine\.fit/docs/(?P<page>[\w/.-]+)\.html(?P<anchor>#[\w-]+)?\)")
BANNER = re.compile(r'<p align="center">\s*<img [^>]*Assets/Images/LogoBanniere\.png[^>]*>\s*</p>\n+')
NOTES = re.compile(r"V(\d+)\.(\d+)\.(\d+)\.md")
ASSET = re.compile(r'src="assets/(?P<name>[\w.-]+)"')
PART = "# Releases\n"


class ReleaseError(ValueError):
    pass


def versions(names: list[str]) -> list[str]:
    found = sorted((tuple(map(int, match.groups())) for name in names if (match := NOTES.fullmatch(name))), reverse=True)
    return [".".join(map(str, version)) for version in found]


def page(notes: str, version: str) -> str:
    title, _, body = notes.partition("\n")
    if title != f"# Bobine {version}":
        raise ReleaseError(f"V{version}.md: unexpected title: {title}")
    body = BANNER.sub("", body).replace(ASSETS_URL, "assets/")
    body = SITE_PAGE.sub(lambda match: f"](../{match['page']}.md{match['anchor'] or ''})", body)
    return f"{title}\n\nRelease page: <{RELEASE_URL}/V{version}>.\n\n{body.lstrip()}"


def summary(text: str, listed: list[str]) -> str:
    if text.count(PART) != 1:
        raise ReleaseError("SUMMARY.md: one Releases part expected")
    lines = "".join(f"- [{version}](docs/releases/{version}.md)\n" for version in listed)
    return text.replace(PART, f"{PART}\n{lines}".rstrip("\n") + "\n", 1)


def written_on(notes: Path) -> str:
    def git(*arguments: str) -> str:
        return subprocess.run(
            ["git", "-C", str(notes.parent), *arguments],
            check=True, capture_output=True, text=True, timeout=30,
        ).stdout.strip()

    if git("rev-parse", "--is-shallow-repository") != "false":
        raise ReleaseError("the dates of the release pages need the full git history of Bobine")
    date = git("log", "-1", "--format=%cs", "--", notes.name)
    if not date:
        raise ReleaseError(f"{notes.name}: no commit")
    return date


def generate(releases: Path, source: Path) -> dict[str, str]:
    listed = versions([entry.name for entry in releases.iterdir()])
    if not listed:
        raise ReleaseError(f"{releases}: no release notes")
    target = source / "docs/releases"
    (target / "assets").mkdir(parents=True, exist_ok=True)
    dates: dict[str, str] = {}
    for version in listed:
        notes = releases / f"V{version}.md"
        text = page(notes.read_text(encoding="utf-8"), version)
        for name in sorted({match["name"] for match in ASSET.finditer(text)}):
            shutil.copyfile(releases / "assets" / name, target / "assets" / name)
        (target / f"{version}.md").write_text(text, encoding="utf-8")
        dates[f"docs/releases/{version}.md"] = written_on(notes)
    listing = source / "SUMMARY.md"
    listing.write_text(summary(listing.read_text(encoding="utf-8"), listed), encoding="utf-8")
    return dates


def main(arguments: list[str]) -> int:
    if len(arguments) != 2:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    try:
        dates = generate(Path(arguments[0]), Path(arguments[1]))
    except (OSError, subprocess.SubprocessError, ReleaseError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    json.dump(dates, sys.stdout, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
