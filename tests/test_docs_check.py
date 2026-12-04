import tempfile
import unittest
from pathlib import Path

from scripts.check_docs import check_readme_links


class ReadmeLinkChecks(unittest.TestCase):
    def test_rejects_readme_with_no_local_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            readme = root / "README.md"
            target_dir = root / "deployment-fixes"
            target_dir.mkdir()
            readme.write_text("No links here.\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "no relative file links"):
                check_readme_links(readme, target_dir)

    def test_rejects_missing_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            readme = root / "README.md"
            target_dir = root / "deployment-fixes"
            target_dir.mkdir()
            readme.write_text("[patch](missing.patch)\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "missing link target"):
                check_readme_links(readme, target_dir)

    def test_accepts_existing_relative_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            readme = root / "README.md"
            target_dir = root / "deployment-fixes"
            target_dir.mkdir()
            (target_dir / "fix.patch").write_text("patch", encoding="utf-8")
            readme.write_text("[patch](fix.patch)\n", encoding="utf-8")
            self.assertEqual(check_readme_links(readme, target_dir), [target_dir / "fix.patch"])


if __name__ == "__main__":
    unittest.main()
