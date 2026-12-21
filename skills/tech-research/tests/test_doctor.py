import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import doctor  # noqa: E402

ROWS = [
    ("yt-dlp", True, True, "pipx install yt-dlp"),
    ("notebooklm-py", False, True, "pipx install notebooklm-py"),
    ("gh", False, False, "gh auth login"),
]


class RenderTest(unittest.TestCase):
    def test_vietnamese_is_default(self):
        text, failed = doctor.render(ROWS)
        self.assertTrue(failed)
        self.assertEqual(text.splitlines(), [
            "[OK  ] yt-dlp",
            "[THIẾU] notebooklm-py  ->  pipx install notebooklm-py",
            "[tuỳ chọn] gh  ->  gh auth login",
            "",
            "Còn thiếu mục bắt buộc, hãy sửa rồi chạy lại.",
        ])

    def test_english(self):
        text, failed = doctor.render(ROWS, lang="en")
        self.assertTrue(failed)
        self.assertEqual(text.splitlines(), [
            "[OK  ] yt-dlp",
            "[MISSING] notebooklm-py  ->  pipx install notebooklm-py",
            "[optional] gh  ->  gh auth login",
            "",
            "Required items are missing. Fix them and run again.",
        ])

    def test_ready_when_only_optional_items_are_missing(self):
        self.assertEqual(doctor.render(ROWS[:1] + ROWS[2:], lang="en")[0].splitlines()[-1], "Ready.")
        self.assertEqual(doctor.render(ROWS[:1] + ROWS[2:])[0].splitlines()[-1], "Sẵn sàng.")


if __name__ == "__main__":
    unittest.main()
