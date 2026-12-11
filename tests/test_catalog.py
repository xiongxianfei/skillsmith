"""Check that the README points to exactly the skills people can install."""
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class CatalogTest(unittest.TestCase):
    def test_catalog_links_match_installed_skills(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        entries = re.findall(
            r"^\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|\s*`/([^`]+)`", readme, re.MULTILINE
        )
        expected = [
            (path.parent.name, path.relative_to(ROOT).as_posix(), path.parent.name)
            for path in (ROOT / "skills").glob("*/SKILL.md")
        ]
        self.assertCountEqual(entries, expected)
