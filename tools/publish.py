#!/usr/bin/env python3
"""publish.py X.Y — publica una edición: valida (strict), construye, anota RELEASE_NOTES y etiqueta.
El push del tag dispara .github/workflows/publish.yml (release + portal web)."""
import datetime
import subprocess
import sys
from common import ROOT

def run(*cmd):
    subprocess.run(list(cmd), check=True, cwd=ROOT)

def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    ed = sys.argv[1]
    run(sys.executable, "tools/validate_book.py", "--strict")
    run(sys.executable, "tools/build_book.py", "all")
    notes = ROOT / "RELEASE_NOTES.md"
    entry = f"\n## Edición {ed} — {datetime.date.today().isoformat()}\n- (completar: resumen de cambios desde CHANGELOG.md)\n"
    notes.write_text(notes.read_text(encoding="utf-8") + entry, encoding="utf-8")
    run("git", "add", "RELEASE_NOTES.md")
    run("git", "commit", "-m", f"release: edición {ed}")
    run("git", "tag", "-a", f"edicion-{ed}", "-m", f"Edición {ed}")
    print(f"Etiquetada edicion-{ed}. Ejecuta: git push origin main --tags")

if __name__ == "__main__":
    main()
