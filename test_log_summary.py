"""Tests for the log parser's counting and skip rules."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from log_summary import summarize_log


class SummarizeLogTests(unittest.TestCase):
    def summarize(self, contents: str):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "input.log"
            path.write_text(contents, encoding="utf-8")
            return summarize_log(path)

    def test_counts_supported_levels(self):
        counts, skipped = self.summarize(
            "INFO 服务已启动\nWARNING retrying\nINFO ready\nERROR failed\n"
        )

        self.assertEqual(counts, {"INFO": 2, "WARNING": 1, "ERROR": 1})
        self.assertEqual(skipped, 0)

    def test_ignores_blank_lines_and_counts_unsupported_levels(self):
        counts, skipped = self.summarize(
            "\n  \nUNKNOWN ignored\n\tERROR failed\n"
        )

        self.assertEqual(counts, {"ERROR": 1})
        self.assertEqual(skipped, 1)

    def test_empty_file_has_no_counts_or_skipped_lines(self):
        counts, skipped = self.summarize("")

        self.assertEqual(counts, {})
        self.assertEqual(skipped, 0)


if __name__ == "__main__":
    unittest.main()
