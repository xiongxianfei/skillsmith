"""Exercise the C4 starter's destination and preservation guarantees."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / "skills" / "c4-architecture"


class StarterTest(unittest.TestCase):
    def run_starter(self, repo, target, *args):
        return subprocess.run(
            [sys.executable, str(SKILL / "scripts/init_project.py"),
             "--repo", str(repo), "--target", target, *args],
            capture_output=True, text=True, check=False,
        )

    def test_root_alias_rejected_before_writing(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            result = self.run_starter(repo, "scratch/..")
            self.assertEqual(result.returncode, 2, result.stdout)
            self.assertEqual(list(repo.iterdir()), [])

    def test_dry_run_then_repeat_preserves_files(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            target = "docs/architecture"
            self.assertEqual(self.run_starter(repo, target, "--dry-run").returncode, 0)
            self.assertEqual(list(repo.iterdir()), [])
            self.assertEqual(self.run_starter(repo, target).returncode, 0)
            model = repo / target / "model.d2"
            self.assertTrue(model.is_file())
            model.write_text("existing model", encoding="utf-8")
            self.assertEqual(self.run_starter(repo, target).returncode, 0)
            self.assertEqual(model.read_text(encoding="utf-8"), "existing model")
