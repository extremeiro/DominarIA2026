# Dominar la Inteligencia Artificial en 2026
### De usuario a arquitecto de soluciones basadas en IA

Plataforma editorial tratada como producto software. **Arquitectura congelada (v1.0) · Repositorio v2.0 · Fase 2 (Fundamentos) en curso.**

## Documentos normativos
| Documento | Define |
|---|---|
| [`docs/indice/`](docs/indice/) — Índice v1.0 (congelado) | **Qué** se escribe |
| [`docs/style-guide/`](docs/style-guide/) — Guía Editorial v1.1 | **Cómo** se escribe |
| [`PROJECT_CHARTER.md`](PROJECT_CHARTER.md) | **Cuándo y con qué proceso** |

## Cuatro flujos de trabajo
1. **Editorial** — capítulos: backlog → investigación → redacción → revisión técnica → revisión editorial → publicado (`docs/backlog.md`)
2. **Companion** — prompts, diagramas, código, plantillas, laboratorios (`prompts/ diagrams/ labs/ templates/`)
3. **Web/Publicación** — HTML, PDF, DOCX, EPUB + portal MkDocs (`tools/build_book.py`, workflows)
4. **Calidad** — validación continua (`tools/validate_book.py`, CI en cada PR)

## Herramientas
```bash
python3 tools/create_chapter.py NN parte-XX "Título"   # nuevo capítulo + prompts/cap-NN/
python3 tools/create_lab.py N "Título"                 # nuevo laboratorio
python3 tools/create_diagram.py NN YY tipo "Título"    # diagrama desde plantilla (con pie Figura X.Y)
python3 tools/validate_book.py [--strict]              # flujo calidad (el que ejecuta la CI)
python3 tools/build_book.py [all|docx|epub|html|pdf]   # exportaciones Pandoc
python3 tools/publish.py X.Y "Resumen de la edición"  # valida, construye, anota y etiqueta
python3 -m unittest discover -s tests -v               # pruebas de las herramientas
```

**Requisitos de build:** Pandoc, mermaid-cli (`npm install -g @mermaid-js/mermaid-cli`)
para los diagramas y, para PDF, Tectonic o XeLaTeX con las fuentes DejaVu y Symbola
(iconografía). Detalle en `diagrams/README.md`; la CI los instala con
`.github/actions/entorno-build`.

La validación normal admite avisos de esqueletos durante la redacción. La
validación `--strict` convierte esos avisos en error y se utiliza para publicar.

## Automatización (GitHub Actions)
- `validate.yml` — en cada PR y push: validación editorial.
- `build.yml` — en push a `main`/`next`: validación + 4 salidas como artefactos.
- `publish.yml` — en tag `edicion-X.Y`: validación estricta, GitHub Release con las salidas y despliegue del portal (Pages).

## Estructura
```
docs/        índice, guía editorial, arquitectura, backlog, convenciones
manuscript/  prólogo, parte-00…parte-10, apéndices (fuente única Markdown)
prompts/     biblioteca P-XX-NNN por capítulo        diagrams/  diagramas como código + 6 plantillas
labs/        recursos de los 7 laboratorios          templates/ capítulo, laboratorio, prompt
exercises/   ejercicios reproducibles y soluciones de los capítulos redactados
exercises/   ejercicios reproducibles y soluciones de los capítulos redactados
tools/       herramientas del proyecto (Python)      scripts/   wrappers
exports/     salidas generadas                       website/   portal MkDocs (generado)
```

## Antes de publicar en GitHub
1. Resolver `LICENSE` (propuesta dual dentro del fichero).
2. `git config user.email` con tu correo real.
3. Activar GitHub Pages con origen "GitHub Actions".

## Práctica y rutas

Las soluciones de los capítulos 0–2 están en `exercises/cap-00/`, `exercises/cap-01/` y `exercises/cap-02/`. El ejercicio numérico se ejecuta con `python exercises/cap-01/calculo_verificado.py`; la guía del Capítulo 2 incluye instalación aislada y una medición de tokens de referencia para trabajar sin Python.

La matriz `docs/rutas/matriz-rutas.md` registra las duraciones disponibles. Los objetivos de 20, 60 y 120 horas siguen pendientes de auditoría completa.

## Práctica y rutas

Las soluciones de los capítulos 0–2 están en `exercises/cap-00/`, `exercises/cap-01/` y `exercises/cap-02/`. El ejercicio numérico se ejecuta con `python exercises/cap-01/calculo_verificado.py`; la guía del Capítulo 2 incluye instalación aislada y una medición de tokens de referencia para trabajar sin Python.

La matriz `docs/rutas/matriz-rutas.md` registra las duraciones disponibles. Los objetivos de 20, 60 y 120 horas siguen pendientes de auditoría completa.

## Sprints (Fase 2)
- **Sprint 1:** Prólogo · Cap. 0 · Cap. 1
- **Sprint 2:** Caps. 2–5
- **Sprint 3:** Parte III completa · **Sprint 4:** Parte IV · …
