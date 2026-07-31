#!/usr/bin/env python3
"""publish.py X.Y "Resumen" — valida, construye, anota RELEASE_NOTES y etiqueta.
El push del tag dispara .github/workflows/publish.yml (release + portal web)."""
import datetime
import re
import subprocess
import sys
from common import ROOT

VERSION_RE = re.compile(r"^[1-9]\d*\.\d+(?:\.\d+)?$")

def output(*cmd) -> str:
    return subprocess.run(
        list(cmd), check=True, cwd=ROOT, text=True, capture_output=True
    ).stdout.strip()

def run(*cmd):
    subprocess.run(list(cmd), check=True, cwd=ROOT)

def validate_version(version: str) -> None:
    if not VERSION_RE.fullmatch(version):
        raise SystemExit("Versión inválida. Usa X.Y o X.Y.Z; por ejemplo, 1.0.")

def ensure_release_context(version: str) -> None:
    branch = output("git", "branch", "--show-current")
    if branch != "main":
        raise SystemExit(
            f"Publicación cancelada: la rama actual es '{branch}', no 'main'."
        )
    if output("git", "status", "--porcelain"):
        raise SystemExit(
            "Publicación cancelada: el árbol de trabajo o el índice Git no están limpios."
        )
    tag = f"edicion-{version}"
    if output("git", "tag", "--list", tag):
        raise SystemExit(f"Publicación cancelada: ya existe la etiqueta {tag}.")

def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    ed, summary = sys.argv[1], sys.argv[2].strip()
    if not summary:
        raise SystemExit("El resumen de la edición no puede estar vacío.")
    validate_version(ed)
    ensure_release_context(ed)
    run(sys.executable, "tools/validate_book.py", "--strict")
    run(sys.executable, "tools/build_book.py", "all")
    notes = ROOT / "RELEASE_NOTES.md"
    entry = (
        f"\n## Edición {ed} — {datetime.date.today().isoformat()}\n"
        f"- {summary}\n"
    )
    notes.write_text(notes.read_text(encoding="utf-8") + entry, encoding="utf-8")
    run("git", "commit", "--only", "RELEASE_NOTES.md",
        "-m", f"release: edición {ed}")
    run("git", "tag", "-a", f"edicion-{ed}", "-m", f"Edición {ed}")
    print(f"Etiquetada edicion-{ed}. Ejecuta: git push origin main --tags")

if __name__ == "__main__":
    main()
