import tempfile
import unittest
from pathlib import Path

from file_organiser import category_for, organise


class FileOrganiserTests(unittest.TestCase):
    def test_categories(self):
        self.assertEqual(category_for(Path("notes.PDF")), "Documents")
        self.assertEqual(category_for(Path("photo.png")), "Images")
        self.assertEqual(category_for(Path("mystery.xyz")), "Others")

    def test_dry_run_moves_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "a.txt").write_text("hello")
            organise(folder, dry_run=True)
            self.assertTrue((folder / "a.txt").exists())

    def test_organise_moves_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "song.mp3").write_bytes(b"x")
            (folder / "script.py").write_text("print(1)")
            summary = organise(folder)
            self.assertEqual(summary["Audio"], 1)
            self.assertTrue((folder / "Audio" / "song.mp3").exists())
            self.assertTrue((folder / "Code" / "script.py").exists())


if __name__ == "__main__":
    unittest.main()
