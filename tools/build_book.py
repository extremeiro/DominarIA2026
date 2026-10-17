#!/usr/bin/env python3
"""build_book.py [docx|epub|html|pdf|all] — genera las salidas con Pandoc en el orden canónico.

Antes de llamar a Pandoc, el manuscrito se copia a build/manuscript/ y cada
referencia a un diagrama (`diagrams/*.mmd`) se sustituye por la figura
renderizada a PNG (ver tools/diagrams.py). Requiere mermaid-cli (mmdc).

La numeración es manual en el manuscrito ("Capítulo 02", "02.1 Tokens"), por lo
que Pandoc NO usa --number-sections.
"""
import shutil
import subprocess
import sys

from common import ROOT
import diagrams

TARGETS = {"docx", "epub", "html", "pdf", "all"}
BUILD = ROOT / "build"
META = ["--metadata", "title=Dominar la Inteligencia Artificial en 2026",
        "--metadata", "subtitle=De usuario a arquitecto de soluciones basadas en IA",
        "--metadata", "lang=es", "--toc", "--toc-depth=2"]


def sources():
    man = ROOT / "manuscript"
    files = [man / "prologo.md"]
    for p in [f"parte-{i:02d}" for i in range(11)]:
        files += sorted((man / p).glob("*.md"))
    files += sorted((man / "apendices").glob("*.md"))
    return [f for f in files if f.exists()]


def prepare_sources() -> list[str]:
    """Copia el manuscrito a build/ con los diagramas convertidos en figuras."""
    out_man = BUILD / "manuscript"
    if out_man.exists():
        shutil.rmtree(out_man)
    fig_dir = BUILD / "figures"
    srcs = sources()
    needs_diagrams = any(diagrams.references(f.read_text(encoding="utf-8")) for f in srcs)
    mmdc = diagrams.find_mmdc() if needs_diagrams else []
    prepared = []
    for f in srcs:
        dest = out_man / f.relative_to(ROOT / "manuscript")
        dest.parent.mkdir(parents=True, exist_ok=True)
        text = f.read_text(encoding="utf-8")
        dest.write_text(diagrams.expand_for_export(text, fig_dir, mmdc), encoding="utf-8")
        prepared.append(str(dest))
    return prepared


def build(srcs: list[str], out: str, extra=None):
    cmd = ["pandoc", *srcs, *META, "--resource-path", str(ROOT),
           "-o", str(ROOT / "exports" / out)] + (extra or [])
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
    engine = require_pdf_engine() if target in ("pdf", "all") else None
    (ROOT / "exports").mkdir(exist_ok=True)
    srcs = prepare_sources()
    if target in ("docx", "all"):
        build(srcs, "DominarIA2026.docx")
    if target in ("epub", "all"):
        build(srcs, "DominarIA2026.epub")
    if target in ("html", "all"):
        build(srcs, "DominarIA2026.html", ["-s", "--self-contained"])
    if target in ("pdf", "all"):
        build(srcs, "DominarIA2026.pdf", [f"--pdf-engine={engine}",
              "--lua-filter", str(ROOT / "tools" / "pandoc" / "iconos-pdf.lua"),
              "-H", str(ROOT / "tools" / "pandoc" / "pdf-header.tex"),
              "-V", "mainfont=DejaVu Serif", "-V", "monofont=DejaVu Sans Mono",
              "-V", "geometry:margin=2.5cm"])


if __name__ == "__main__":
    main()
