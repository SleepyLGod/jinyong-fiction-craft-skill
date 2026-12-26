# SPDX-FileCopyrightText: 2026 SleepyLGod and contributors
# SPDX-License-Identifier: LicenseRef-MITNC-1.0
"""Check corpus parsing and output protection without distributing any novel text."""
from __future__ import annotations

import json
import unittest
from pathlib import Path
from unittest.mock import patch

from analyze_corpus import TWO_LINE_TITLE_OPF, analyze_texts, load_paragraphs_from_dir


class CorpusTests(unittest.TestCase):
    """Feed synthetic chapter text to the real parser without writing user files."""

    def test_short_second_paragraph_is_body_text(self) -> None:
        directory = Path("sample")
        for first in ("第一章", "她停了下来。"):
            with self.subTest(first=first), patch.object(Path, "glob", return_value=[directory / "one.txt"]), \
                    patch.object(Path, "read_text", return_value=f"{first}\n等我\n门关了。"):
                count, paragraphs = load_paragraphs_from_dir(directory)
                expected = ["等我", "门关了。"] if first == "第一章" else [first, "等我", "门关了。"]
                self.assertEqual((count, paragraphs), (1, expected))

    def read_numbered(self, body: str, opf: str = TWO_LINE_TITLE_OPF) -> list[str]:
        """Read one in-memory numbered chapter with a separate subtitle."""
        manifest = {"collection_opf_sha256": opf, "coverage": [
            {"part": "part0000", "title": "目录"}, {"part": "part0001", "title": "第一回"}
        ]}
        with patch.object(Path, "read_text", side_effect=[json.dumps(manifest), body]), \
                patch.object(Path, "is_file", return_value=True):
            count, paragraphs = load_paragraphs_from_dir(Path("sample"), Path("source.json"))
        self.assertEqual(count, 1)
        return paragraphs

    def test_numbered_continuation_and_edition_specific_title(self) -> None:
        body = "[P0001] 第一回\n[P0002] 夜雨\n[P0003] 门前\n有水。\n[P0004] 她迈了过去。"
        self.assertEqual(self.read_numbered(body), ["门前\n有水。", "她迈了过去。"])
        self.assertEqual(self.read_numbered(body, "unknown"), ["夜雨", "门前\n有水。", "她迈了过去。"])

    def test_manifest_requires_a_body_and_all_chapters(self) -> None:
        with self.assertRaisesRegex(ValueError, "No Chinese body"):
            self.read_numbered("[P0001] 第一回\n[P0002] 夜雨\n[P0003] ...")
        with patch.object(Path, "is_file", return_value=False):
            manifest = '{"coverage":[{"part":"part0001","title":"第一回"}]}'
            with patch.object(Path, "read_text", return_value=manifest):
                with self.assertRaisesRegex(FileNotFoundError, "Missing chapter"):
                    load_paragraphs_from_dir(Path("sample"), Path("source.json"))

    def test_report_cannot_overwrite_input(self) -> None:
        # Use two real file identities with synthetic metadata. The loader never writes.
        source = Path(__file__).resolve()
        chapter = source.parents[1] / "LICENSES" / "CC-BY-4.0.txt"
        manifest = json.dumps({"coverage": [{"part": chapter.stem, "title": "第一回"}]})
        for report in (chapter, source):
            with self.subTest(report=report), patch.object(Path, "read_text", return_value=manifest):
                with self.assertRaisesRegex(ValueError, "overwrite an input"):
                    load_paragraphs_from_dir(chapter.parent, source, json_out=report)

    def test_metrics_and_empty_text(self) -> None:
        stats = analyze_texts("sample", 1, ["“等等！”", "门关了。"])
        self.assertEqual(stats["paragraphs"], 2)
        self.assertEqual(stats["total_hanzi"], 5)
        self.assertEqual(stats["dialogue_pct"], 40.0)
        with self.assertRaisesRegex(ValueError, "zero CJK"):
            analyze_texts("empty", 1, ["..."])


if __name__ == "__main__":
    unittest.main()
