"""Pruebas unitarias de las herramientas editoriales."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_book
import create_chapter
import publish
import validate_book
from common import slug


class CommonTests(unittest.TestCase):
    def test_slug_normalizes_accents_and_length(self):
        self.assertEqual(slug("Cómo diseñar una solución"), "como-disenar-una-solucion")
        self.assertLessEqual(len(slug("a" * 100)), 40)


class ChapterGeneratorTests(unittest.TestCase):
    def test_metadata_maps_chapter_to_canonical_part_and_act(self):
        self.assertEqual(
            create_chapter.chapter_metadata(20),
            ("parte-05", "Parte V. IA aplicada", "Aplicar"),
        )

    def test_metadata_rejects_out_of_range_chapter(self):
        with self.assertRaises(ValueError):
            create_chapter.chapter_metadata(32)


class BuildTests(unittest.TestCase):
    @patch("build_book.shutil.which", return_value=None)
    def test_pdf_engine_is_required(self, _which):
        with self.assertRaises(SystemExit):
            build_book.require_pdf_engine()


class ValidatorTests(unittest.TestCase):
    def test_prose_ellipsis_is_not_a_placeholder(self):
        self.assertIsNone(
            validate_book.PLACEHOLDER_RE.search(
                "Términos como prompt, token, workflow, embedding… se definen."
            )
        )

    def test_template_ellipsis_is_a_placeholder(self):
        self.assertIsNotNone(
            validate_book.PLACEHOLDER_RE.search("| 🎯 Objetivo | … |")
        )


class PublishTests(unittest.TestCase):
    def test_release_version_accepts_supported_formats(self):
        publish.validate_version("1.0")
        publish.validate_version("2.1.3")

    def test_release_version_rejects_unsafe_values(self):
        for version in ("v1", "1", "1.0 beta", "../1.0"):
            with self.subTest(version=version), self.assertRaises(SystemExit):
                publish.validate_version(version)


if __name__ == "__main__":
    unittest.main()
