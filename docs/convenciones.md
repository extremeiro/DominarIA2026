# Convenciones de nomenclatura

| Elemento | Patrón | Ejemplo |
|---|---|---|
| Capítulo | `manuscript/parte-XX/cap-NN-slug.md` | `parte-03/cap-08-disenar-el-contexto.md` |
| Laboratorio (manuscrito) | `manuscript/parte-08/lab-0N-slug.md` | `lab-03-analista-soc.md` |
| Laboratorio (recursos) | `labs/lab-0N/` | `labs/lab-03/` |
| Prompt | `prompts/cap-XX/P-XX-NNN-slug.md` | `prompts/cap-04/P-04-001-rol-basico.md` |
| Diagrama | `diagrams/cap-XX-fig-YY-slug.mmd` | `cap-02-fig-01-tokens.mmd` |
| Captura | `images/cap-XX-fig-YY.png` | `cap-25-fig-03.png` |
| Slug | ascii, minúsculas, guiones, ≤40 caracteres | — |

Ramas: `main` (edición publicada) · `next` (próxima edición) · `cap/NN-slug` (desarrollo de capítulo).
Commits: `cap-NN: descripción` · `lab-0N: …` · `docs: …` · `build: …`
