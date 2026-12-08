---
capitulo: 07
titulo: "Dominar una herramienta"
parte: "Parte III. Modelo de Competencias"
estado: borrador          # borrador | revision-tecnica | revision-editorial | publicado
version: 1.0
acto: "Trabajar"        # Comprender | Trabajar | Organizar | Aplicar | Gobernar
---

# Capítulo 07. Dominar una herramienta

El Capítulo 6 te ha ayudado a elegir de dónde aprender. Este capítulo aplica el mismo criterio a la decisión más inmediata: con qué herramienta trabajar. La tesis es sencilla: rinde más dominar a fondo una herramienta adecuada que saltar de una a otra cada vez que aparece una novedad. Para elegirla bien, conviene compararlas por capacidades y no por marcas.

## Ficha del capítulo

| Campo | Contenido |
|---|---|
| 🎯 Objetivos | 1. Identificar las cinco capacidades clave de una herramienta de IA y los requisitos no funcionales que la condicionan. 2. Traducir un caso de uso en una lista de capacidades críticas y requisitos verificables. 3. Situar los productos de 2026 por categorías y localizar su documentación oficial. 4. Comparar herramientas con tareas propias y criterios definidos antes, en lugar de con clasificaciones genéricas. 5. Elaborar un plan para dominar una herramienta principal. |
| ⏱ Duración estimada | 1,0 h lectura + 1,5 h práctica |
| 📊 Nivel | Básico |
| 📋 Requisitos previos | Capítulos 02, 03 y 06 |
| 🧭 Competencias desarrolladas | Competencia 2 — Dominar una herramienta: seleccionar por capacidades, evaluar con tareas propias y explotar a fondo una herramienta principal |
| 🛠 Herramientas utilizadas | Dos herramientas de IA a las que tengas acceso (planes gratuitos válidos); la documentación oficial de cada una. Registra versión, plan y fecha. |
| 📦 Recursos descargables | `prompts/cap-07/P-07-001-requisitos-herramienta.md` · `prompts/cap-07/P-07-002-bateria-pruebas.md` · `templates/matriz-comparativa-herramientas.md` · `diagrams/cap-07-fig-01-seleccion-herramienta.mmd` · [Soluciones](../../exercises/cap-07/soluciones.md) |

---

## 07.1 Capacidades clave: razonamiento, contexto, multimodalidad, herramientas, agentes

Los nombres comerciales cambian cada pocos meses; las capacidades que distinguen a unas herramientas de otras cambian mucho más despacio. Si aprendes a describir una herramienta por sus capacidades, podrás evaluar cualquier producto nuevo con las mismas preguntas.

| Capacidad | Qué significa | Qué preguntar |
|---|---|---|
| Razonamiento | Capacidad de resolver problemas en varios pasos; algunos modelos dedican cómputo a razonar antes de responder (Capítulos 1 y 5) | ¿Ofrece modos o modelos de razonamiento? ¿Puedo ajustar el esfuerzo? ¿Cómo afecta al coste y la latencia? |
| Contexto | Cuánta información admite y cómo la gestiona: ventana, documentos, proyectos, memoria (Capítulo 2) | ¿Qué tamaño de ventana y de salida tiene? ¿Puedo cargar documentos o crear proyectos persistentes? ¿Qué recuerda entre conversaciones y cómo se borra? |
| Multimodalidad | Tipos de entrada y salida: texto, imagen, audio, vídeo, documentos | ¿Qué formatos acepta y cuáles genera? ¿Con qué límites de tamaño? |
| Herramientas | Acciones que puede ejecutar: búsqueda web, ejecución de código, conectores, llamadas a funciones, MCP (Capítulos 2 y 5) | ¿Qué herramientas trae integradas? ¿Puedo conectar las mías? ¿Quién autoriza cada acción? |
| Agentes | Capacidad de encadenar pasos y herramientas hacia un objetivo con cierta autonomía (Capítulo 2) | ¿Qué puede hacer sin confirmación? ¿Qué límites y registros ofrece? ¿Cómo se detiene? |

📘 **Concepto — Capacidad del modelo y capacidad del producto.** Un mismo modelo puede ofrecer capacidades distintas según el producto que lo integra. El Capítulo 2 separó el modelo de la aplicación: la búsqueda web, la memoria o los conectores son funciones del producto, no del modelo. Por eso dos herramientas que usan el mismo modelo pueden comportarse de forma muy diferente, y una misma marca puede ofrecer capacidades distintas en su aplicación de chat, en su API y en su versión empresarial.

Las capacidades funcionales no bastan para decidir. Cinco **requisitos no funcionales** descartan herramientas con más frecuencia que cualquier capacidad:

- **Tratamiento de datos:** si las conversaciones se usan para entrenar modelos, cuánto tiempo se conservan, dónde se almacenan y quién puede acceder a ellas. En muchos servicios estas condiciones difieren entre los planes personales, los empresariales y la API.
- **Coste:** precio por usuario o por *token*, cuotas de uso y coste de las funciones avanzadas.
- **Disponibilidad:** regiones, idiomas, límites de uso y nivel de servicio comprometido.
- **Integración:** compatibilidad con las aplicaciones que ya usas, inicio de sesión corporativo y administración centralizada.
- **Cumplimiento:** certificaciones, contratos de tratamiento de datos y requisitos regulatorios de tu sector, que el Capítulo 28 desarrolla.

⚠ **Error — Preguntar al asistente por sus propias capacidades.** Un asistente puede describir con seguridad funciones que no tiene, versiones que no son la suya o políticas de datos desactualizadas: no tiene acceso fiable a su propia configuración. Las capacidades, los límites y el tratamiento de datos se comprueban en la documentación oficial del producto y del plan que usas (Capítulo 6).

## 07.2 Criterios de selección según caso de uso

No existe la mejor herramienta de IA. Existe la más adecuada para un caso de uso, con unos requisitos y en un momento dado. El proceso de selección parte del caso, no del producto. **Figura 7.1** resume el recorrido. Este diagrama muestra cómo pasar de un caso de uso a una herramienta principal mediante requisitos, una lista corta y una evaluación con tareas propias.

`diagrams/cap-07-fig-01-seleccion-herramienta.mmd`

1. **Describe el caso de uso:** qué tareas, con qué datos, para quién y con qué frecuencia. Tu proyecto ancla del Capítulo 6 es un buen punto de partida.
2. **Marca las capacidades críticas:** cuáles de las cinco son imprescindibles, cuáles útiles y cuáles irrelevantes.
3. **Fija los requisitos no funcionales que descartan:** por ejemplo, «los datos de clientes no pueden salir de la Unión Europea» o «tiene que integrarse con nuestro inicio de sesión corporativo».
4. **Elabora una lista corta** de dos o tres herramientas que cumplan los requisitos eliminatorios según su documentación oficial.
5. **Evalúa con tareas propias:** prepara entre cinco y diez tareas representativas, con criterios decididos antes, y prueba cada herramienta con las mismas tareas (Capítulo 3).
6. **Elige una herramienta principal** y, si hace falta, una secundaria para lo que la principal no cubre.

El prompt `P-07-001` ayuda a convertir la descripción de un caso de uso en requisitos verificables:

```prompt
[Rol] Ayudas a seleccionar herramientas de IA para un caso de uso profesional. No recomiendas productos concretos.

[Instrucción] A partir del caso de uso delimitado abajo, elabora una ficha de requisitos.

[Datos]
"""
[Describe el caso: tareas, datos que se usarán, quién lo usará, frecuencia y restricciones conocidas]
"""

[Formato]
1. Tabla con las cinco capacidades (razonamiento, contexto, multimodalidad, herramientas, agentes): imprescindible / útil / irrelevante, y por qué.
2. Requisitos no funcionales eliminatorios (datos, coste, disponibilidad, integración, cumplimiento), redactados de forma que se puedan comprobar en la documentación de un producto.
3. Preguntas que debo responder consultando la documentación oficial de cada candidato.

[Restricciones] No nombres productos ni afirmes qué herramientas cumplen los requisitos. Si el caso no aporta información suficiente para un requisito, indícalo como pregunta pendiente.
```

**Resultado comentado.** El valor de la ficha está en el segundo apartado: requisitos que puedes contrastar con una página de documentación, como «el plan elegido no usa las conversaciones para entrenar modelos», y no impresiones como «que sea seguro». El prompt prohíbe nombrar productos a propósito: la elección se hace contra la documentación vigente, no contra lo que el modelo recuerde.

## 07.3 Panorama de productos 2026

> Sección actualizable. Revisada el 2026-12-08. Los nombres de producto proceden de la documentación oficial de cada fabricante en esa fecha. Las versiones de modelos cambian con tanta frecuencia que no se recogen aquí: consulta las páginas de modelos de la sección 📖.

Los productos de IA generativa de 2026 se agrupan en seis categorías. Una misma empresa suele tener productos en varias, y la frontera entre categorías se difumina a medida que los asistentes incorporan agentes y las plataformas incorporan interfaces de chat.

| Categoría | Para qué sirve | Ejemplos (diciembre de 2026) |
|---|---|---|
| Asistentes conversacionales generalistas | Trabajo individual con texto, documentos, imágenes y búsqueda | ChatGPT (OpenAI), Claude (Anthropic), Gemini (Google), Microsoft Copilot |
| Asistentes integrados en suites de trabajo | IA dentro del correo, los documentos y las reuniones, con acceso a los datos de la organización | Microsoft 365 Copilot, Gemini en Google Workspace |
| Asistentes y agentes de programación | Escribir, revisar y modificar código; tareas de varios ficheros con autonomía | GitHub Copilot, Claude Code, OpenAI Codex, Cursor, Google Antigravity, Kiro (AWS) |
| Plataformas de desarrollo y agentes en la nube | Acceso por API a modelos de varios proveedores, evaluación, despliegue y gobierno de agentes | Microsoft Foundry y Copilot Studio, Amazon Bedrock y Bedrock AgentCore, Gemini Enterprise Agent Platform (sucesora de Vertex AI) |
| Modelos de pesos abiertos | Ejecución propia o en la nube, ajuste y control de los datos, sujetos a su licencia | Familias Llama (Meta), Mistral, Qwen (Alibaba), DeepSeek, Gemma (Google), gpt-oss (OpenAI) |
| Entornos de ejecución local | Ejecutar modelos abiertos en un ordenador propio | Ollama, LM Studio, llama.cpp |

🔍 **Caso real — Una plataforma que cambia de nombre.** En abril de 2026, Google presentó Gemini Enterprise Agent Platform como sucesora de Vertex AI, su plataforma de aprendizaje automático e IA en la nube. Su documentación indica que los servicios de Vertex AI pasan a ofrecerse dentro de la nueva plataforma, con funciones renombradas: por ejemplo, Vertex AI Studio pasa a llamarse Agent Studio. Los tutoriales, cursos y artículos que mencionan Vertex AI no son necesariamente incorrectos, pero quien los siga tendrá que traducir los nombres. Es el mismo patrón que el caso del examen AI-900 en el Capítulo 6: el nombre caduca antes que la capacidad.

Tres advertencias para usar esta tabla:

- **Pesos abiertos no significa uso libre.** Cada familia de modelos tiene su licencia, y algunas imponen condiciones de uso o de escala. La licencia Llama de Meta, por ejemplo, exige una licencia específica a partir de un umbral de usuarios activos mensuales. Lee la licencia de cada modelo antes de usarlo en un producto.
- **Local no significa gratuito.** Ejecutar modelos grandes exige hardware con memoria suficiente, y su rendimiento puede ser inferior al de los servicios en la nube para muchas tareas. A cambio, los datos no salen de tu equipo.
- **El ejemplo no es una recomendación.** La tabla sitúa productos conocidos en su categoría. La elección depende de tus requisitos y de una evaluación como la del apartado siguiente.

## 07.4 Comparativa por capacidades

Las clasificaciones públicas de modelos son útiles para orientarse, pero no para decidir. Existen dos enfoques principales. Las **pruebas estandarizadas** (*benchmarks*) miden el rendimiento en conjuntos de tareas fijos; el proyecto HELM de Stanford las organizó en una evaluación de múltiples métricas —exactitud, calibración, robustez, equidad, sesgo, toxicidad y eficiencia— sobre escenarios comunes (Liang et al., 2023). Las **comparaciones por preferencia** piden a muchas personas que elijan entre dos respuestas anónimas; Chatbot Arena aplicó este método con cientos de miles de votos (Chiang et al., 2024).

Ambos enfoques miden algo real, y ninguno mide tu caso. Una prueba estandarizada evalúa tareas que pueden no parecerse a las tuyas y, si sus preguntas han circulado en internet, pueden haberse filtrado a los datos de entrenamiento. Una votación de preferencia refleja lo que prefieren sus votantes, en sus tareas y con su idioma. Además, las diferencias entre los primeros puestos suelen ser pequeñas y cambian de un mes a otro.

📘 **Concepto — Evaluación con tareas propias.** La comparativa que sirve para decidir se construye con cinco a diez tareas tomadas de tu caso de uso real, con datos ficticios o autorizados y con criterios de evaluación escritos antes de ver las respuestas. Cada herramienta recibe las mismas tareas. Se puntúa con la misma escala y se registra versión, plan y fecha. Es el ciclo del Capítulo 3 aplicado a una decisión de compra. El Capítulo 12 lo convierte en un método de evaluación sistemática.

El prompt `P-07-002` ayuda a diseñar la batería de pruebas a partir del caso de uso:

```prompt
[Rol] Diseñas evaluaciones prácticas de herramientas de IA.

[Instrucción] Propón una batería de 6 tareas de prueba para comparar herramientas en el caso de uso delimitado abajo.

[Datos]
"""
[Describe el caso de uso y pega la ficha de requisitos obtenida con P-07-001]
"""

[Formato] Para cada tarea: enunciado listo para usar (con datos ficticios incluidos), capacidad que pone a prueba, criterio de éxito comprobable y escala de puntuación de 0 a 2 con la descripción de cada nivel.

[Restricciones] Las tareas deben parecerse al trabajo real descrito, no a ejercicios genéricos. Incluye al menos una tarea en la que la respuesta correcta sea reconocer que falta información. No uses datos reales de personas ni de organizaciones.
```

**Resultado comentado.** Revisa que cada tarea se parezca a tu trabajo y que los criterios se puedan aplicar sin interpretar la intención. La tarea en la que hay que reconocer la falta de información es la que más diferencias suele revelar entre herramientas, y conecta con la restricción ante huecos del Capítulo 4. La [plantilla de matriz comparativa](../../templates/matriz-comparativa-herramientas.md) recoge los resultados.

Una vez elegida la herramienta principal, empieza el trabajo que da nombre a esta competencia: **dominarla**. Dominar no es conocer todas sus funciones, sino saber exprimir las que importan para tu caso y conocer sus límites. Un plan de dominio cubre, como mínimo:

1. **Configuración y datos:** el plan contratado, su política de datos y las opciones de privacidad, como el historial, la memoria y el uso para entrenamiento.
2. **Instrucciones personalizadas:** las preferencias permanentes de formato, tono y contexto que la herramienta permita fijar.
3. **Proyectos o espacios de trabajo:** cómo agrupar documentos e instrucciones por tema. El Capítulo 17 desarrolla su uso con distintos tipos de ficheros.
4. **Herramientas y conectores:** cuáles están activados, qué permisos tienen y cuáles necesitas.
5. **Límites:** cuotas, tamaño de ficheros, longitud de las respuestas y comportamiento cuando se alcanzan.
6. **Seguimiento de cambios:** dónde publica el fabricante sus notas de versión (Capítulo 6).

💡 **Consejo — Reevalúa por calendario, no por titulares.** Cambiar de herramienta tiene un coste: instrucciones, proyectos y hábitos que reconstruir. Repite la evaluación con tu batería de pruebas cada seis meses o cuando cambie un requisito importante, no cada vez que una noticia anuncie un modelo nuevo. Si la diferencia en tus propias tareas no compensa el coste del cambio, quédate.

---

## Cierre

### 📝 Resumen

- Describe las herramientas por cinco capacidades —razonamiento, contexto, multimodalidad, herramientas y agentes— y distingue entre lo que aporta el modelo y lo que aporta el producto.
- Los requisitos no funcionales (datos, coste, disponibilidad, integración y cumplimiento) descartan herramientas con más frecuencia que las capacidades. Se comprueban en la documentación oficial del plan concreto.
- La selección parte del caso de uso: capacidades críticas, requisitos eliminatorios, lista corta y evaluación con tareas propias.
- El panorama de 2026 se organiza en seis categorías. Los nombres de producto y de modelo caducan; las categorías y las capacidades, no.
- Las clasificaciones públicas orientan, pero no deciden. Decide una batería de tareas propias con criterios definidos antes.
- Dominar una herramienta exige un plan: configuración y datos, instrucciones, proyectos, conectores, límites y seguimiento de cambios. Reevalúa por calendario.

### ⚠ Errores frecuentes (síntesis)

| Problema | Causa | Corrección |
|---|---|---|
| Elegir la herramienta que encabeza una clasificación | Confundir rendimiento general con adecuación al caso | Evaluar con tareas propias y criterios previos |
| Descubrir tarde que una herramienta no puede tratar ciertos datos | Revisar solo capacidades funcionales | Comprobar primero los requisitos eliminatorios en la documentación del plan |
| Creer lo que el asistente dice de sí mismo | El modelo no conoce de forma fiable su configuración | Consultar la documentación oficial del producto y del plan |
| Usar un modelo abierto sin revisar su licencia | Confundir pesos abiertos con uso libre | Leer la licencia antes de integrarlo en un producto |
| Cambiar de herramienta con cada novedad | Decidir por titulares | Reevaluar por calendario con la misma batería de pruebas |
| Usar una herramienta a un 10 % de su potencial | No dedicar tiempo a configurarla | Completar un plan de dominio de la herramienta principal |

### 💡 Buenas prácticas

- Redacta los requisitos de forma que puedas comprobarlos en una página de documentación.
- Guarda tu batería de pruebas y reutilízala en cada reevaluación: así los resultados serán comparables.
- Registra versión, plan y fecha en cada comparación.
- Mantén una herramienta principal y, como mucho, una secundaria para casos concretos.
- Revisa la política de datos de tu plan antes de introducir información de trabajo.

### ✏ Ejercicios

1. **Mapa de capacidades.** Para tu proyecto ancla del Capítulo 6, usa `P-07-001` y completa la ficha de requisitos. Revisa cada requisito eliminatorio y reescribe los que no puedan comprobarse en la documentación de un producto.
2. **Evaluación comparativa.** Elige dos herramientas a las que tengas acceso. Genera una batería de seis tareas con `P-07-002`, revísala y ejecútala en ambas. Puntúa con la escala definida y completa la matriz comparativa. Indica qué diferencia es suficientemente clara para decidir y cuál podría deberse al azar de una sola ejecución.
3. **Plan de dominio.** Para tu herramienta principal, completa los seis puntos del plan de dominio consultando su documentación oficial. Para el punto 1, localiza la página que indica si las conversaciones de tu plan se usan para entrenar modelos y anota la URL y la fecha.
4. **Ficha de modelo.** Localiza la ficha de modelo o de sistema oficial del modelo que usa tu herramienta principal. Anota tres limitaciones o usos desaconsejados y comprueba si alguno afecta a tu caso de uso.

Ejemplos de respuesta y criterios de aceptación: [soluciones del Capítulo 7](../../exercises/cap-07/soluciones.md).

### 🧪 Laboratorio relacionado

- Laboratorio 2 (Arquitecto Cloud, Parte VIII): aplica la selección por capacidades y requisitos no funcionales al diseño de una solución en la nube.

### 📚 Bibliografía

- Chiang, W.-L., Zheng, L., Sheng, Y., Angelopoulos, A. N., Li, T., Li, D., Zhang, H., Zhu, B., Jordan, M., Gonzalez, J. E., & Stoica, I. (2024). Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference. En *Proceedings of the 41st International Conference on Machine Learning* (PMLR 235, pp. 8359–8388).
- Liang, P., Bommasani, R., Lee, T., Tsipras, D., Soylu, D., Yasunaga, M., ... & Koreeda, Y. (2023). Holistic Evaluation of Language Models. *Transactions on Machine Learning Research*.

### 📖 Documentación oficial

- Anthropic — Models overview: <https://platform.claude.com/docs/en/about-claude/models/overview> — consultado 2026-12-08
- OpenAI — Models: <https://developers.openai.com/api/docs/models> — consultado 2026-12-08
- Google AI for Developers — Gemini models: <https://ai.google.dev/gemini-api/docs/models> — consultado 2026-12-08
- Google Cloud — Introducing Gemini Enterprise Agent Platform: <https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform> — consultado 2026-12-08
- Google Cloud — Gemini Enterprise Agent Platform release notes: <https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes> — consultado 2026-12-08
- AWS — Amazon Bedrock AgentCore, novedades de abril de 2026: <https://aws.amazon.com/about-aws/whats-new/2026/04/agentcore-new-features-to-build-agents-faster/> — consultado 2026-12-08
- Microsoft Learn — Introduction to building AI agents (Copilot Studio, Microsoft Foundry, Microsoft 365 Agents Toolkit): <https://learn.microsoft.com/training/paths/build-foundation-extend-microsoft-365-copilot/> — consultado 2026-12-08
- Stanford CRFM — HELM: <https://crfm.stanford.edu/helm/> — consultado 2026-12-08

Ya tienes una herramienta principal y un plan para dominarla. El Capítulo 8 aborda lo que más influye en la calidad de sus respuestas una vez elegida: el diseño del contexto.
