---
capitulo: 01
titulo: "La revolución de la Inteligencia Artificial"
parte: "Parte I. Comprender la IA"
estado: revision-tecnica # borrador | revision-tecnica | revision-editorial | publicado
version: 1.2
acto: "Comprender"        # Comprender | Trabajar | Organizar | Aplicar | Gobernar
---

# Capítulo 01. La revolución de la Inteligencia Artificial

En el Capítulo 0 has elegido una ruta de lectura y localizado los recursos de práctica. Ahora situarás la IA generativa dentro de la evolución de la inteligencia artificial y aprenderás a decidir en qué tareas puede resultar útil.

## Ficha del capítulo

| Campo | Contenido |
|---|---|
| 🎯 Objetivos | 1. Diferenciar reglas, aprendizaje automático, aprendizaje profundo y modelos fundacionales. 2. Distinguir generación, clasificación y predicción mediante ejemplos. 3. Identificar las etapas habituales de entrenamiento de un LLM conversacional. 4. Clasificar tareas según convenga usar automatización clásica, IA generativa o una combinación. 5. Evaluar limitaciones de exactitud, contexto, coste y sesgo. |
| ⏱ Duración estimada | 1,0 h lectura + 0,5 h práctica y reflexión |
| 📊 Nivel | Básico / Fundamentos |
| 📋 Requisitos previos | Capítulo 00 (Cómo sacar el máximo partido a esta guía) |
| 🧭 Competencias desarrolladas | Comprender la IA: situar el marco conceptual histórico, diferenciar tipos de modelos y evaluar viabilidad y límites de las soluciones |
| 🛠 Herramientas utilizadas | Un asistente conversacional; calculadora o Python 3.11 o posterior para comprobar el ejercicio numérico. Registra el modelo y la fecha de la prueba. |
| 📦 Recursos descargables | `prompts/cap-01/P-01-001-evaluacion-caso-uso.md` · `diagrams/cap-01-fig-01-evolucion-ia.mmd` · [Soluciones](../../exercises/cap-01/soluciones.md) |

---

## 01.1 Evolución de la IA

La inteligencia artificial moderna no surgió de forma repentina con los asistentes de chat actuales. Puedes orientarte en su historia mediante cuatro enfoques: reglas explícitas, aprendizaje estadístico, aprendizaje profundo y modelos fundacionales. Sus periodos de mayor difusión se solapan; los enfoques anteriores siguen utilizándose y pueden combinarse.

La **IA simbólica**, impulsada desde la década de 1950, representa conocimiento mediante símbolos, reglas y relaciones lógicas. Los sistemas expertos son una de sus aplicaciones: combinan una base de conocimiento con mecanismos de inferencia. Estos métodos resultan útiles en dominios con reglas explícitas, pero encuentran dificultades al representar la ambigüedad y la variabilidad del mundo real.

El **aprendizaje automático** (*machine learning*) tiene raíces anteriores, pero amplió su adopción durante las décadas de 1990 y 2000. Permite aprender relaciones a partir de datos. Muchos sistemas clásicos requieren ingeniería de características (*feature engineering*): seleccionar o construir variables útiles antes de entrenar el modelo.

El **aprendizaje profundo** (*deep learning*), con antecedentes de varias décadas, ganó especial relevancia en la década de 2010. Sus redes aprenden representaciones a partir de texto, imágenes o audio, reduciendo la necesidad de diseñar manualmente cada característica. La arquitectura *Transformer*, presentada en 2017, se convirtió en una base importante para numerosos modelos de lenguaje posteriores.

**Figura 1.1** ilustra esta trayectoria histórica y el salto conceptual hacia los modelos fundacionales. Este diagrama muestra la transición progresiva desde la programación manual de reglas hasta los sistemas basados en preentrenamiento a gran escala.

`diagrams/cap-01-fig-01-evolucion-ia.mmd`

En 2026 nos encontramos plenamente instalados en la era de los modelos fundacionales: sistemas generalistas entrenados con corpus globales de datos que sirven como plataforma base para cientos de aplicaciones especializadas.

## 01.2 IA generativa

Muchas aplicaciones conocidas de IA son **discriminativas** o predictivas: clasifican una entrada o estiman una variable, como detectar spam o predecir el tráfico. Los modelos generativos también tienen una larga historia; lo que ha cambiado es su capacidad y su accesibilidad para producir contenido en numerosas tareas.

La **IA generativa** representa una ruptura cualitativa con ese modelo. No se limita a asignar etiquetas a datos preexistentes; genera nuevos artefactos de contenido (texto, código de programación, imágenes, audio y estructuras de datos) a partir de descripciones en lenguaje natural.

Muchos modelos de lenguaje de gran tamaño (*Large Language Models* o LLM) utilizados para generar texto emplean **modelado autorregresivo**: calculan la distribución de probabilidad del siguiente fragmento de información (*token*) a partir de la secuencia precedente. Esta explicación se refiere a esos modelos; existen otros objetivos y arquitecturas de modelado del lenguaje.

📘 **Concepto — Modelado autorregresivo y muestreo probabilístico.** En un LLM autorregresivo, generar una respuesta consiste en seleccionar tokens sucesivos según las distribuciones calculadas por el modelo. Algunos sistemas permiten ajustar el muestreo mediante la temperatura. El asistente que lo integra puede consultar bases de datos o ejecutar herramientas, pero esas operaciones corresponden a componentes adicionales.

Comprender esta naturaleza probabilística es el primer principio de un arquitecto de soluciones: la IA generativa es un motor de transformación semántica y razonamiento aproximado, no una fuente determinista de verdad absoluta. Cuando necesitas exactitud matemática o transaccional, la IA debe coordinar herramientas externas en lugar de calcular mentalmente el resultado.

## 01.3 Modelos fundacionales

El término **modelo fundacional**, propuesto por el Center for Research on Foundation Models de Stanford en 2021, designa modelos entrenados con datos amplios a gran escala que pueden adaptarse a numerosas tareas posteriores (Bommasani et al., 2021). La definición abarca modelos de lenguaje y de otras modalidades; no exige que todos sigan el mismo procedimiento de entrenamiento.

Para entender muchos LLM conversacionales, resulta útil distinguir dos etapas habituales:

1. **Preentrenamiento autosupervisado:** En un LLM autorregresivo, el objetivo habitual es predecir el siguiente token. Otros modelos utilizan objetivos diferentes: BERT, por ejemplo, reconstruye tokens enmascarados. El entrenamiento aprende regularidades y representaciones; no garantiza que cada hecho aprendido sea correcto o esté actualizado.
2. **Postentrenamiento y alineamiento:** Un modelo base puede ajustarse mediante ejemplos de instrucciones (*Supervised Fine-Tuning* o SFT) y métodos de preferencias, como RLHF o DPO. Las combinaciones varían según el modelo. Buscan mejorar su utilidad y comportamiento, sin garantizar seguridad ni exactitud absolutas.

Al seleccionar un modelo, distingue tres dimensiones que pueden coincidir en un mismo sistema:

- **Capacidad:** «De frontera» describe modelos situados entre los más capaces según determinadas evaluaciones y en una fecha concreta.
- **Distribución y despliegue:** Los pesos abiertos pueden permitir ejecución propia, sujeta a licencia y recursos disponibles. También pueden servirse desde infraestructura de terceros; «abierto» y «local» no son sinónimos.
- **Especialización en razonamiento:** Algunos modelos están entrenados para dedicar más cómputo a resolver problemas antes de responder. Su proceso interno no equivale necesariamente a una explicación verificable para el usuario.

💡 **Consejo — Criterio de selección de modelos.** Un error recurrente en diseño de sistemas consiste en utilizar siempre el modelo más potente y costoso para cualquier tarea. Un arquitecto eficaz calibra cuatro variables: latencia requerida, coste por millón de tokens, requisitos de soberanía y privacidad de datos, y capacidad cognitiva necesaria para la tarea. Para tareas sencillas de clasificación o extracción de entidades, los modelos pequeños y eficientes ofrecen mayor velocidad y menor coste operativo.

## 01.4 Casos de uso

El valor profesional de la inteligencia artificial generativa radica en su capacidad para actuar como un amplificador cognitivo en flujos de trabajo de conocimiento intensivo. En entornos de producción destacan cinco áreas principales de impacto:

1. **Síntesis y destilación:** Compresión de transcripciones extensas, resúmenes ejecutivos de informes técnicos y extracción estructurada de entidades en documentos no normalizados.
2. **Transformación y traducción contextual:** Conversión de notas desestructuradas en especificaciones técnicas formales, traducción multilingüe que preserva tecnicismos y cambio de tono comunicativo según la audiencia.
3. **Ingeniería de software y datos:** Generación de esqueletos de código, diseño de consultas SQL complejas, documentación técnica automática y elaboración de pruebas unitarias.
4. **Razonamiento asistido y exploración:** Análisis de escenarios hipotéticos, identificación de riesgos ocultos en propuestas y contraste dialéctico de decisiones arquitectónicas.
5. **Automatización de procesos mediante agentes:** Sistemas capaces de interpretar objetivos de alto nivel, planificar pasos intermedios, consultar herramientas y APIs externas y ejecutar tareas de extremo a extremo.

El prompt `P-01-001` del companion ayuda a organizar una primera evaluación. Aporta datos ficticios o autorizados y contrasta la recomendación con requisitos y pruebas; el modelo no puede certificar por sí solo la viabilidad de una iniciativa:

```prompt
[Rol] Eres un arquitecto de soluciones de Inteligencia Artificial especializado en evaluar la viabilidad técnica y operativa de proyectos.

[Contexto] Una organización está evaluando implementar soluciones de IA para optimizar procesos internos y requiere distinguir qué problemas aportan valor real con modelos de lenguaje y cuáles introducen riesgos o complejidad innecesaria.

[Instrucción] Evalúa la siguiente propuesta de caso de uso analizando:
1. Necesidad de procesamiento cognitivo vs. determinista.
2. Tolerancia al error y probabilidad de alucinación.
3. Disponibilidad y privacidad de datos.
4. Veredicto arquitectónico (Descartar / Automatización clásica / IA Generativa / Híbrido con fuentes y/o herramientas).
Distingue hechos, supuestos y datos que faltan. No inventes tasas de error ni ahorros: propón cómo medirlos.

Caso a evaluar:
"""
[Inserte aquí la descripción del caso de negocio]
"""

[Formato] Responde en una tabla con los cuatro criterios, seguida de un párrafo de recomendación operativa y pasos iniciales.
```

**Ejemplo hipotético — Triaje asistido de soporte técnico.** Un equipo recibe peticiones por correo y prueba un flujo que propone una categoría, extrae identificadores y prepara una respuesta para revisión humana. Antes de adoptarlo, compara una muestra etiquetada con el proceso habitual: precisión de clasificación, errores en casos urgentes, tiempo de revisión y tiempo de primera respuesta. Este escenario ilustra un diseño posible; no acredita una mejora medida.

**Cómo evaluar el prompt.** Para este escenario, una recomendación razonada separaría la clasificación asistida del envío de respuestas, mantendría revisión humana y propondría medir errores y tiempos. Una respuesta que promete ahorro sin datos o aprueba acciones automáticamente no supera esos criterios. En `exercises/cap-01/soluciones.md` encontrarás ejemplos y una rúbrica.

## 01.5 Limitaciones

Diseñar soluciones fiables exige conocer con igual precisión lo que la tecnología puede hacer y aquello en lo que falla de forma sistemática. La IA generativa presenta limitaciones estructurales que ningún prompt puede eliminar por completo:

- **Alucinaciones factuales:** Al ser modelos de plausibilidad lingüística, los LLMs pueden inventar referencias, comandos inexistentes o datos cuantitativos falsos con absoluta elocuencia y coherencia gramatical.
- **Ventana de contexto finita:** Que un documento quepa no garantiza que el modelo use todos sus detalles. Liu et al. (2024) observaron sensibilidad a la posición de la información en las tareas y modelos estudiados (*Lost in the Middle*). Debes medir este efecto en tu caso; coste y latencia también dependen de la arquitectura, la caché y el servicio.
- **Falta de razonamiento determinista estricto:** Los modelos de lenguaje cometen errores en operaciones aritméticas directas o comprobaciones lógicas rigurosas si se les exige resolverlas puramente mediante generación textual sin invocar un intérprete de código o una calculadora.
- **Conocimiento limitado:** Los pesos del modelo no se actualizan durante una conversación ordinaria. Puedes aportar información reciente o privada mediante contexto autorizado, búsqueda, APIs o recuperación aumentada por generación (*Retrieval-Augmented Generation* o RAG). Su disponibilidad y calidad deben verificarse; ninguna vía garantiza por sí sola una respuesta correcta.
- **Sesgos:** Los datos de entrenamiento, las instrucciones y las fuentes aportadas pueden introducir tratamientos desiguales o perspectivas incompletas. Evalúa resultados en ejemplos representativos de las personas y situaciones afectadas.
- **Sensibilidad a la formulación (*prompt brittleness*):** Variaciones sutiles en la redacción de la instrucción pueden ocasionar respuestas dispares o inconsistencias en tareas de razonamiento delicadas.

📘 **Concepto — De la limitación al riesgo gestionable.** El perfil de IA generativa del NIST (NIST AI 600-1, 2024) convierte varias de estas limitaciones en categorías de riesgo que una organización puede identificar, medir y gestionar. Llama *confabulación* a lo que aquí denominamos alucinación: contenido erróneo o falso presentado con seguridad. Agrupa los sesgos bajo *sesgo dañino y homogeneización*, que incluye diferencias de rendimiento entre grupos o idiomas y salidas excesivamente uniformes. En total describe doce categorías, de la integridad de la información a la seguridad y la propiedad intelectual, y propone acciones organizadas en cuatro funciones: gobernar, mapear, medir y gestionar. Es una guía voluntaria, no una norma legal. El Capítulo 28 la sitúa junto a los demás marcos de cumplimiento.

⚠ **Error:** Asumir que una respuesta fluida y convincente equivale a una respuesta verdadera. En entornos profesionales, toda afirmación fáctica generada por un modelo debe respaldarse con citas a documentos fuente (*grounding*) o validarse mediante supervisión humana y pruebas automáticas.

---

## Cierre

### 📝 Resumen

- La IA ha transitado desde sistemas basados en reglas artesanales (IA simbólica) y aprendizaje estadístico hasta los modelos fundacionales masivos basados en Transformers.
- La IA generativa transforma el paradigma computacional: pasa de la discriminación y clasificación de datos existentes a la síntesis y transformación probabilística de nuevos artefactos.
- Los modelos fundacionales admiten distintos objetivos de entrenamiento; muchos LLM conversacionales combinan preentrenamiento autorregresivo y postentrenamiento.
- Las aplicaciones de mayor impacto no sustituyen el juicio humano, sino que potencian la síntesis, el análisis técnico, la generación de código y la orquestación de tareas complejas.
- Conocer las limitaciones estructurales (alucinaciones, límites de contexto y ausencia de cálculo determinista) es indispensable para diseñar arquitecturas seguras y verificables.

### ⚠ Errores frecuentes (síntesis)

| Problema | Causa | Corrección |
|---|---|---|
| Usar un LLM para cálculos matemáticos o financieros directos | Tratar al modelo como un procesador numérico determinista | Conectar el modelo con herramientas externas (intérprete de Python o API de cálculo) |
| Aceptar citas o referencias bibliográficas generadas sin verificar | Confundir coherencia sintáctica con exactitud factual (alucinación) | Exigir enlaces a fuentes primarias o emplear patrones RAG con documentación verificada |
| Seleccionar siempre el modelo más caro y grande por defecto | Falta de análisis de coste, latencia y requerimientos reales de la tarea | Evaluar modelos más pequeños y especializados para tareas acotadas de extracción o clasificación |
| Pasar documentos masivos esperando retención perfecta de detalles | Fenómeno *Lost in the Middle* y dilución de atención en contextos extensos | Dividir la información en fragmentos temáticos o estructurar el prompt destacando los datos clave al inicio y al final |

### 💡 Buenas prácticas

- Define la tarea, los datos y el formato esperado; añade un rol cuando aporte contexto útil. Comprueba el efecto con ejemplos, porque una fórmula de prompt no garantiza calidad.
- Implementa siempre un mecanismo de verificación (humano o automático) cuando la salida del modelo afecte a decisiones de negocio, código en producción o seguridad.
- Consulta el archivo `P-01-001-evaluacion-caso-uso.md` en el repositorio companion antes de autorizar el desarrollo de cualquier solución basada en IA generativa.
- Compara periódicamente el rendimiento de modelos comerciales de frontera con modelos abiertos ejecutables en entornos locales.
- Al evaluar un caso de uso, repasa una lista explícita de principios de IA responsable. Microsoft, por ejemplo, utiliza seis: equidad, fiabilidad y seguridad, privacidad y protección, inclusión, transparencia y responsabilidad. Te ayudan a detectar riesgos que una prueba de exactitud no muestra.

### ✏ Ejercicios

1. Clasifica estas tareas: calcular el total de una factura con reglas fijas; preparar un borrador a partir de notas; responder sobre un catálogo actualizado citando registros. Propón automatización clásica, IA generativa o una combinación y justifica datos, tolerancia al error y verificación. Después aplica la rúbrica a tres tareas propias descritas sin información confidencial.
2. Calcula una compra ficticia: 37 unidades a 19,95 €, descuento del 12 % sobre el subtotal e impuesto del 21 % sobre la base descontada. Redondea solo el total final a dos decimales, con criterio comercial. Compara una respuesta textual del asistente con una calculadora o con `exercises/cap-01/calculo_verificado.py`. Registra modelo, fecha y uso de herramientas; si ambos aciertan, explica qué evidencia aporta cada método. No necesitas contratar un intérprete integrado.
3. Visualiza `diagrams/cap-01-fig-01-evolucion-ia.mmd` con Mermaid o lee sus etiquetas como texto. Explica los cuatro enfoques y por qué su secuencia no significa que los anteriores hayan desaparecido.

Soluciones, resultado numérico y criterios de aceptación: [companion del Capítulo 1](../../exercises/cap-01/soluciones.md). El ejercicio 2 puede comprobarse localmente con `python exercises/cap-01/calculo_verificado.py`.

### 🧪 Laboratorio relacionado

- No aplica directamente en este capítulo introductorio. Las habilidades conceptuales adquiridas aquí sientan las bases para el Laboratorio 1 (Asistente jurídico, Parte VIII), donde se implementará un flujo de análisis documental riguroso con mitigación de alucinaciones.

### 📚 Bibliografía

- Bommasani, R., Hudson, D. A., Adeli, E., Altman, R., Arora, S., von Arx, S., ... & Liang, P. (2021). *On the Opportunities and Risks of Foundation Models*. Stanford Institute for Human-Centered Artificial Intelligence (HAI), arXiv:2108.07258.
- Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding*. NAACL-HLT. <https://arxiv.org/abs/1810.04805>.
- Liu, N. F., et al. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. TACL, 12, 157–173. <https://arxiv.org/abs/2307.03172>.
- National Institute of Standards and Technology. (2024). *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile* (NIST AI 600-1). <https://doi.org/10.6028/NIST.AI.600-1>.
- Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
- Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017). *Attention Is All You Need*. Advances in Neural Information Processing Systems (NeurIPS 2017), 30, 5998–6008.

### 📖 Documentación oficial

- Anthropic — Core Views on AI Safety: <https://www.anthropic.com/news/core-views-on-ai-safety> — consultado 2026-07-30
- Google DeepMind — Research: <https://deepmind.google/research/> — consultado 2026-07-30
- OpenAI — Research: <https://openai.com/research/> — consultado 2026-07-30
- Microsoft Learn — AI concepts for developers and technology professionals (IA generativa, agentes y RAG): <https://learn.microsoft.com/training/paths/ai-concepts/> — consultado 2026-12-08
- Microsoft Learn — Guía de estudio del examen AI-901 (principios de IA responsable): <https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-901> — consultado 2026-12-08
- Google for Developers — Machine Learning Crash Course, módulo *Large language models*: <https://developers.google.com/machine-learning/crash-course/llm> — consultado 2026-12-08

Ya dispones de criterios para distinguir una aplicación útil de una demostración convincente. El Capítulo 2 explica los mecanismos que condicionan esas decisiones: tokens, representaciones, contexto, memoria y herramientas.
