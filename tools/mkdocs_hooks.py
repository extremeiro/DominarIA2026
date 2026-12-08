"""mkdocs_hooks.py — Hooks del portal MkDocs (declarados en mkdocs.yml).

Sustituye cada referencia `diagrams/*.mmd` del manuscrito por un bloque
```mermaid que Material for MkDocs dibuja en el navegador. Así el portal y los
exportables comparten la misma fuente de diagramas (ver tools/diagrams.py).

También reescribe los enlaces relativos que salen de `manuscript/` (soluciones,
plantillas y demás recursos del companion) para que apunten al fichero en el
repositorio (`repo_url` de mkdocs.yml), ya que el portal solo publica el
manuscrito.
"""
import posixpath
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import diagrams  # noqa: E402

# Enlaces Markdown con destino relativo: ](ruta) o ](ruta#ancla)
LINK_RE = re.compile(r"\]\((?!https?://|mailto:|#)([^)\s]+)\)")


def companion_links(markdown, page_src_uri, repo_url, branch="next"):
    """Convierte enlaces que salen de manuscript/ en URL del repositorio."""
    if not repo_url:
        return markdown
    base = repo_url.rstrip("/") + f"/blob/{branch}/"
    page_dir = posixpath.dirname("manuscript/" + page_src_uri)

    def repl(m):
        target = m.group(1)
        path, _, anchor = target.partition("#")
        resolved = posixpath.normpath(posixpath.join(page_dir, path))
        if resolved.startswith("manuscript/") or resolved.startswith(".."):
            return m.group(0)
        url = base + resolved + (f"#{anchor}" if anchor else "")
        return f"]({url})"

    return LINK_RE.sub(repl, markdown)


def on_page_markdown(markdown, page, config, files):
    markdown = diagrams.expand_for_web(markdown)
    return companion_links(markdown, page.file.src_uri, config.get("repo_url"))
