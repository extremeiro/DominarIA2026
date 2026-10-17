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
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAN = ROOT / "manuscript"
ESTADOS = ["borrador", "revision-tecnica", "revision-editorial", "publicado"]
CIERRE = ["📝 Resumen", "✏ Ejercicios", "📚 Bibliografía", "📖 Documentación oficial"]
CHAPTER_FIELDS = {"capitulo", "titulo", "parte", "estado", "version", "acto"}
PLACEHOLDER_RE = re.compile(
    r"\bTÍTULO\b|(?:^|\|\s|:\s|→\s|-\s)…",
    re.M,
)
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
    is_chapter = "capitulo" in fm

    if is_chapter:
        missing = sorted(CHAPTER_FIELDS - set(fm))
        if missing:
            ERR.append(f"{rel}: faltan campos de frontmatter: {', '.join(missing)}")
        number = fm.get("capitulo", "")
        if number.isdigit() and not path.name.startswith(f"cap-{int(number):02d}-"):
            ERR.append(
                f"{rel}: el nombre de archivo no corresponde al capítulo {number}"
            )

    # Encabezados: máximo H3 (la guía prohíbe H4 en capítulos)
    if re.search(r"^####\s", text, re.M):
        ERR.append(f"{rel}: usa encabezados H4 (máximo permitido: H3)")

    placeholder = PLACEHOLDER_RE.search(text)
    has_placeholders = placeholder is not None
    if strict:
        if has_placeholders:
            ERR.append(
                f"{rel}: contiene placeholders ('…', 'TÍTULO') "
                f"en estado {estado}"
            )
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
        if has_placeholders and is_chapter:
            WARN.append(
                f"{rel}: esqueleto pendiente de redacción "
                f"(marcador: {placeholder.group(0)!r})"
            )
        if "## Ficha del capítulo" not in text and "capitulo" in fm:
            WARN.append(f"{rel}: borrador sin ficha de apertura")

    # Enlaces relativos rotos
    for target in re.findall(r"\]\((?!https?://|#|mailto:)([^)]+)\)", text):
        t = target.split("#")[0]
        if t and not (path.parent / t).exists() and not (ROOT / t).exists():
            WARN.append(f"{rel}: enlace relativo roto -> {target}")

    return fm

def check_labs():
    manuscripts = ROOT / "manuscript" / "parte-08"
    found = set()
    for path in sorted(manuscripts.glob("lab-*.md")):
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        fm = frontmatter(text)
        number = fm.get("laboratorio", "")
        if not number.isdigit():
            ERR.append(f"{rel}: laboratorio inválido o ausente en frontmatter")
            continue
        n = int(number)
        if n in found:
            ERR.append(f"Laboratorio {n} duplicado")
        found.add(n)
        if not path.name.startswith(f"lab-{n:02d}-"):
            ERR.append(f"{rel}: nombre de archivo incoherente con laboratorio {n}")
        resource = ROOT / "labs" / f"lab-{n:02d}" / "README.md"
        if not resource.exists():
            ERR.append(f"{rel}: faltan recursos en labs/lab-{n:02d}/")
        placeholder = PLACEHOLDER_RE.search(text)
        if placeholder:
            WARN.append(
                f"{rel}: esqueleto de laboratorio pendiente de redacción "
                f"(marcador: {placeholder.group(0)!r})"
            )
    missing = sorted(set(range(1, 8)) - found)
    if missing:
        ERR.append(f"Laboratorios ausentes del manuscrito: {missing}")


def main():
    strict_cli = "--strict" in sys.argv
    caps = {}
    states = Counter()
    for md in sorted(MAN.rglob("*.md")):
        fm = check_chapter(md)
        if fm and fm.get("capitulo", "").isdigit():
            n = int(fm["capitulo"])
            if n in caps:
                ERR.append(f"Capítulo {n} duplicado: {caps[n].name} y {md.name}")
            caps[n] = md
            states[fm["estado"]] += 1

    faltan = sorted(set(range(0, 32)) - set(caps))
    if faltan:
        ERR.append(f"Capítulos ausentes del manuscrito: {faltan}")

    check_labs()

    # Diagramas: todo .mmd debe seguir la nomenclatura (salvo plantillas)
    for mmd in (ROOT / "diagrams").glob("*.mmd"):
        if not re.match(r"cap-\d{2}-fig-\d{2}-[a-z0-9-]+\.mmd$", mmd.name):
            WARN.append(f"diagrams/{mmd.name}: no sigue la nomenclatura cap-XX-fig-YY-slug.mmd")
        # Pie de figura obligatorio: lo usan los exportables y el portal
        first = mmd.read_text(encoding="utf-8").lstrip().splitlines()[:1]
        if not first or not re.match(r"%%\s*Figura\s+[\d.]+\s*[—–-]\s*\S", first[0]):
            ERR.append(f"diagrams/{mmd.name}: falta la cabecera '%% Figura X.Y — Título' (pie de figura)")

    state_summary = " · ".join(
        f"{state}={states.get(state, 0)}" for state in ESTADOS
    )
    print(
        f"Validación: {len(caps)}/32 capítulos registrados "
        f"({state_summary}) · {len(ERR)} errores · {len(WARN)} avisos"
    )
    for e in ERR:
        print(f"  [ERROR] {e}")
    for w in WARN:
        print(f"  [AVISO] {w}")
    sys.exit(1 if ERR or (strict_cli and WARN) else 0)


if __name__ == "__main__":
    main()
