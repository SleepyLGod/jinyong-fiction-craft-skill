# SPDX-FileCopyrightText: 2026 SleepyLGod and contributors
# SPDX-License-Identifier: LicenseRef-MITNC-1.0
"""Exercise failure cases using in-memory variants of the public package."""
from __future__ import annotations

import json
import posixpath
import unittest
from unittest.mock import patch

import check_skill as checker


class PackageTests(unittest.TestCase):
    """Keep published routes, license declarations and reference bounds verifiable."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.files = checker.read_package(checker.ROOT)

    def test_archive_and_checkout_have_the_same_public_files(self) -> None:
        with patch.object(checker.shutil, "which", return_value=None):
            self.assertEqual(checker.read_package(checker.ROOT), self.files)

    def test_private_files_cannot_pass_as_published_content(self) -> None:
        for extra in ("data/book.epub", ".local/reader.txt", "sources/reader.txt",
                      "private.md", "topics/modern/draft.md"):
            with self.subTest(path=extra), patch.object(
                checker, "package_paths", return_value=set(self.files) | {extra}
            ):
                with self.assertRaisesRegex(ValueError, "unexpected package path"):
                    checker.read_package(checker.ROOT)

    def test_license_text_must_ship(self) -> None:
        for missing in (checker.CC, checker.CODE, "THIRD_PARTY_NOTICE.md"):
            with self.subTest(path=missing), patch.object(
                checker, "package_paths", return_value=set(self.files) - {missing}
            ):
                with self.assertRaisesRegex(ValueError, "missing required files"):
                    checker.read_package(checker.ROOT)

    def test_license_identifiers_are_separate(self) -> None:
        for path in (checker.ISSUE, checker.WORKFLOW, "scripts/analyze_corpus.py", checker.CODE):
            with self.subTest(path=path):
                changed = self.files[path].replace("SPDX-License-Identifier:", "Missing:", 1)
                with self.assertRaisesRegex(ValueError, "expected .* in"):
                    checker.check_metadata({**self.files, path: changed})

    def test_stale_install_references_fail(self) -> None:
        for path, marker in (("README.md", "--branch v"), ("docs/installation.md", "/releases/tag/v")):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "installation"):
                outdated = self.files[path].replace(marker, marker + "0.")
                checker.check_metadata({**self.files, path: outdated})

    def test_missing_anchor_and_outside_link_fail(self) -> None:
        for link in ("#missing-anchor", "../SKILL.md", "data/", "chapters/missing.md"):
            with self.subTest(link=link):
                readme = self.files["README.md"] + f"\n[test]({link})"
                with self.assertRaisesRegex(ValueError, "missing anchor|invalid local link"):
                    checker.check_links({**self.files, "README.md": readme})

    def test_guides_cannot_send_readers_to_the_other_mode(self) -> None:
        for path, other in (("guides/01-voice-and-lexicon.md", "04-modern-adaptation.md"),
                            ("guides/04-modern-adaptation.md", "01-voice-and-lexicon.md")):
            with self.subTest(path=path):
                routed = self.files[path] + f"\n[test]({other})"
                with self.assertRaisesRegex(ValueError, "cross-mode"):
                    checker.check_links({**self.files, path: routed})

    def test_topic_files_must_ship(self) -> None:
        for topic in checker.CLASSICAL_TOPICS | checker.MODERN_TOPICS:
            with self.subTest(path=topic), patch.object(
                checker, "package_paths", return_value=set(self.files) - {topic}
            ):
                with self.assertRaisesRegex(ValueError, "missing required files"):
                    checker.read_package(checker.ROOT)

    def test_topic_requires_a_guide_link_even_if_listed_in_readme(self) -> None:
        for topic in checker.CLASSICAL_TOPICS | checker.MODERN_TOPICS:
            files = self.files.copy()
            for guide in checker.CLASSICAL | checker.MODERN:
                files[guide] = checker.LINK.sub(
                    lambda m: "" if m[1].split("#")[0] == f"../{topic}" else m[0], files[guide]
                )
            with self.subTest(topic=topic), self.assertRaisesRegex(ValueError, "missing guide links"):
                checker.check_links(files)

    def test_topics_obey_mode_in_both_directions(self) -> None:
        for source, target in (
            ("guides/04-modern-adaptation.md", "topics/classical/character-voice.md"),
            ("topics/classical/character-voice.md", "guides/04-modern-adaptation.md"),
            ("topics/modern/actions-and-details.md", "topics/classical/plot-and-chapters.md"),
        ):
            link = posixpath.relpath(target, posixpath.dirname(source))
            changed = self.files[source] + f"\n[test]({link})"
            with self.subTest(source=source), self.assertRaisesRegex(ValueError, "cross-mode"):
                checker.check_links({**self.files, source: changed})

    def test_entry_cannot_route_modern_to_classical(self) -> None:
        skill = self.files["SKILL.md"].replace(
            "guides/04-modern-adaptation.md)", "guides/01-voice-and-lexicon.md)", 1
        )
        with self.assertRaisesRegex(ValueError, "wrong guide selection"):
            checker.check_links({**self.files, "SKILL.md": skill})

    def test_close_reading_needs_an_entry_link(self) -> None:
        skill = self.files["SKILL.md"].replace("chapters/lcj-evidence-chain.md", "chapters/lcj-perception.md")
        with self.assertRaisesRegex(ValueError, "missing links"):
            checker.check_links({**self.files, "SKILL.md": skill})

    def test_missing_and_duplicate_chapters_fail(self) -> None:
        path = "sources/lianchengjue.json"
        data = json.loads(self.files[path])
        chapter = next(item for item in data["coverage"] if item["title"].startswith("第一回"))
        data["coverage"].remove(chapter)
        with self.assertRaisesRegex(ValueError, "chapter count"):
            checker.check_sources({**self.files, path: json.dumps(data)})
        data["coverage"].extend([chapter, chapter])
        with self.assertRaisesRegex(ValueError, "duplicate part"):
            checker.check_sources({**self.files, path: json.dumps(data)})

    def test_wrong_chapter_number_with_same_total_fails(self) -> None:
        path = "sources/lianchengjue.json"
        data = json.loads(self.files[path])
        chapter = next(item for item in data["coverage"] if item["title"].startswith("第八回"))
        chapter["title"] = "第八十回"
        with self.assertRaisesRegex(ValueError, "not consecutive"):
            checker.check_sources({**self.files, path: json.dumps(data)})

    def test_locator_must_belong_to_the_right_book_and_be_in_range(self) -> None:
        topic = "topics/modern/objects-and-plot.md"
        for ref in ("ldj:part0307:P0001", "lcj:part0307:P0000", "lcj:part0307:P0091–P0089",
                    "lcj:part0307:P0002–P9999"):
            with self.subTest(ref=ref), self.assertRaisesRegex(ValueError, "source out of bounds"):
                checker.check_sources({**self.files, topic: self.files[topic] + f"\n{ref}"})


if __name__ == "__main__":
    unittest.main()
