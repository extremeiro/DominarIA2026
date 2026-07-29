# Guía de contribución

## Flujo de trabajo
1. Toma un ID del backlog (`docs/backlog.md`) y crea rama: `cap/NN-slug` (o `lab/0N-slug`, `docs/…`).
2. Genera el esqueleto con las herramientas: `python3 tools/create_chapter.py NN parte-XX "Título"` (o `create_lab.py`, `create_diagram.py`).
3. Redacta conforme a la **Guía Editorial** (`docs/style-guide/`) — resumen operativo en `STYLE_GUIDE.md`.
4. Ejecuta `python3 tools/validate_book.py` en local antes de abrir el PR.
5. PR contra `next`. La CI ejecuta la validación; el merge requiere revisión técnica y editorial.
6. Actualiza el estado en `docs/backlog.md` y el frontmatter `estado` del capítulo en el mismo PR.

## Commits
`cap-NN: descripción` · `lab-0N: …` · `docs: …` · `tools: …` · `build: …` · `release: …`

## Definition of Done
La de `PROJECT_CHARTER.md` §9. Sin excepciones: si un criterio no aplica, se justifica en el PR.
