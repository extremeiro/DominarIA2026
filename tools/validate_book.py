#!/usr/bin/env python3
"""validate_book.py — Flujo Calidad: validación continua del proyecto editorial.

Niveles de exigencia según el estado del capítulo (frontmatter `estado`):
  - borrador:            solo comprobaciones estructurales básicas
  - revision-tecnica+:   exigencia completa (sin placeholders, ficha, cierre,
                         recursos existentes, profundidad de encabezados...)

Uso:  python3 tools/validate_book.py [--strict]
      --strict trata también los avisos como error (para CI de publicación).
Código de salida: 0 = OK, 1 = errores.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAN = ROOT / "manuscript"
ESTADOS = ["borrador", "revision-tecnica", "revision-editorial", "publicado"]
CIERRE = ["📝 Resumen", "✏ Ejercicios", "📚 Bibliografía", "📖 Documentación oficial"]
ERR, WARN = [], []


def frontmatter(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    fm = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fm[k.strip()] = v.split("#")[0].strip().strip('"')
    return fm


def check_chapter(path: Path):
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    fm = frontmatter(text)

    estado = fm.get("estado", "")
    if estado not in ESTADOS:
        ERR.append(f"{rel}: estado inválido o ausente ('{estado}')")
        return None
    strict = estado != "borrador"

    # Encabezados: máximo H3 (la guía prohíbe H4 en capítulos)
    if re.search(r"^####\s", text, re.M):
        ERR.append(f"{rel}: usa encabezados H4 (máximo permitido: H3)")

    if strict:
        if "…" in text or "TÍTULO" in text or re.search(r"\bXX\b", text):
            ERR.append(f"{rel}: contiene placeholders ('…', 'TÍTULO', 'XX') en estado {estado}")
        if "## Ficha del capítulo" not in text and "capitulo" in fm:
            ERR.append(f"{rel}: falta la ficha de apertura")
        for s in CIERRE:
            if s not in text:
                ERR.append(f"{rel}: falta la sección de cierre '{s}'")
        # Enlaces acortados prohibidos
        if re.search(r"https?://(bit\.ly|tinyurl|goo\.gl|t\.co)/", text):
            ERR.append(f"{rel}: contiene enlaces acortados (prohibidos por la guía)")
        # Prompts citados deben existir en el companion
        for pid in set(re.findall(r"\bP-(\d{2})-(\d{3})\b", text)):
            cap, seq = pid
            if not list((ROOT / "prompts" / f"cap-{cap}").glob(f"P-{cap}-{seq}-*.md")):
                ERR.append(f"{rel}: prompt P-{cap}-{seq} citado pero ausente en prompts/cap-{cap}/")
        # Figuras citadas deben existir como diagrama o imagen
        for cap, fig in set(re.findall(r"\bcap-(\d{2})-fig-(\d{2})\b", text)):
            mm = list((ROOT / "diagrams").glob(f"cap-{cap}-fig-{fig}-*.mmd"))
            im = list((ROOT / "images").glob(f"cap-{cap}-fig-{fig}*")) if (ROOT / "images").exists() else []
            if not mm and not im:
                ERR.append(f"{rel}: figura cap-{cap}-fig-{fig} citada pero sin fuente en diagrams/ o images/")
    else:
        if "## Ficha del capítulo" not in text and "capitulo" in fm:
            WARN.append(f"{rel}: borrador sin ficha de apertura")

    # Enlaces relativos rotos
    for target in re.findall(r"\]\((?!https?://|#|mailto:)([^)]+)\)", text):
        t = target.split("#")[0]
        if t and not (path.parent / t).exists() and not (ROOT / t).exists():
            WARN.append(f"{rel}: enlace relativo roto -> {target}")

    return fm


def main():
    strict_cli = "--strict" in sys.argv
    caps = {}
    for md in sorted(MAN.rglob("*.md")):
        fm = check_chapter(md)
        if fm and fm.get("capitulo", "").isdigit():
            n = int(fm["capitulo"])
            if n in caps:
                ERR.append(f"Capítulo {n} duplicado: {caps[n].name} y {md.name}")
            caps[n] = md

    faltan = sorted(set(range(0, 32)) - set(caps))
    if faltan:
        ERR.append(f"Capítulos ausentes del manuscrito: {faltan}")

    # Diagramas: todo .mmd debe seguir la nomenclatura (salvo plantillas)
    for mmd in (ROOT / "diagrams").glob("*.mmd"):
        if not re.match(r"cap-\d{2}-fig-\d{2}-[a-z0-9-]+\.mmd$", mmd.name):
            WARN.append(f"diagrams/{mmd.name}: no sigue la nomenclatura cap-XX-fig-YY-slug.mmd")

    print(f"Validación: {len(caps)}/32 capítulos · {len(ERR)} errores · {len(WARN)} avisos")
    for e in ERR:
        print(f"  [ERROR] {e}")
    for w in WARN:
        print(f"  [AVISO] {w}")
    sys.exit(1 if ERR or (strict_cli and WARN) else 0)


if __name__ == "__main__":
    main()
