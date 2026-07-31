#!/usr/bin/env python3
"""build_book.py [docx|epub|html|pdf|all] — genera las salidas con Pandoc en el orden canónico."""
import shutil
import subprocess
import sys
from common import ROOT

TARGETS = {"docx", "epub", "html", "pdf", "all"}
META = ["--metadata", "title=Dominar la Inteligencia Artificial en 2026",
        "--metadata", "subtitle=De usuario a arquitecto de soluciones basadas en IA",
        "--metadata", "lang=es", "--toc", "--toc-depth=2", "--number-sections"]

def sources():
    man = ROOT / "manuscript"
    files = [man / "prologo.md"]
    for p in [f"parte-{i:02d}" for i in range(11)]:
        files += sorted((man / p).glob("*.md"))
    files += sorted((man / "apendices").glob("*.md"))
    return [str(f) for f in files if f.exists()]

def build(fmt: str, out: str, extra=None):
    cmd = ["pandoc", *sources(), *META, "-o", str(ROOT / "exports" / out)] + (extra or [])
    subprocess.run(cmd, check=True)
    print(f"OK exports/{out}")

def require_pdf_engine() -> str:
    engine = shutil.which("tectonic") or shutil.which("xelatex")
    if not engine:
        raise SystemExit(
            "ERROR: no se puede generar PDF: instala tectonic o xelatex."
        )
    return engine

def main():
    target = sys.argv[1] if len(sys.argv) > 1 else "all"
    if target not in TARGETS:
        raise SystemExit(
            f"Destino desconocido '{target}'. Usa: {', '.join(sorted(TARGETS))}"
        )
    (ROOT / "exports").mkdir(exist_ok=True)
    if target in ("docx", "all"):
        build("docx", "DominarIA2026.docx")
    if target in ("epub", "all"):
        build("epub", "DominarIA2026.epub")
    if target in ("html", "all"):
        build("html", "DominarIA2026.html", ["-s"])
    if target in ("pdf", "all"):
        engine = require_pdf_engine()
        build("pdf", "DominarIA2026.pdf", [f"--pdf-engine={engine}"])

if __name__ == "__main__":
    main()
