import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from build_directory_edition import build  # noqa: E402


def files(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes()
            for p in folder.rglob("*") if p.is_file() and p.name != ".DS_Store"}


class DirectoryEdition(unittest.TestCase):
    def test_up_to_date_with_the_main_skill(self):
        with tempfile.TemporaryDirectory() as tmp:
            fresh = Path(tmp) / "edition"
            build(fresh)
            self.assertEqual(files(fresh), files(ROOT / "directory-edition"),
                             "run python3 tools/build_directory_edition.py")

    def test_has_no_scripts(self):
        allowed = {".md", ".json", ".png", ""}
        for name, data in files(ROOT / "directory-edition").items():
            self.assertIn(Path(name).suffix, allowed, name)
            self.assertNotIn(b"check_text", data, name)
            self.assertFalse(data.startswith(b"#!"), name)


if __name__ == "__main__":
    unittest.main()
