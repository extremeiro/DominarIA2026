---
capitulo: 02
titulo: "Cómo funciona realmente un LLM"
parte: "Parte I. Comprender la IA"
estado: revision-tecnica # borrador | revision-tecnica | revision-editorial | publicado
version: 1.0
acto: "Comprender"        # Comprender | Trabajar | Organizar | Aplicar | Gobernar
---

# Capítulo 02. Cómo funciona realmente un LLM

<!-- Conexión narrativa: en el Capítulo 1 hemos establecido la trayectoria histórica y la naturaleza de los modelos fundacionales. En este capítulo abrimos la caja negra para examinar los engranajes fundamentales que hacen posible su funcionamiento: tokens, embeddings, autoatención, memoria y la capacidad de orquestar herramientas externas. -->

## Ficha del capítulo

| Campo | Contenido |
|---|---|
| 🎯 Objetivos | 1. Explicar cómo funciona la tokenización y sus efectos directos en el coste, el idioma y las capacidades del modelo. 2. Comprender la naturaleza de los embeddings y cómo el espacio vectorial habilita la búsqueda semántica. 3. Analizar la mecánica de la ventana de contexto y los límites del mecanismo de atención. 4. Desmitificar la memoria de los LLMs y diseñar estrategias de gestión de estado. 5. Introducir los conceptos de llamadas a herramientas (tool use), el estándar MCP y los agentes autónomos. |
| ⏱ Duración estimada | 1,0 h lectura + 0,5 h práctica |
| 📊 Nivel | Básico / Intermedio |
| 📋 Requisitos previos | Capítulo 01 (La revolución de la Inteligencia Artificial) |
| 🧭 Competencias desarrolladas | Comprender la IA: entender la arquitectura interna, calibrar el consumo de tokens y diseñar soluciones con memoria y herramientas |
| 🛠 Herramientas utilizadas | Asistente de lenguaje con soporte de llamadas a herramientas o entorno interactivo de pruebas de tokenización (como Tiktoken o Tokenizer de Hugging Face) |
| 📦 Recursos descargables | `prompts/cap-02/P-02-001-inspeccion-tokens.md` · `diagrams/cap-02-fig-01-pipeline-llm.mmd` |

---

## 02.1 Tokens

Los modelos de lenguaje no leen palabras completas ni analizan caracteres tipográficos aislados. Su unidad atómica de procesamiento es el **token**: un fragmento numérico que representa secuencias frecuentes de caracteres aprendidas estadísticamente a partir de enormes volúmenes de texto.

La gran mayoría de los LLMs actuales utilizan algoritmos de compresión subléxica como *Byte-Pair Encoding* (BPE) o variantes basadas en bytes. Estos métodos comienzan con los caracteres elementales y fusionan progresivamente los pares más habituales hasta formar un vocabulario cerrado (en los modelos actuales, desde unas 32.000 hasta más de 250.000 entradas: unas 100.000 en `cl100k_base` de GPT-4, unas 200.000 en `o200k_base` de GPT-4o y más de 250.000 en la familia Gemma).

Esta segmentación tiene tres consecuencias directas para el diseño de soluciones:

1. **Métricas de consumo y facturación:** Las ventanas de contexto y los costes de las interfaces de programación (APIs) se tarifican por millón de tokens, diferenciando entre tokens de entrada (*prompt*) y tokens generados (*completion*). En términos generales para el idioma inglés, 1.000 tokens equivalen aproximadamente a unas 750 palabras.
2. **Asimetría lingüística:** Dado que los corpus de entrenamiento contienen una proporción abrumadora de texto en inglés, el vocabulario de tokens está optimizado para ese idioma. En español o en lenguas con signos diacríticos, un término equivalente suele dividirse en más tokens, incrementando la latencia y el coste computacional relativo.
3. **Puntos ciegos de razonamiento superficial:** Los modelos cometen fallos desconcertantes al contar letras concretas dentro de una palabra, invertir cadenas o resolver acertijos ortográficos. No se debe a falta de inteligencia general, sino a que el modelo nunca "ve" las letras individuales: solo procesa identificadores de bloques numéricos preasignados.

El prompt normativo `P-02-001` disponible en el companion permite experimentar con esta conducta y observar de forma práctica cómo los tokens condicionan el razonamiento del modelo:

```prompt
[Rol] Eres un lingüista computacional especializado en la arquitectura interna y la tokenización de modelos de lenguaje (LLM).

[Contexto] Estamos examinando por qué los modelos fundacionales operan a nivel de subpalabras (tokens) en lugar de caracteres individuales o palabras de diccionario tradicionales.

[Instrucción] Realiza el siguiente análisis paso a paso:
1. Explica cómo un algoritmo de tipo Byte-Pair Encoding (BPE) descompondría en tokens los siguientes términos en español:
   - "anticonstitucionalmente"
   - "ciberseguridad"
   - "1984"
   - "código"
2. Explica por qué a un LLM le resulta complejo contar cuántas letras 'r' hay en la palabra "ferrocarril" sin ejecutar código.
3. Propón una estrategia mediante prompting o uso de herramientas para forzar al modelo a procesar texto con precisión de caracteres.

[Formato] Estructura la respuesta con encabezados claros para cada punto y una tabla resumen comparativa.
```

## 02.2 Embeddings

Una vez que el texto se fragmenta en identificadores numéricos discretos, el modelo debe transformar esos números en representaciones con significado computable. Esta tarea corresponde a la capa de **embeddings** (incrustaciones vectoriales).

Un embedding es un vector denso de números reales en un espacio continuo multidimensional (a menudo de entre 768 y más de 3.000 dimensiones). Cada dimensión captura características abstractas del significado y las relaciones contextuales aprendidas durante el entrenamiento.

📘 **Concepto — Espacio vectorial y similitud semántica.** En un espacio de embeddings, la cercanía geométrica equivale a similitud conceptual. Palabras o frases que comparten significado o contexto de uso ("médico" y "hospital", o "vulnerabilidad" y "parche") se sitúan en coordenadas muy próximas, medibles mediante operaciones matemáticas estándar como la distancia coseno o el producto escalar.

Esta propiedad convierte a los modelos de embeddings en el pilar operativo de las arquitecturas empresariales:

- **Búsqueda semántica:** Permite encontrar documentos relevantes basándose en la intención de la consulta y no únicamente en la coincidencia exacta de palabras clave.
- **Sistemas RAG (*Retrieval-Augmented Generation*):** Posibilita buscar fragmentos documentales privados en una base de datos vectorial para inyectarlos en el prompt del LLM en tiempo real.
- **Clasificación y deduplicación:** Agrupa y categoriza textos extensos comparando distancias vectoriales a gran velocidad y a una fracción del coste computacional de un modelo de generación completo.

## 02.3 Contexto y ventana de contexto

La **ventana de contexto** representa la capacidad de memoria inmediata de un modelo de lenguaje: el número máximo total de tokens (sumando la instrucción, los datos aportados, el historial previo y la respuesta que se va a generar) que la arquitectura puede procesar en una única inferencia.

El corazón de este proceso es el mecanismo de **autoatención** (*Self-Attention*), introducido por Vaswani et al. en la arquitectura Transformer:

- Cada token de la entrada proyecta tres vectores: una consulta (*Query*), una clave (*Key*) y un valor (*Value*).
- Mediante el cálculo del producto escalar entre consultas y claves, el modelo calcula una matriz de pesos de atención: determina cuánta importancia relativa debe otorgar cada palabra a todas las demás palabras de la secuencia para comprender su significado contextual exacto.

**Figura 2.1** resume el pipeline completo de inferencia que recorre la información desde la entrada del prompt hasta la generación del token de salida. Este diagrama muestra el flujo secuencial de transformación desde texto plano a probabilidades y el retorno autorregresivo.

`diagrams/cap-02-fig-01-pipeline-llm.mmd`

En los primeros modelos fundacionales, las ventanas de contexto estaban limitadas a unos pocos miles de tokens (2.048 en GPT-3). Avances recientes en optimización de kernels (como FlashAttention) y técnicas de codificación posicional han ampliado esta frontera hasta cientos de miles o millones de tokens.

Sin embargo, disponer de ventanas inmensas no resuelve todos los desafíos. Aparecen dos restricciones críticas:

1. **Coste y latencia crecientes:** Procesar documentos masivos incrementa directamente el tiempo de espera hasta el primer token generado y multiplica el coste de cada llamada.
2. **Fenómeno *Lost in the Middle*:** Numerosos estudios demuestran que los modelos tienden a recuperar y procesar con mayor precisión la información ubicada al principio y al final del contexto, mientras que los datos situados en el tercio central pueden pasar inadvertidos o sufrir degradación de atención.

## 02.4 Memoria

Existe un error conceptual muy extendido entre los usuarios noveles: creer que los LLMs "aprenden" o recuerdan lo hablado de una sesión a otra por sí mismos. En el nivel de su arquitectura básica, las APIs de los modelos de lenguaje son completamente **sin estado** (*stateless*).

Cada petición que recibe el modelo es procesada de forma independiente y aislada. Cuando conversas con un asistente y este parece recordar lo que dijiste hace tres minutos, no se debe a memoria biológica persistente: la aplicación cliente está concatenando todo el historial previo de mensajes y reenviándolo silenciosamente al modelo en cada nuevo turno.

En el diseño de sistemas profesionales se distinguen tres niveles de memoria:

- **Memoria en contexto (a corto plazo):** El historial de conversación inmediato contenido en la ventana de contexto de la llamada actual.
- **Memoria semántica y documental (a medio plazo):** Fragmentos recuperados mediante RAG desde bases de datos vectoriales en función de la consulta actual.
- **Memoria episódica y de perfil (a largo plazo):** Bases de datos relacionales o almacenes clave-valor donde se persisten hechos permanentes del usuario, preferencias o resúmenes de interacciones anteriores.

💡 **Consejo — Estrategia de compactación y poda de contexto.** En aplicaciones de soporte o asistentes conversacionales prolongados, acumular el historial de forma indiscriminada satura la ventana de contexto y encarece la factura operativa. La práctica recomendada consiste en implementar una ventana deslizante (conservar solo los últimos $N$ turnos) combinada con un subproceso periódico que sintetice los acuerdos y datos esenciales en un bloque de resumen conciso.

## 02.5 Herramientas (tool use)

El salto de un generador de texto pasivo a un motor de automatización operativa se produce con la incorporación de **llamadas a herramientas** (*Tool Calling* o *Function Calling*).

Un modelo de lenguaje, por diseño probabilístico, no puede realizar cálculos matemáticos complejos con fiabilidad absoluta, consultar cotizaciones bursátiles de hoy ni modificar registros en una base de datos interna. Las herramientas resuelven esta limitación dotando al modelo de "manos y ojos" en el mundo exterior.

El ciclo de ejecución de una llamada a herramientas sigue cuatro pasos:

1. **Definición de interfaz:** El programador suministra al modelo, junto al prompt, un esquema formal (habitualmente en formato JSON Schema) que describe las funciones disponibles, sus parámetros y su propósito.
2. **Decisión del modelo:** Cuando el modelo detecta que para responder a la petición del usuario necesita información externa o una acción concreta, interrumpe la generación textual normal y emite un objeto estructurado que especifica la función elegida y los argumentos exactos.
3. **Ejecución anfitriona:** El software anfitrión (tu aplicación o script) recibe la solicitud estructurada, ejecuta la función en el entorno real (una consulta SQL, una llamada API, un cálculo en Python) y captura el resultado.
4. **Respuesta final fundamentada:** El resultado devuelto por la herramienta se inyecta como un nuevo mensaje en el contexto del modelo, el cual sintetiza la respuesta final para el usuario apoyándose en datos verificados.

## 02.6 MCP: introducción

A medida que el ecosistema de herramientas creció, surgió un problema de integración clásico: cada proveedor de modelos y cada plataforma definían su propio formato propietario para declarar y conectar herramientas. Construir conectores personalizados para cada combinación de modelo y base de datos resultaba insostenible.

Para resolver esta fragmentación ha emergido el estándar abierto **Model Context Protocol (MCP)**, publicado por Anthropic en noviembre de 2024, adoptado con rapidez por la industria y donado en diciembre de 2025 a la Agentic AI Foundation, bajo el paraguas de la Linux Foundation.

MCP actúa como el equivalente al conector USB-C o al protocolo *Language Server Protocol* (LSP) en desarrollo de software:

- Establece una arquitectura estándar cliente-servidor donde una aplicación anfitriona (el cliente MCP, como un entorno de desarrollo o un agente) puede comunicarse con múltiples servidores MCP independientes mediante transporte local (stdio) o remoto (*Streamable HTTP*, que desde la revisión 2025-03-26 de la especificación sustituye al transporte HTTP+SSE original, hoy obsoleto).
- Cada servidor MCP expone tres tipos estandarizados de capacidades: **Recursos** (datos legibles como archivos o logs), **Herramientas** (funciones ejecutables con efectos secundarios) y **Prompts** (plantillas contextualizadas prediseñadas).

El Capítulo 13 profundizará en el despliegue práctico de servidores MCP y su integración en pipelines de automatización empresarial.

## 02.7 Agentes: introducción

Cuando combinamos un modelo de lenguaje capaz de razonar, acceso a memoria estructurada y un catálogo de herramientas dentro de un bucle de ejecución iterativo, obtenemos un **agente de IA**.

A diferencia de una simple llamada de pregunta-respuesta, un agente opera con autonomía orientada a objetivos:

1. **Percibe:** Recibe una meta de alto nivel y el estado actual de su entorno.
2. **Planifica:** Descompone el problema en subtareas mediante patrones de razonamiento deliberado (como el patrón ReAct: razonamiento, acción y observación).
3. **Actúa:** Invoca herramientas para recopilar datos o modificar el entorno.
4. **Evalúa y adapta:** Observa los resultados intermedios. Si una consulta falla o produce un resultado inesperado, replantea su estrategia y prueba un enfoque alternativo hasta alcanzar la meta o requerir confirmación humana.

⚠ **Error:** Asumir que un agente puede dejarse operar en bucle abierto sin supervisión ni barreras de contención. Los agentes requieren presupuestos máximos de iteración, límites de coste, políticas de permisos de solo lectura por defecto y puntos obligatorios de aprobación humana (*Human-in-the-Loop*) antes de ejecutar acciones irreversibles. El Capítulo 14 desarrollará los patrones arquitectónicos completos para el diseño y control de agentes fiables.

---

## Cierre

### 📝 Resumen

- Los LLMs procesan secuencias numéricas de subpalabras llamadas tokens; esta división determina el coste, la latencia y los puntos ciegos en tareas ortográficas directas.
- Los embeddings proyectan conceptos a un espacio vectorial continuo donde la cercanía geométrica equivale a similitud semántica, permitiendo la búsqueda y el patrón RAG.
- El mecanismo de autoatención permite a cada token ponderar dinámicamente a todos los demás en la ventana de contexto, pero exige vigilar costes y el fenómeno *Lost in the Middle*.
- Las APIs de los modelos son sin estado (*stateless*); la memoria conversacional se construye artificialmente reenviando el historial estructurado o consultando almacenes externos.
- Las llamadas a herramientas (*tool use*), el estándar MCP y los agentes transforman al modelo de un conversador aislado en un motor de orquestación y resolución de problemas.

### ⚠ Errores frecuentes (síntesis)

| Problema | Causa | Corrección |
|---|---|---|
| Tratar de forzar al modelo a contar caracteres o invertir textos sin herramientas | Procesamiento a nivel de subpalabras (tokens) sin acceso directo a caracteres | Invocar un intérprete de código o dividir explícitamente el texto en caracteres |
| Suponer que el modelo conserva memoria entre sesiones independientes de API | Arquitectura sin estado (*stateless*) del modelo de inferencia | Implementar persistencia de historial o almacenamiento de perfil en base de datos externa |
| Inyectar cientos de páginas de contexto asumiendo que nada se perderá | Degradación de atención en posiciones intermedias (*Lost in the Middle*) | Colocar las instrucciones críticas al final y estructurar los datos mediante RAG previo |
| Otorgar a un agente permisos de escritura o borrado sin supervisión | Bucle autónomo sin salvaguardas (*guardrails*) | Exigir confirmación humana (*Human-in-the-Loop*) para cualquier operación con impacto irreversible |

### 💡 Buenas prácticas

- Mide el consumo con el tokenizador del proveedor que vayas a usar: Tiktoken solo es exacto para modelos de OpenAI; para Claude utiliza el endpoint de recuento de tokens de la API de Anthropic y para Gemini el método `countTokens`.
- Define esquemas JSON estrictos con descripciones semánticas claras al exponer herramientas a un modelo de lenguaje.
- Utiliza modelos ligeros para tareas de extracción o resumen intermedio antes de alimentar al modelo principal.
- Adopta el estándar MCP para evitar construir integraciones punto a punto que generen deuda técnica a largo plazo.

### ✏ Ejercicios

1. Utiliza el prompt normativo `P-02-001` en tu asistente habitual y analiza las diferencias en la descomposición en tokens de palabras compuestas técnicas frente a palabras comunes. *(Pauta de solución: revisa la explicación del algoritmo BPE en la sección 02.1).*
2. Diseña sobre papel el esquema JSON de una herramienta hipotética que permita a un modelo consultar el estado de una orden de compra en un sistema ERP. Define nombre, descripción, parámetros requeridos y tipos de datos. *(Pauta de solución: sigue el ciclo de cuatro pasos de la sección 02.5).*
3. Abre el archivo `diagrams/cap-02-fig-01-pipeline-llm.mmd` y rastrea mentalmente qué ocurre entre la capa de autoatención y la selección final del token. *(Pauta de solución: contrasta el flujo con el modelado autorregresivo y el muestreo por temperatura descritos en la sección 01.2).*

### 🧪 Laboratorio relacionado

- Las capacidades de integración de herramientas y gestión de contexto estudiadas en este capítulo se aplicarán de forma práctica en el Laboratorio 2 (Arquitecto Cloud, Parte VIII) y el Laboratorio 7 (DevOps con agentes, Parte VIII).

### 📚 Bibliografía

- Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. Transactions of the Association for Computational Linguistics, 12, 157–173.
- Mikolov, T., Chen, K., Corrado, G., & Dean, J. (2013). *Efficient Estimation of Word Representations in Vector Space*. arXiv preprint arXiv:1301.3781.
- Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017). *Attention Is All You Need*. Advances in Neural Information Processing Systems, 30.
- Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2022). *ReAct: Synergizing Reasoning and Acting in Language Models*. arXiv preprint arXiv:2210.03629.

### 📖 Documentación oficial

- Model Context Protocol — Especificación oficial (transportes, revisión 2025-03-26): <https://modelcontextprotocol.io/specification/2025-03-26/basic/transports> — consultado 2026-10-17
- Anthropic — Donating the Model Context Protocol and establishing the Agentic AI Foundation: <https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation> — consultado 2026-10-17
- OpenAI Documentation — Function Calling and Tool Use Guide: <https://platform.openai.com/docs/guides/function-calling> — consultado 2026-07-30

<!-- Conexión narrativa: comprendida la arquitectura y los mecanismos que operan bajo el capó de los LLMs, el Capítulo 3 aborda el factor determinante para el éxito profesional: la mentalidad de trabajo, transitando de una postura pasiva de consumidor a una disciplina activa de creador y arquitecto. -->
