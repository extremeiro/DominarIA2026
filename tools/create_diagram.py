#!/usr/bin/env python3
"""create_diagram.py NN YY tipo "slug" — crea un diagrama desde la plantilla del tipo.
Tipos: arquitectura | flujo | proceso | decision | ciclo-vida | comparacion"""
import shutil
import sys
from common import ROOT, slug

def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    cap = f"{int(sys.argv[1]):02d}"; fig = f"{int(sys.argv[2]):02d}"
    tipo = sys.argv[3]
    src = ROOT / "diagrams" / "plantillas" / f"{tipo}.mmd"
    if not src.exists():
        sys.exit(f"Tipo desconocido '{tipo}'. Ver diagrams/plantillas/")
    dest = ROOT / "diagrams" / f"cap-{cap}-fig-{fig}-{slug(sys.argv[4])}.mmd"
    if dest.exists():
        sys.exit(f"Ya existe: {dest}")
    shutil.copy(src, dest)
    print(f"Creado {dest.relative_to(ROOT)} (tipo: {tipo})")

if __name__ == "__main__":
    main()
