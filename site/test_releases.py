import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import releases

NOTES = """# Bobine 7.0.0

<p align="center">
  <img alt="Bobine" src="https://raw.githubusercontent.com/FantasmaGlad/Bobine/main/Assets/Images/LogoBanniere.png" width="100%">
</p>

7.0.0 follows 6.0.0.

<p align="center">
  <img alt="Search" src="https://raw.githubusercontent.com/FantasmaGlad/Bobine/main/docs/releases/assets/V7.0.0-search.svg" width="760">
</p>

Method: [performance](https://docs.bobine.fit/docs/performance.html#method).
"""


class Versions(unittest.TestCase):
    def test_only_stable_notes_are_listed_newest_first(self):
        names = ["V7.0.0.md", "V10.1.0.md", "V7.2.1.md", "assets", "README.md", "V7.0.md"]
        self.assertEqual(releases.versions(names), ["10.1.0", "7.2.1", "7.0.0"])


class Page(unittest.TestCase):
    def test_the_page_links_the_release_and_reads_figures_and_pages_from_the_site(self):
        text = releases.page(NOTES, "7.0.0")
        self.assertTrue(text.startswith(
            "# Bobine 7.0.0\n\nRelease page: <https://github.com/FantasmaGlad/Bobine/releases/tag/V7.0.0>.\n\n7.0.0 follows"))
        self.assertNotIn("LogoBanniere", text)
        self.assertIn('src="assets/V7.0.0-search.svg"', text)
        self.assertIn("[performance](../performance.md#method)", text)
        self.assertNotIn("raw.githubusercontent.com", text)

    def test_notes_of_another_version_are_refused(self):
        with self.assertRaises(releases.ReleaseError):
            releases.page(NOTES, "7.0.1")


class Summary(unittest.TestCase):
    def test_the_pages_are_listed_under_the_releases_part(self):
        text = releases.summary("# Summary\n\n# Releases\n\n# Reference\n", ["7.1.0", "7.0.0"])
        self.assertEqual(
            text,
            "# Summary\n\n# Releases\n\n- [7.1.0](docs/releases/7.1.0.md)\n- [7.0.0](docs/releases/7.0.0.md)\n\n# Reference\n",
        )

    def test_a_summary_without_the_part_is_refused(self):
        with self.assertRaises(releases.ReleaseError):
            releases.summary("# Summary\n\n# Reference\n", ["7.0.0"])


if __name__ == "__main__":
    unittest.main()
