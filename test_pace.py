import unittest
from pathlib import Path
from pace import check, seconds


class PaceTests(unittest.TestCase):
    def test_examples(self):
        for name, duration in [("short", 30), ("long", 300)]:
            text = (Path(__file__).parent / (name + ".md")).read_text(encoding="utf8")
            self.assertTrue(all(row[2] >= 0 for row in check(text, target=duration)))

    def test_audio(self):
        text = "## 00:00-00:02\nVO: नमस्ते दुनिया\nPicture — a sunrise\nPause: 1"
        self.assertEqual(check(text, 60)[0][1:], (2, -1))
        self.assertEqual(check(text, 120)[0][2], 0)

    def test_invalid(self):
        for bad in ["", "VO: hello", "## 00:01-00:04\nVO: hi",
                    "## 00:00-00:60\nVO: hi", "## 00:00-00:01\nVO: hi\nPause: nan"]:
            with self.assertRaises(ValueError):
                check(bad)

    def test_hour(self):
        self.assertEqual(seconds("01:02:03"), 3723)

    def test_target(self):
        with self.assertRaises(ValueError):
            check("## 00:00-00:10\nVO: hello", target=20)
