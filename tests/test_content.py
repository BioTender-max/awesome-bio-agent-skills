import io
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path

from scripts.check_content import main, problems


class ContentTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def put(self, name, data=b""):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def test_all_published_text_surfaces(self):
        for filename, item in [
            ("README.md", b"bix-0000-q0"),
            ("bioskill_index_v4.csv", b"BIX-0000"),
            ("skills/source/name/test.py", b"def test_bix0000_pass()"),
            ("docs/example.md", b"BixBench question #0000"),
            ("catalog/rows.csv", b"bix_0000_q0"),
        ]:
            self.put(filename, b"header\n" + item)
        errors = list(problems(self.root))
        self.assertEqual(len(errors), 5)
        self.assertTrue(all(":2: BixBench" in error for error in errors))
        self.put("skills/example/bix-0000-q0/SKILL.md")
        self.assertIn("skills/example/bix-0000-q0: BixBench item identifier in path",
                      list(problems(self.root)))

    def test_archive_labels_and_pointer_fail_without_exposing_file_contents(self):
        self.put("bioskill_collection_v3.zip")
        self.put("skills/example/repo/qrels/test.tsv", b"private fixture")
        self.put("skills/demo/data.img", b"version https://git-lfs.github.com/spec/v1\n")
        output = io.StringIO()
        with redirect_stderr(output):
            self.assertEqual(main(self.root), 1)
        message = output.getvalue()
        self.assertIn("bioskill_collection_v3.zip", message)
        self.assertIn("qrels/test.tsv", message)
        self.assertIn("data.img", message)
        self.assertNotIn("private fixture", message)

    def test_ordinary_mentions_and_training_data_are_allowed(self):
        self.put("docs/policy.md", b"BixBench questions and tabix-123")
        self.put("skills/example/repo/qrels/train.tsv")
        self.put("skills/example/repo/queries/test.tsv")
        self.put("tests/sample.txt", b"bix-0000-q0")
        self.assertEqual(list(problems(self.root)), [])
