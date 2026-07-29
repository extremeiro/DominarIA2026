# Dominar la Inteligencia Artificial en 2026
### De usuario a arquitecto de soluciones basadas en IA

Proyecto editorial tratado como producto software. **Estado: arquitectura congelada (v1.0), Fase 2 (Fundamentos) en curso.**

## Documentos normativos
1. [`PROJECT_CHARTER.md`](PROJECT_CHARTER.md) — visión, fases, backlog, criterios de calidad
2. [`docs/indice/`](docs/indice/) — Índice v1.0 (congelado): **qué** se escribe
3. [`docs/style-guide/`](docs/style-guide/) — Guía Editorial v1.0: **cómo** se escribe

## Estructura
```
docs/        índice, guía editorial, arquitectura, roadmap, backlog, changelog, convenciones
manuscript/  prólogo, parte-00…parte-10, apéndices (fuente Markdown del libro)
prompts/     biblioteca P-XX-NNN por capítulo
diagrams/    diagramas como código (Mermaid) + 6 plantillas normalizadas
labs/        recursos de los 7 laboratorios
templates/   plantillas de capítulo, laboratorio y prompt
scripts/     build.sh (Pandoc: DOCX/EPUB/HTML/PDF) · new-chapter.sh
exports/     salidas generadas (no versionadas)
website/     portal MkDocs Material (generado)
```

## Flujo de trabajo
1. `git checkout -b cap/NN-slug`
2. `./scripts/new-chapter.sh NN parte-XX "Título"` (o editar el stub existente)
3. Redactar conforme a la Guía Editorial; recursos en `prompts/`, `diagrams/`, `labs/`
4. Actualizar estado en `docs/backlog.md`
5. PR a `next` → revisión técnica y editorial → merge
6. `main` publica automáticamente (GitHub Actions: exportaciones + portal web)

## Build local
```bash
bash scripts/build.sh          # DOCX, EPUB, HTML (+PDF si hay LaTeX/tectonic)
pip install mkdocs-material pymdown-extensions && mkdocs serve   # portal web
```
