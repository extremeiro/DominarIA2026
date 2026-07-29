#!/usr/bin/env python3
"""create_lab.py N "Título" — crea un laboratorio (manuscrito + carpeta de recursos)."""
import sys
from common import ROOT, slug, render

def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    n = int(sys.argv[1]); titulo = sys.argv[2]
    dest = ROOT / "manuscript" / "parte-08" / f"lab-0{n}-{slug(titulo)}.md"
    if dest.exists():
        sys.exit(f"Ya existe: {dest}")
    dest.write_text(render(ROOT / "templates" / "laboratorio.md",
                           {"laboratorio: N": f"laboratorio: {n}",
                            "N. TÍTULO": f"{n}. {titulo}",
                            "TÍTULO": titulo, "lab-0N": f"lab-0{n}"}), encoding="utf-8")
    lab = ROOT / "labs" / f"lab-0{n}"
    lab.mkdir(exist_ok=True)
    (lab / "README.md").write_text(f"# Lab {n} — {titulo}\n", encoding="utf-8")
    print(f"Creado {dest.relative_to(ROOT)} (+ labs/lab-0{n}/)")

if __name__ == "__main__":
    main()
