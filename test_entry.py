"""Tests for warning-label-v1 main.py (stdlib unittest, no pytest needed).

Covers the label gates (1-180 chars, at most 25 words, single line)
and that write_entry writes exactly the label plus a newline.
"""

import importlib.util
import pathlib
import sys
import unittest

REPO_DIR = pathlib.Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("warning_label_main", REPO_DIR / "main.py")
main = importlib.util.module_from_spec(SPEC)
sys.modules["warning_label_main"] = main
SPEC.loader.exec_module(main)

LABEL = "WARNING: This human says 'I'm almost there' while still at home in a towel."


class TestValidateLabel(unittest.TestCase):
    def test_accepts_real_label(self):
        self.assertEqual(main.validate_label(LABEL), LABEL)

    def test_rejects_over_180_chars(self):
        self.assertEqual(len("x" * 181), 181)
        with self.assertRaises(ValueError):
            main.validate_label("x" * 181)

    def test_rejects_over_25_words(self):
        label = " ".join(["word"] * 26)
        self.assertEqual(len(label.split()), 26)
        with self.assertRaises(ValueError):
            main.validate_label(label)

    def test_rejects_multiline_label(self):
        with self.assertRaises(ValueError):
            main.validate_label("first line\nsecond line")
        with self.assertRaises(ValueError):
            main.validate_label("first line\rsecond line")


class TestWriteEntry(unittest.TestCase):
    def test_write_entry_writes_exact_content(self):
        main.write_entry(LABEL)
        self.assertEqual(
            pathlib.Path("/output/entry.txt").read_text(encoding="utf-8"),
            LABEL + "\n",
        )

    def test_main_writes_label(self):
        main.main()
        self.assertEqual(
            pathlib.Path("/output/entry.txt").read_text(encoding="utf-8"),
            LABEL + "\n",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
