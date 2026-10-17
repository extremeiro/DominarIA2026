"""diagrams.py — Diagramas como código (Mermaid) para el pipeline editorial.

Convención del manuscrito: un diagrama se referencia con una línea que contiene
solo la ruta entre comillas invertidas, p. ej.

    `diagrams/cap-02-fig-01-pipeline-llm.mmd`

La primera línea del .mmd aporta el pie de figura:

    %% Figura 2.1 — Pipeline interno de inferencia en un LLM

- Exportables (DOCX/EPUB/HTML/PDF): build_book.py renderiza cada .mmd a PNG con
  mermaid-cli (mmdc) y sustituye la referencia por una figura con pie.
- Portal MkDocs: hooks/mermaid_inline.py sustituye la referencia por un bloque
  ```mermaid que Material dibuja en el navegador.
"""
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

from common import ROOT

STYLE = ROOT / "diagrams" / "estilo" / "mermaid.json"  # tema común (Guía Editorial §6)
REF_RE = re.compile(r"^[ \t]*`(diagrams/[\w./-]+\.mmd)`[ \t]*$", re.M)
CAPTION_RE = re.compile(r"^%%\s*(Figura\s+[\d.]+\s*[—–-].+?)\s*$")


def references(text: str) -> list[str]:
    """Rutas .mmd referenciadas en un texto Markdown, en orden de aparición."""
    return REF_RE.findall(text)


def caption(mmd: Path) -> str:
    """Pie de figura tomado de la primera línea '%% Figura X.Y — Título'."""
    for line in mmd.read_text(encoding="utf-8").splitlines():
        m = CAPTION_RE.match(line.strip())
        if m:
            return m.group(1)
        if line.strip() and not line.lstrip().startswith("%%"):
            break
    return mmd.stem


def mermaid_source(mmd: Path) -> str:
    """Código Mermaid sin las líneas de comentario de cabecera."""
    lines = mmd.read_text(encoding="utf-8").splitlines()
    return "\n".join(l for l in lines if not l.lstrip().startswith("%%")).strip()


def find_mmdc() -> list[str]:
    """Comando de mermaid-cli. Respeta la variable MMDC si está definida."""
    custom = os.environ.get("MMDC")
    if custom:
        return custom.split()
    exe = shutil.which("mmdc") or shutil.which("mmdc.cmd")
    if not exe:
        raise SystemExit(
            "ERROR: no se pueden renderizar los diagramas: instala mermaid-cli "
            "(npm install -g @mermaid-js/mermaid-cli) o define la variable MMDC."
        )
    return [exe]


def render_png(mmd: Path, out_dir: Path, mmdc: list[str]) -> Path:
    """Renderiza un .mmd a PNG (caché por fecha de modificación)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    png = out_dir / f"{mmd.stem}.png"
    newest = max(mmd.stat().st_mtime, STYLE.stat().st_mtime if STYLE.exists() else 0)
    if png.exists() and png.stat().st_mtime >= newest:
        return png
    # -w amplio para que mmdc no reduzca el diagrama; -s 2 para impresión
    cmd = [*mmdc, "-i", str(mmd), "-o", str(png),
           "-b", "white", "-s", "2", "-w", "1600"]
    if STYLE.exists():
        cmd += ["-c", str(STYLE)]
    puppeteer_cfg = os.environ.get("MMDC_PUPPETEER_CONFIG")
    if puppeteer_cfg:
        cmd += ["-p", puppeteer_cfg]
    subprocess.run(cmd, check=True)
    print(f"OK figura {png.relative_to(ROOT)}")
    return png


def png_size(png: Path) -> tuple[int, int]:
    """Ancho y alto de un PNG leyendo la cabecera IHDR (sin dependencias)."""
    with png.open("rb") as fh:
        head = fh.read(24)
    return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")


def size_attr(png: Path) -> str:
    """Tamaño de la figura en la página: las verticales se limitan por altura
    (Word y LaTeX solo reducen por anchura y las cortarían al pie de página)."""
    w, h = png_size(png)
    return "{height=17cm}" if h > w * 1.1 else "{width=100%}"


def expand_for_export(text: str, out_dir: Path, mmdc: list[str]) -> str:
    """Sustituye cada referencia .mmd por una figura Markdown con pie."""
    def repl(m: re.Match) -> str:
        mmd = ROOT / m.group(1)
        if not mmd.exists():
            raise SystemExit(f"ERROR: diagrama referenciado inexistente: {m.group(1)}")
        png = render_png(mmd, out_dir, mmdc)
        return f"![{caption(mmd)}]({png.as_posix()}){size_attr(png)}"
    return REF_RE.sub(repl, text)


def expand_for_web(text: str, root: Path = ROOT) -> str:
    """Sustituye cada referencia .mmd por un bloque ```mermaid (portal MkDocs)."""
    def repl(m: re.Match) -> str:
        mmd = root / m.group(1)
        if not mmd.exists():
            return m.group(0)
        style = root / "diagrams" / "estilo" / "mermaid.json"
        front = ""
        if style.exists():
            cfg = json.dumps(json.loads(style.read_text(encoding="utf-8")), ensure_ascii=False)
            front = f"---\nconfig: {cfg}\n---\n"
        return (f"```mermaid\n{front}{mermaid_source(mmd)}\n```\n\n"
                f"*{caption(mmd)}*")
    return REF_RE.sub(repl, text)
