"""Pruebas unitarias de las herramientas editoriales."""
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_book
import diagrams
import create_chapter
import publish
import validate_book
from common import slug


class CommonTests(unittest.TestCase):
    def test_slug_normalizes_accents_and_length(self):
        self.assertEqual(slug("Cómo diseñar una solución"), "como-disenar-una-solucion")
        self.assertLessEqual(len(slug("a" * 100)), 40)


class ChapterGeneratorTests(unittest.TestCase):
    def test_sections_follow_canonical_index_and_preserve_subtopics(self):
        sections = create_chapter.chapter_sections(5)
        self.assertIn("## 05.1 Técnicas de razonamiento", sections)
        self.assertIn("- Chain of Thought", sections)
        self.assertIn("## 05.3 Integración con herramientas", sections)
        self.assertNotIn("## 06.", sections)

    def test_all_chapters_have_canonical_sections(self):
        for number in range(32):
            with self.subTest(chapter=number):
                self.assertIn(f"## {number:02d}.1 ", create_chapter.chapter_sections(number))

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


class DiagramTests(unittest.TestCase):
    REF = "Texto.\n\n`diagrams/cap-02-fig-01-pipeline-llm.mmd`\n\nMás texto con `diagrams/x.mmd` en línea."

    def test_only_standalone_references_are_detected(self):
        self.assertEqual(
            diagrams.references(self.REF),
            ["diagrams/cap-02-fig-01-pipeline-llm.mmd"],
        )

    def test_caption_comes_from_header_comment(self):
        mmd = ROOT / "diagrams" / "cap-02-fig-01-pipeline-llm.mmd"
        self.assertTrue(diagrams.caption(mmd).startswith("Figura 2.1 — "))

    def test_web_expansion_produces_mermaid_fence(self):
        out = diagrams.expand_for_web(self.REF)
        self.assertIn("```mermaid\n---\nconfig: {", out)
        self.assertRegex(out, r"---\nflowchart (TB|TD|LR)")
        self.assertIn("*Figura 2.1 — ", out)
        self.assertNotIn("%%", out)

    def test_font_extraction_from_deb(self):
        import io, tarfile, tempfile
        import extraer_fuente_deb

        def ar_member(name, body):
            head = (f"{name:<16}{0:<12}{0:<6}{0:<6}{100644:<8}{len(body):<10}`\n").encode()
            return head + body + (b"\n" if len(body) % 2 else b"")

        tar_buf = io.BytesIO()
        with tarfile.open(fileobj=tar_buf, mode="w:gz") as tar:
            for path, data in [("./usr/share/fonts/truetype/Symbola_hint.ttf", b"FUENTE"),
                               ("./usr/share/doc/README", b"texto")]:
                info = tarfile.TarInfo(path); info.size = len(data)
                tar.addfile(info, io.BytesIO(data))
        deb = b"!<arch>\n" + ar_member("debian-binary", b"2.0\n") + ar_member("data.tar.gz", tar_buf.getvalue())
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "x.deb"; src.write_bytes(deb)
            out = extraer_fuente_deb.extraer(src, Path(d) / "fuentes")
            self.assertEqual([f.name for f in out], ["Symbola_hint.ttf"])
            self.assertEqual(out[0].read_bytes(), b"FUENTE")
            src.write_bytes(b"no es un deb")
            with self.assertRaises(SystemExit):
                extraer_fuente_deb.extraer(src, Path(d) / "fuentes")

    def test_portal_links_outside_manuscript_point_to_repo(self):
        import mkdocs_hooks
        md = ("[Soluciones](../../exercises/cap-05/soluciones.md) · "
              "[Cap. 4](../parte-02/cap-04-anatoma-del-prompt.md) · "
              "[Plantilla](../../templates/prompt.md#prompt) · "
              "[Web](https://example.org) · [Ancla](#seccion)")
        out = mkdocs_hooks.companion_links(
            md, "parte-02/cap-05-tcnicas-avanzadas.md",
            "https://github.com/extremeiro/DominarIA2026")
        base = "https://github.com/extremeiro/DominarIA2026/blob/next/"
        self.assertIn(f"]({base}exercises/cap-05/soluciones.md)", out)
        self.assertIn(f"]({base}templates/prompt.md#prompt)", out)
        self.assertIn("](../parte-02/cap-04-anatoma-del-prompt.md)", out)
        self.assertIn("](https://example.org)", out)
        self.assertIn("](#seccion)", out)

    @patch("diagrams.shutil.which", return_value=None)
    def test_mmdc_is_required_without_override(self, _which):
        with patch.dict("os.environ", {}, clear=False) as env:
            env.pop("MMDC", None)
            with self.assertRaises(SystemExit):
                diagrams.find_mmdc()

    def test_tall_figures_are_limited_by_height(self):
        import struct, tempfile, zlib
        def png(w, h):
            ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
            f = Path(tempfile.mkstemp(suffix=".png")[1])
            f.write_bytes(b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR" + ihdr
                          + struct.pack(">I", zlib.crc32(b"IHDR" + ihdr)))
            return f
        self.assertEqual(diagrams.size_attr(png(400, 1200)), "{height=17cm}")
        self.assertEqual(diagrams.size_attr(png(1400, 500)), "{width=100%}")

    def test_style_theme_is_valid_and_monochrome_plus_accent(self):
        cfg = json.loads(diagrams.STYLE.read_text(encoding="utf-8"))
        self.assertEqual(cfg["theme"], "base")
        self.assertIn(".node.acento", cfg["themeCSS"])

    def test_export_fails_on_missing_diagram(self):
        with self.assertRaises(SystemExit):
            diagrams.expand_for_export("`diagrams/no-existe.mmd`", ROOT / "build", ["mmdc"])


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
