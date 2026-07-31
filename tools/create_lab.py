#!/usr/bin/env python3
"""create_lab.py N "Título" — crea un laboratorio (manuscrito + carpeta de recursos)."""
import sys
from common import ROOT, slug, render

def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    n = int(sys.argv[1]); titulo = sys.argv[2]
    if not 1 <= n <= 7:
        sys.exit("El laboratorio debe estar comprendido entre 1 y 7.")
    dest = ROOT / "manuscript" / "parte-08" / f"lab-0{n}-{slug(titulo)}.md"
    lab = ROOT / "labs" / f"lab-0{n}"
    readme = lab / "README.md"
    if dest.exists():
        sys.exit(f"Ya existe: {dest}")
    if readme.exists():
        sys.exit(f"Ya existe: {readme}")
    dest.write_text(render(ROOT / "templates" / "laboratorio.md",
                           {"laboratorio: N": f"laboratorio: {n}",
                            "N. TÍTULO": f"{n}. {titulo}",
                            "TÍTULO": titulo, "lab-0N": f"lab-0{n}"}), encoding="utf-8")
    lab.mkdir(exist_ok=True)
    readme.write_text(f"# Lab {n} — {titulo}\n", encoding="utf-8")
    print(f"Creado {dest.relative_to(ROOT)} (+ labs/lab-0{n}/)")

if __name__ == "__main__":
    main()
