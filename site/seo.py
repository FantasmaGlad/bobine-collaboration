#!/usr/bin/env python3
"""Writes robots.txt, sitemap.xml, llms.txt and llms-full.txt for the built book.

usage: seo.py OUTPUT_DIR SOURCE_DIR GENERATED_DATES_JSON
"""
from __future__ import annotations

import json
import posixpath
import re
import subprocess
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path
from xml.sax.saxutils import escape

SITE_URL = "https://docs.bobine.fit"
SOURCE_URL = "https://github.com/FantasmaGlad/bobine-collaboration"
WEBSITE_URL = "https://bobine.fit"
GENERATED_FROM = {"docs/performance.md": ("site/performance.json", "site/charts.py")}
PART = re.compile(r"# (?P<title>.+)")
CHAPTER = re.compile(r"(?P<indent> *)(?:- )?\[(?P<title>[^\]]+)\]\((?P<path>[^)\s]+\.md)\)")
LINK = re.compile(r"(?P<head>!?\[[^\]]*\]\()(?P<target>[^)\s]+)\)")
EXTERNAL = re.compile(r"[a-z][a-z0-9+.-]*:")


class SiteError(ValueError):
    pass


@dataclass(frozen=True)
class Page:
    part: str
    title: str
    path: str
    depth: int


def chapters(summary: str) -> list[Page]:
    pages: list[Page] = []
    part = ""
    for line in summary.splitlines()[1:]:
        if heading := PART.fullmatch(line):
            part = heading["title"]
        elif chapter := CHAPTER.fullmatch(line):
            pages.append(Page(part, chapter["title"], chapter["path"], len(chapter["indent"]) // 2))
        elif line.strip():
            raise SiteError(f"SUMMARY.md: unexpected line: {line}")
    return pages


def output_path(path: str) -> str:
    folder, name = posixpath.split(path)
    return posixpath.join(folder, "index.html") if name == "README.md" else f"{path[:-3]}.html"


def page_url(path: str) -> str:
    built = output_path(path)
    return f"{SITE_URL}/{built.removesuffix('index.html')}"


def absolute(target: str, page: str, known: set[str]) -> tuple[str, str | None]:
    if EXTERNAL.match(target):
        return target, None
    if target.startswith("#"):
        return f"{page_url(page)}{target}", None
    path, _, anchor = target.partition("#")
    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(page), path))
    if path.endswith("/"):
        resolved = posixpath.join(resolved, "README.md")
    suffix = f"#{anchor}" if anchor else ""
    if not resolved.endswith(".md"):
        return f"{SITE_URL}/{resolved}{suffix}", resolved
    if resolved not in known:
        raise SiteError(f"{page}: link to a page missing from SUMMARY.md: {target}")
    return f"{page_url(resolved)}{suffix}", None


def rewrite(markdown: str, page: str, known: set[str]) -> tuple[str, set[str]]:
    files: set[str] = set()

    def replace(match: re.Match[str]) -> str:
        url, file = absolute(match["target"], page, known)
        if file:
            files.add(file)
        return f"{match['head']}{url})"

    return LINK.sub(replace, markdown), files


def robots() -> str:
    return f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n"


def sitemap(pages: list[Page], dates: dict[str, str]) -> str:
    rows = "".join(
        f"  <url><loc>{escape(page_url(page.path))}</loc><lastmod>{dates[page.path]}</lastmod></url>\n"
        for page in pages
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n'
    )


def llms(book: dict[str, str], pages: list[Page]) -> str:
    lines = [
        f"# {book['title']}", "", f"> {book['description']}", "",
        f"- [Full text of every page]({SITE_URL}/llms-full.txt)",
        f"- [Bobine website]({WEBSITE_URL}), [llms.txt]({WEBSITE_URL}/llms.txt)",
        f"- [Source of this documentation]({SOURCE_URL}), MIT license",
    ]
    part = ""
    for page in pages:
        if page.part and page.part != part:
            part = page.part
            lines += ["", f"## {part}", ""]
        if page.part:
            lines.append(f"{'  ' * page.depth}- [{page.title}]({page_url(page.path)})")
    return "\n".join(lines) + "\n"


def llms_full(book: dict[str, str], pages: list[Page], texts: dict[str, str]) -> str:
    blocks = [f"# {book['title']}\n\n> {book['description']}\n\nSource: {SOURCE_URL}\n"]
    for page in pages:
        if page.part:
            blocks.append(f"---\n\nURL: {page_url(page.path)}\n\n{texts[page.path].strip()}\n")
    return "\n".join(blocks)


def last_change(path: str) -> str:
    sources = (path, *GENERATED_FROM.get(path, ()))
    date = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", *sources],
        check=True, capture_output=True, text=True, timeout=30,
    ).stdout.strip()
    if not date:
        raise SiteError(f"{path}: no commit")
    return date


def full_history() -> None:
    shallow = subprocess.run(
        ["git", "rev-parse", "--is-shallow-repository"],
        check=True, capture_output=True, text=True, timeout=30,
    ).stdout.strip()
    if shallow != "false":
        raise SiteError("the dates of the pages need the full git history")


def collect(out: Path, source: Path) -> tuple[dict[str, str], list[Page], dict[str, str]]:
    book = tomllib.loads(Path("book.toml").read_text(encoding="utf-8"))["book"]
    pages = chapters((source / "SUMMARY.md").read_text(encoding="utf-8"))
    known = {page.path for page in pages}
    texts: dict[str, str] = {}
    files: set[str] = set()
    for page in pages:
        if not (out / output_path(page.path)).is_file():
            raise SiteError(f"{page.path}: not built")
        texts[page.path], found = rewrite((source / page.path).read_text(encoding="utf-8"), page.path, known)
        files |= found
    missing = sorted(file for file in files if not (out / file).exists())
    if missing:
        raise SiteError(f"links to missing files: {', '.join(missing)}")
    return book, pages, texts


def main(arguments: list[str]) -> int:
    if len(arguments) != 3:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    out = Path(arguments[0])
    try:
        full_history()
        generated = json.loads(Path(arguments[2]).read_text(encoding="utf-8"))
        book, pages, texts = collect(out, Path(arguments[1]))
        dates = {page.path: generated.get(page.path) or last_change(page.path) for page in pages}
    except (OSError, KeyError, ValueError, subprocess.SubprocessError, SiteError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    (out / "robots.txt").write_text(robots(), encoding="utf-8")
    (out / "sitemap.xml").write_text(sitemap(pages, dates), encoding="utf-8")
    (out / "llms.txt").write_text(llms(book, pages), encoding="utf-8")
    (out / "llms-full.txt").write_text(llms_full(book, pages, texts), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
