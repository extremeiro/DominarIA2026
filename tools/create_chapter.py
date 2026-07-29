#!/usr/bin/env python3
"""create_chapter.py NN parte-XX "Título" — crea un capítulo desde la plantilla."""
import sys
from common import ROOT, slug, render

def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    n = f"{int(sys.argv[1]):02d}"; parte = sys.argv[2]; titulo = sys.argv[3]
    dest = ROOT / "manuscript" / parte / f"cap-{n}-{slug(titulo)}.md"
    if dest.exists():
        sys.exit(f"Ya existe: {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(render(ROOT / "templates" / "capitulo.md",
                           {"XX": n, "TÍTULO": titulo}), encoding="utf-8")
    (ROOT / "prompts" / f"cap-{n}").mkdir(exist_ok=True)
    print(f"Creado {dest.relative_to(ROOT)} (+ prompts/cap-{n}/)")

if __name__ == "__main__":
    main()
