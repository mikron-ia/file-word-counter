import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from interface.walker import Walker


class WalkerTest(unittest.TestCase):
    def test_skips_unknown_files_and_counts_nested_documents(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "image.png").touch()
            (root / "notes.txt").write_text("first draft", encoding="utf-8")
            chapter = root / "chapter"
            chapter.mkdir()
            (chapter / "notes.txt").write_text("revised", encoding="utf-8")

            docs = Walker(directory).walk()

            self.assertCountEqual(
                [(Path(doc.file), doc.words) for doc in docs],
                [(root / "notes.txt", 2), (chapter / "notes.txt", 1)],
            )

    def test_only_unsupported_files_returns_no_documents(self):
        with TemporaryDirectory() as directory:
            (Path(directory) / "README").touch()
            (Path(directory) / "image.png").touch()

            self.assertEqual(Walker(directory).walk(), [])
