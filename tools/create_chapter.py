#!/usr/bin/env python3
"""create_chapter.py NN parte-XX "Título" — crea un capítulo desde la plantilla."""
import sys
import re
from common import ROOT, slug, render

PARTS = {
    range(0, 1): ("parte-00", "Parte 0. Cómo utilizar este libro", "Comprender"),
    range(1, 4): ("parte-01", "Parte I. Comprender la IA", "Comprender"),
    range(4, 6): ("parte-02", "Parte II. Prompt Engineering", "Comprender"),
    range(6, 16): ("parte-03", "Parte III. Modelo de Competencias", "Trabajar"),
    range(16, 19): ("parte-04", "Parte IV. Construyendo tu Sistema Personal de IA", "Organizar"),
    range(19, 26): ("parte-05", "Parte V. IA aplicada", "Aplicar"),
    range(26, 27): ("parte-06", "Parte VI. IA Empresarial", "Aplicar"),
    range(27, 28): ("parte-07", "Parte VII. Patrones de Trabajo con IA", "Aplicar"),
    range(28, 31): ("parte-09", "Parte IX. Riesgos y Gobernanza", "Gobernar"),
    range(31, 32): ("parte-10", "Parte X. El futuro", "Gobernar"),
}

def chapter_metadata(number: int) -> tuple[str, str, str]:
    for numbers, metadata in PARTS.items():
        if number in numbers:
            return metadata
    raise ValueError("El capítulo debe estar comprendido entre 0 y 31.")


def chapter_sections(number: int) -> str:
    """Extrae secciones y subtemas del índice, sin duplicar su definición."""
    index = ROOT / "docs" / "indice" / "Dominar_la_IA_2026_Indice_v1.0.md"
    lines = []
    in_section = False
    for line in index.read_text(encoding="utf-8").splitlines():
        section = re.match(rf"^{number}\.(\d+) (.+)$", line)
        if section:
            lines.extend([f"## {number:02d}.{section[1]} {section[2]}", "", "…", ""])
            in_section = True
        elif in_section and line.startswith("- "):
            lines.extend([line, ""])
        elif line.strip():
            in_section = False
    if not lines:
        raise ValueError(f"No hay secciones para el capítulo {number} en el índice.")
    return "\n".join(lines).rstrip()


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    number = int(sys.argv[1])
    n = f"{number:02d}"
    parte, parte_titulo, acto = chapter_metadata(number)
    requested_part = sys.argv[2]
    if requested_part != parte:
        sys.exit(
            f"Parte incorrecta para el capítulo {n}: usa '{parte}', no "
            f"'{requested_part}'."
        )
    titulo = sys.argv[3]
    dest = ROOT / "manuscript" / parte / f"cap-{n}-{slug(titulo)}.md"
    if dest.exists():
        sys.exit(f"Ya existe: {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(render(ROOT / "templates" / "capitulo.md",
                           {"XX": n, "TÍTULO": titulo,
                            "SECCIONES_DEL_INDICE": chapter_sections(number),
                            "Parte X. NOMBRE": parte_titulo,
                            '"Comprender"': f'"{acto}"'}), encoding="utf-8")
    (ROOT / "prompts" / f"cap-{n}").mkdir(exist_ok=True)
    print(f"Creado {dest.relative_to(ROOT)} (+ prompts/cap-{n}/)")

if __name__ == "__main__":
    main()
