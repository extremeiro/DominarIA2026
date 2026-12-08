---
capitulo: 00
titulo: "Cómo sacar el máximo partido a esta guía"
parte: "Parte 0. Cómo utilizar este libro"
estado: revision-tecnica # borrador | revision-tecnica | revision-editorial | publicado
version: 1.2
acto: "Comprender"        # Comprender | Trabajar | Organizar | Aplicar | Gobernar
---

# Capítulo 00. Cómo sacar el máximo partido a esta guía

El Prólogo ha planteado la transformación de usuario a arquitecto de soluciones basadas en IA. Este capítulo convierte esa propuesta en un plan de lectura y te ayuda a preparar los recursos de práctica.

## Ficha del capítulo

| Campo | Contenido |
|---|---|
| 🎯 Objetivos | 1. Identificar el perfil de lector que mejor describe tu punto de partida. 2. Elegir una ruta de lectura acorde a tu tiempo disponible y tus objetivos. 3. Reconocer la iconografía, la ficha de capítulo y el formato de *prompts* que se repiten en toda la obra. 4. Configurar el repositorio companion para disponer de prompts, plantillas y laboratorios desde el Capítulo 1. |
| ⏱ Duración estimada | 0,5 h lectura + 0,5 h práctica (acceder al repositorio y elegir ruta) |
| 📊 Nivel | Básico |
| 📋 Requisitos previos | Ninguno más allá de haber leído el Prólogo |
| 🧭 Competencias desarrolladas | Ninguna todavía: este capítulo sitúa el mapa de competencias (`Comprender → Comunicarse → Organizar contexto → Automatizar → Especializar → Gobernar`) que empieza a recorrerse en el Capítulo 1 |
| 🛠 Herramientas utilizadas | Navegador y editor de texto; Git y cuenta de GitHub opcionales |
| 📦 Recursos descargables | Estructura inicial del companion · `templates/` · [Soluciones](../../exercises/cap-00/soluciones.md) · [Matriz de rutas](../../docs/rutas/matriz-rutas.md) |

---

## 00.1 Público objetivo

Este libro no está escrito para un único tipo de lector. Comparte un solo hilo narrativo, pero seis perfiles distintos pueden recorrerlo con expectativas legítimamente diferentes:

| Perfil | Qué busca en el libro |
|---|---|
| Principiante | Una ruta que no presuponga conocimientos técnicos y construya cada concepto sobre el anterior |
| Usuario avanzado de IA | Convertir prácticas intuitivas (prompts sueltos, atajos aprendidos por ensayo y error) en métodos reproducibles |
| Profesional técnico / desarrollador | Modelos para integrar IA con datos, herramientas, *workflows* y controles |
| Arquitecto de soluciones | Criterios de diseño, patrones reutilizables y matrices de decisión aplicables a sistemas completos |
| Docente / formador | Itinerarios, plantillas y ejercicios que pueda adaptar a su propio programa |
| Responsable de adopción en una empresa | Criterios para evaluar oportunidades, gestionar el cambio y gobernar el uso de IA en una organización |

No necesitas identificarte con uno solo de estos perfiles de forma permanente: es habitual empezar como usuario avanzado y terminar el libro pensando como arquitecto. Lo que sí conviene es reconocer tu punto de partida *ahora*, porque de él depende la ruta que elijas en la sección siguiente.

## 00.2 Rutas de aprendizaje

El libro está diseñado para recorrerse completo, pero también para recorrerse por partes sin perder coherencia. Cada ruta agrupa los capítulos necesarios para un objetivo concreto, respetando siempre el orden del hilo narrativo (Parte 0 y Parte I son la base común de todas ellas).

| Ruta | Duración aproximada | Perfil orientativo | Capítulos incluidos |
|---|---|---|---|
| Rápida | 20 h provisionales | Quiere resultados inmediatos con una base sólida | 0, 1–5, 8, 10, 12 + 1 laboratorio |
| Profesional | 60 h provisionales | Usa IA de forma habitual en su trabajo | 0–18, una especialización de la Parte V, 27, 28 + 2 laboratorios |
| Experto | 120 h provisionales | Quiere dominar la obra completa | Capítulos 0–31 (los 32 capítulos de la obra) + los 7 laboratorios |
| Empresa | Según necesidad | Evalúa o dirige la adopción de IA en su organización | 0–5, 8, 11–15, 26, 28–30 |
| Ciberseguridad | Según necesidad | Trabaja en un SOC o en seguridad de la información | 0–15, 25, 27, 28–30 + Laboratorio 3 |
| Desarrollo | Según necesidad | Se dedica al desarrollo de software | 0–18, 20, 27 + Laboratorios 2 y 7 |

📘 **Concepto — ruta no es lo mismo que orden de lectura.** Una ruta es un subconjunto recomendado de capítulos, no una secuencia distinta a la del libro: dentro de cada ruta, los capítulos se leen en el mismo orden en que aparecen en el índice. Saltarte capítulos de una ruta que no es la tuya no te deja "por detrás"; te deja con la profundidad que tú mismo has decidido necesitar.

**Figura 0.1** muestra este mismo criterio como árbol de decisión. Este diagrama muestra cómo el tiempo disponible y el objetivo profesional determinan la ruta recomendada.

`diagrams/cap-00-fig-01-rutas-de-aprendizaje.mmd`

Las duraciones son estimaciones de planificación, no tiempos de aprendizaje comprobados. La [matriz rutas × capítulos](../../docs/rutas/matriz-rutas.md) registra los tiempos disponibles y los que faltan. Hasta completar los capítulos y laboratorios no se puede confirmar que sus sumas cuadren con 20, 60 y 120 horas. Elige los laboratorios comprobando sus requisitos; una ruta breve no garantiza cubrir los de cualquier laboratorio.

## 00.3 Requisitos previos

No necesitas experiencia previa en programación, matemáticas ni aprendizaje automático para seguir la ruta principal del libro. Sí conviene que llegues con tres cosas:

- Acceso a al menos una herramienta de IA generativa basada en modelos de lenguaje (asistente de chat, asistente de código o equivalente), aunque sea en su versión gratuita.
- Disposición para practicar: el libro asume que ejecutarás ejemplos, no solo que los leerás.
- Un navegador y capacidad para abrir un archivo de texto. Los ficheros Markdown (`.md`) son texto con marcas sencillas: `#` introduce un título y un guion inicia una lista. GitHub los presenta con formato; también puedes leerlos con un editor sin instalar herramientas especiales. El apartado 00.5 ofrece una descarga sin Git.

Algunos capítulos —especialmente en las Partes V, VII y IX— incluyen conceptos técnicos, configuraciones o código. Se introducen con el contexto necesario en el propio capítulo; no se exige haberlos estudiado antes por otra vía.

💡 **Consejo — Formación complementaria gratuita.** Si quieres reforzar los fundamentos en paralelo a la Parte I, varios fabricantes ofrecen itinerarios introductorios sin coste. El *Machine Learning Crash Course* de Google no presupone conocimientos previos de aprendizaje automático e incluye un módulo sobre modelos de lenguaje. La ruta *AI concepts for developers and technology professionals* de Microsoft Learn recorre IA generativa, agentes y RAG. Cisco Networking Academy ofrece *Introduction to Modern AI*, un curso inicial orientado al uso práctico de asistentes. Son opcionales: el libro no exige completarlos, y sus contenidos y nombres cambian con más frecuencia que los principios que estudiarás aquí.

## 00.4 Convenciones utilizadas

El libro utiliza un conjunto fijo de convenciones para que la lectura sea predecible capítulo tras capítulo, aunque cambien los temas.

**Ficha de capítulo.** Todos los capítulos abren con una tabla de ficha (objetivos, duración, nivel, requisitos previos, competencias desarrolladas, herramientas, recursos descargables) y cierran siempre con el mismo bloque, en este orden: resumen, errores frecuentes, buenas prácticas, ejercicios, laboratorio relacionado (si aplica), bibliografía y documentación oficial. Puedes usar el cierre como repaso rápido sin releer el capítulo entero.

**Iconografía.** Un icono identifica siempre el mismo tipo de contenido, nunca texto corrido:

| Icono | Significado |
|---|---|
| 📘 | Concepto |
| 💡 | Consejo |
| ⚠ | Error frecuente o advertencia |
| 🔍 | Caso real |
| 🧪 | Laboratorio |
| 📖 | Referencia oficial |
| 📝 | Resumen |
| 🎯 | Objetivo |
| 🔗 | Recurso externo o del repositorio companion |

**Prompts.** Todo *prompt* que aparece en el libro tiene un identificador único `P-XX-NNN` (capítulo + secuencia) y existe también, completo y ejecutable, en `prompts/cap-XX/` del repositorio companion. El bloque de código del libro muestra el prompt precedido del contexto (qué se busca) y seguido del resultado comentado; el repositorio conserva la versión reutilizable.

**Términos en inglés.** Palabras ya asentadas en el uso profesional (*prompt*, *token*, *workflow*, *embedding*…) se mantienen en inglés y en cursiva solo la primera vez que aparecen en cada capítulo, momento en el que se definen o se remite al Apéndice A (Glosario).

**Referencias cruzadas.** Cuando un tema ya se trató o se desarrollará más adelante, el texto lo indica explícitamente ("ver Capítulo 13") en vez de repetir el contenido.

**Fuentes.** Cada capítulo separa dos tipos de referencia. La **bibliografía** (📚) recoge artículos, libros y estándares en formato autor–año. La **documentación oficial** (📖) recoge documentación de productos, especificaciones y cursos de fabricantes, con la fecha en que se consultaron: estas páginas cambian de nombre o se retiran con frecuencia, y la fecha te permite saber qué versión se revisó. Las afirmaciones sobre seguridad, permisos, licencias o capacidades de un producto se contrastan con organismos de normalización (NIST, ISO, ENISA, la Unión Europea) o con la documentación del propio fabricante, no con resúmenes de terceros. Los artículos de arXiv pueden ser prepublicaciones sin revisión por pares; el texto lo indica cuando una conclusión depende de ellos.

## 00.5 Repositorio companion: prompts, plantillas y recursos descargables

El repositorio que acompaña al libro no es un anexo de descargas: es la mitad operativa de la obra. Su objetivo para la edición 1.0 es reunir más de 500 prompts, más de 100 plantillas, el código y los ficheros de partida de los 7 laboratorios, las fuentes de todos los diagramas y guías rápidas que puedan actualizarse entre ediciones. Durante el desarrollo de la obra, estos recursos se incorporan capítulo a capítulo y su estado puede consultarse en `docs/backlog.md`.

```text
prompts/     biblioteca P-XX-NNN por capítulo
templates/   plantillas de capítulo, laboratorio y prompt
labs/        recursos de los 7 laboratorios
diagrams/    diagramas como código (Mermaid) + plantillas por tipo
```

**Inicio sin Git.** Abre <https://github.com/extremeiro/DominarIA2026>. Puedes leer los ficheros directamente en el navegador. Para conservar una copia, utiliza la opción de descarga ZIP del repositorio y descomprímela. Localiza `README.md`, `prompts/cap-01/README.md` y `exercises/`. No necesitas una cuenta para consultar o descargar un repositorio público.

**Inicio con Git, opcional.** Si ya tienes Git instalado, abre una terminal en la carpeta donde quieras guardar la copia:

```console
git clone https://github.com/extremeiro/DominarIA2026.git
cd DominarIA2026
git status
```

El primer comando crea la copia local; el segundo entra en ella; el tercero comprueba su estado. Un *fork* crea otra copia en tu cuenta de GitHub y resulta útil si quieres mantener una variante propia, pero no es necesario para comenzar. El Capítulo 16 desarrolla el versionado y la actualización sin perder tus cambios.

Abre `prompts/cap-01/README.md` antes de empezar el Capítulo 1 y guarda tus anotaciones aparte. Trabaja con datos ficticios o autorizados: no pegues contraseñas, información personal ni documentos internos en un asistente sin comprobar las políticas aplicables. El Capítulo 15 amplía estas precauciones.

El repositorio está en desarrollo. Consulta `docs/backlog.md` para distinguir recursos redactados de entregables pendientes; cuando exista una edición publicada, utiliza su etiqueta para conservar una referencia estable.

---

## Cierre

### 📝 Resumen

- El libro admite seis rutas de lectura (rápida, profesional, experto, empresa, ciberseguridad, desarrollo); todas comparten la Parte 0 y la Parte I como base.
- Elegir una ruta no es comprometerse para siempre: puedes ampliarla en cualquier momento sin perder el hilo narrativo.
- No se requiere formación técnica previa para la ruta principal; sí se requiere disposición para practicar.
- La ficha de apertura, el cierre normalizado y la iconografía se repiten en todos los capítulos de la obra: aprenderlos aquí ahorra tiempo en el resto del libro.
- Puedes consultar o descargar el companion sin Git. Sus recursos se incorporan de forma progresiva y debes comprobar su estado antes de cada práctica.

### ⚠ Errores frecuentes (síntesis)
| Problema | Causa | Corrección |
|---|---|---|
| Elegir la ruta Experto sin tiempo real disponible | Sobreestimar la disponibilidad semanal | Empezar por la ruta Rápida o Profesional y ampliar solo si el ritmo lo permite |
| Usar el libro como catálogo de prompts para copiar y pegar | Buscar atajos en vez de criterio | Leer el "por qué" de cada prompt antes de reutilizarlo; el Capítulo 4 explica su anatomía |
| No localizar los recursos de práctica | Suponer que todo está incluido en el texto del capítulo | Abrir el companion en el navegador o descargarlo antes de empezar los ejercicios |
| Saltarse la ficha de apertura de cada capítulo | Ir directo al contenido "importante" | La ficha fija requisitos previos y duración; ignorarla genera lagunas que aparecen capítulos después |

### 💡 Buenas prácticas

- Relee la tabla de perfiles (00.1) si cambias de ruta a mitad de libro: tu perfil puede haber cambiado también.
- Guarda tus anotaciones y registra la fecha o edición que utilizas; si dominas Git, puedes mantener tus variantes en un fork.
- Usa el cierre de cada capítulo (resumen + errores frecuentes) como repaso antes de pasar al siguiente, especialmente en rutas cortas.
- Si dudas de tu ruta, empieza por la Rápida: amplía después según necesidad real, no según ambición inicial.

### ✏ Ejercicios

1. Identifica tu perfil (00.1), elige una ruta (00.2) y anota sus capítulos, el tiempo semanal disponible y los requisitos del laboratorio que te interese.
2. Consulta o descarga el companion, con ZIP o Git, y localiza `prompts/cap-01/README.md` y las soluciones de este capítulo.
3. Repasa la iconografía (00.4) e identifica el icono de error frecuente y el de caso real. Explica cómo distinguirías un caso documentado de un ejemplo hipotético.

Ejemplos de respuesta y criterios de aceptación: [soluciones del Capítulo 0](../../exercises/cap-00/soluciones.md).

### 🧪 Laboratorio relacionado

- No aplica a este capítulo. El primer laboratorio (Laboratorio 1 — Asistente jurídico, Parte VIII) se aborda una vez desarrolladas las competencias de las Partes I a III.

### 📚 Bibliografía

- Bloom, B. S. (1956). *Taxonomy of Educational Objectives: The Classification of Educational Goals*. Longmans, Green.
- Knowles, M. S. (1984). *The Adult Learner: A Neglected Species*. Gulf Publishing.

### 📖 Documentación oficial

- Git — <https://git-scm.com/doc> — consultado 2026-07-30
- GitHub Docs — <https://docs.github.com> — consultado 2026-07-30
- GitHub Docs — Descarga de archivos del repositorio: <https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives> — consultado 2026-11-28
- Markdown Guide (especificación y sintaxis básica) — <https://www.markdownguide.org> — consultado 2026-07-30
- Google for Developers — Machine Learning Crash Course: <https://developers.google.com/machine-learning/crash-course> — consultado 2026-12-08
- Microsoft Learn — AI concepts for developers and technology professionals: <https://learn.microsoft.com/training/paths/ai-concepts/> — consultado 2026-12-08
- Cisco Networking Academy — catálogo de cursos (incluye *Introduction to Modern AI*): <https://www.cisco.com/site/us/en/learn/training-certifications/training/netacad/index.html> — consultado 2026-12-08

Con la ruta elegida y los recursos localizados, el Capítulo 1 comienza por los fundamentos: cómo ha evolucionado la IA y qué puedes esperar de sus aplicaciones.
