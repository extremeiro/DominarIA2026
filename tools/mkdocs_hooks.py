"""mkdocs_hooks.py — Hooks del portal MkDocs (declarados en mkdocs.yml).

Sustituye cada referencia `diagrams/*.mmd` del manuscrito por un bloque
```mermaid que Material for MkDocs dibuja en el navegador. Así el portal y los
exportables comparten la misma fuente de diagramas (ver tools/diagrams.py).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import diagrams  # noqa: E402


def on_page_markdown(markdown, page, config, files):
    return diagrams.expand_for_web(markdown)
