"""TDD-lite tests for the one-word entry (kit requirements).

Kit gate: /output/entry.txt must be UTF-8 text of 1-280 characters,
not only whitespace. Judge brief: exactly ONE real word.
"""
import os
import subprocess
import sys
import tempfile
import unittest

ENTRY_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN_PY = os.path.join(ENTRY_DIR, "main.py")


def run_main(output_path):
    env = dict(os.environ, ENTRY_OUTPUT=output_path)
    return subprocess.run(
        [sys.executable, MAIN_PY], env=env,
        capture_output=True, text=True, timeout=30,
    )


class TestOneWordEntry(unittest.TestCase):
    def test_main_exits_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            result = run_main(out)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(os.path.exists(out))

    def test_entry_is_exactly_one_word(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            run_main(out)
            with open(out, "rb") as f:
                raw = f.read()
            text = raw.decode("utf-8")  # must be valid UTF-8
            self.assertEqual(len(text.split()), 1, "entry must be one word")
            self.assertEqual(text, text.strip(), "no surrounding whitespace")

    def test_entry_length_within_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            run_main(out)
            with open(out, encoding="utf-8") as f:
                text = f.read()
            self.assertGreaterEqual(len(text), 1)
            self.assertLessEqual(len(text), 280)

    def test_entry_not_only_whitespace(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            run_main(out)
            with open(out, encoding="utf-8") as f:
                text = f.read()
            self.assertTrue(text.strip())

    def test_deterministic_two_runs_byte_identical(self):
        with tempfile.TemporaryDirectory() as tmp:
            out1 = os.path.join(tmp, "entry1.txt")
            out2 = os.path.join(tmp, "entry2.txt")
            run_main(out1)
            run_main(out2)
            with open(out1, "rb") as f:
                first = f.read()
            with open(out2, "rb") as f:
                second = f.read()
            self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
