"""Exercise the verifier with a standalone copy of the skill."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class VerifyPackageTests(unittest.TestCase):
    def test_only_absent_optional_siblings_are_skipped(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "travel-planner"
            shutil.copytree(Path(__file__).resolve().parents[1], root)
            command = [sys.executable, "scripts/verify_package.py"]
            result = subprocess.run(command, cwd=root, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout)

            (root.parent / "city-itinerary-builder").mkdir()
            (root / "links.md").write_text(
                "[Local](missing.md)\n[Unknown sibling](../other/SKILL.md)", encoding="utf-8"
            )
            result = subprocess.run(command, cwd=root, capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            for target in ("missing.md", "../other/SKILL.md", "../city-itinerary-builder/SKILL.md"):
                self.assertIn(f"missing link target {target}", result.stdout)
