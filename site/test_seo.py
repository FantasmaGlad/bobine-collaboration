import re
import sys
import unittest
from pathlib import Path
from xml.dom.minidom import parseString

sys.path.insert(0, str(Path(__file__).resolve().parent))

import seo

SUMMARY = """# Summary

[Introduction](README.md)

# Project

- [Overview](docs/overview.md)
- [Releases](docs/releases/README.md)
  - [7.0.0](docs/releases/7.0.0.md)

# Rules

- [Security](SECURITY.md)
"""
BOOK = {"title": "Bobine project documentation", "description": "Reference of Bobine."}
PAGES = seo.chapters(SUMMARY)
KNOWN = {page.path for page in PAGES}


class Chapters(unittest.TestCase):
    def test_parts_depths_and_the_introduction_are_read(self):
        self.assertEqual(
            [(page.part, page.title, page.depth) for page in PAGES],
            [("", "Introduction", 0), ("Project", "Overview", 0), ("Project", "Releases", 0),
             ("Project", "7.0.0", 1), ("Rules", "Security", 0)],
        )

    def test_an_unknown_line_is_refused(self):
        with self.assertRaises(seo.SiteError):
            seo.chapters("# Summary\n\n- Overview\n")


class Urls(unittest.TestCase):
    def test_a_readme_is_served_as_its_folder(self):
        self.assertEqual(seo.page_url("README.md"), "https://docs.bobine.fit/")
        self.assertEqual(seo.page_url("docs/releases/README.md"), "https://docs.bobine.fit/docs/releases/")
        self.assertEqual(seo.page_url("docs/overview.md"), "https://docs.bobine.fit/docs/overview.html")

    def test_relative_links_become_absolute(self):
        text, files = seo.rewrite(
            "[a](../overview.md#build) [b](./) [c](#top) [d](https://bobine.fit) ![e](chart.svg)",
            "docs/releases/7.0.0.md", KNOWN,
        )
        self.assertEqual(
            text,
            "[a](https://docs.bobine.fit/docs/overview.html#build) [b](https://docs.bobine.fit/docs/releases/) "
            "[c](https://docs.bobine.fit/docs/releases/7.0.0.html#top) [d](https://bobine.fit) "
            "![e](https://docs.bobine.fit/docs/releases/chart.svg)",
        )
        self.assertEqual(files, {"docs/releases/chart.svg"})

    def test_a_link_to_a_page_missing_from_the_summary_is_refused(self):
        with self.assertRaises(seo.SiteError):
            seo.rewrite("[gone](roadmap.md)", "docs/overview.md", KNOWN)


class Files(unittest.TestCase):
    def test_the_sitemap_lists_every_page_with_its_date(self):
        dates = {page.path: "2026-12-08" for page in PAGES}
        document = parseString(seo.sitemap(PAGES, dates))
        locations = [node.firstChild.data for node in document.getElementsByTagName("loc")]
        self.assertEqual(locations, [seo.page_url(page.path) for page in PAGES])
        self.assertEqual(len(document.getElementsByTagName("lastmod")), len(PAGES))

    def test_llms_lists_the_parts_and_no_url_is_followed_by_punctuation(self):
        text = seo.llms(BOOK, PAGES)
        self.assertTrue(text.startswith("# Bobine project documentation\n\n> Reference of Bobine.\n"))
        self.assertIn("\n## Project\n\n- [Overview](https://docs.bobine.fit/docs/overview.html)\n", text)
        self.assertIn("\n  - [7.0.0](https://docs.bobine.fit/docs/releases/7.0.0.html)\n", text)
        self.assertNotIn("Introduction", text)
        self.assertEqual(re.findall(r"https?://[^\s)]*[.,;:](?=\s|$)", text), [])

    def test_the_full_text_holds_every_page_but_the_introduction(self):
        texts = {page.path: f"# {page.title}\n\nBody.\n" for page in PAGES}
        text = seo.llms_full(BOOK, PAGES, texts)
        self.assertEqual(text.count("\n---\n"), len(PAGES) - 1)
        self.assertIn("URL: https://docs.bobine.fit/SECURITY.html\n\n# Security\n", text)
        self.assertNotIn("# Introduction", text)

    def test_robots_allows_every_crawler_and_names_the_sitemap(self):
        self.assertEqual(seo.robots(), "User-agent: *\nAllow: /\n\nSitemap: https://docs.bobine.fit/sitemap.xml\n")


if __name__ == "__main__":
    unittest.main()
