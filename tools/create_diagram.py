#!/usr/bin/env python3
"""create_diagram.py NN YY tipo "Título" — crea un diagrama desde la plantilla del tipo.
Tipos: arquitectura | flujo | proceso | decision | ciclo-vida | comparacion
El título se usa para el nombre de fichero (slug) y para la cabecera
'%% Figura NN.YY — Título', que build_book.py y el portal usan como pie."""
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
    header = f"%% Figura {int(cap)}.{int(fig)} — {sys.argv[4]}\n"
    dest.write_text(header + src.read_text(encoding="utf-8"), encoding="utf-8")
    rel = dest.relative_to(ROOT).as_posix()
    print(f"Creado {rel} (tipo: {tipo})")
    print(f"Referencia para el manuscrito (en una línea propia): `{rel}`")

if __name__ == "__main__":
    main()
