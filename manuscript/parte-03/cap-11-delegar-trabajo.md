---
capitulo: 11
titulo: "Delegar trabajo"
parte: "Parte III. Modelo de Competencias"
estado: borrador          # borrador | revision-tecnica | revision-editorial | publicado
version: 1.0
acto: "Trabajar"        # Comprender | Trabajar | Organizar | Aplicar | Gobernar
---

# Capítulo 11. Delegar trabajo

El Capítulo 10 trató la colaboración: trabajar con el modelo turno a turno, con tu participación en cada paso. Delegar es otra cosa. Cuando delegas, el modelo produce el resultado con poca o ninguna intervención tuya, y tu papel pasa de participar a encargar y comprobar. Este capítulo plantea cuándo conviene dar ese paso, cuándo no y qué riesgos asumes al darlo.

## Ficha del capítulo

| Campo | Contenido |
|---|---|
| 🎯 Objetivos | 1. Evaluar si una tarea es delegable según el coste de verificarla, el impacto de un error y su reversibilidad. 2. Elegir un nivel de delegación adecuado, desde la sugerencia hasta la ejecución supervisada por excepciones. 3. Redactar un encargo de delegación con criterios de aceptación, límites y formato de informe. 4. Identificar las tareas que no deben delegarse por responsabilidad, verificabilidad, irreversibilidad o normativa. 5. Diseñar controles frente a la complacencia, la pérdida de habilidades y la deriva silenciosa de la calidad. |
| ⏱ Duración estimada | 1,0 h lectura + 1,0 h práctica |
| 📊 Nivel | Intermedio |
| 📋 Requisitos previos | Capítulos 03, 09 y 10 |
| 🧭 Competencias desarrolladas | Competencia 6 — Delegar trabajo: decidir qué encargar a la IA, en qué grado y con qué controles. Primer paso hacia Automatizar (Capítulos 13 y 14) |
| 🛠 Herramientas utilizadas | Tu herramienta principal; una hoja de cálculo para el inventario de tareas. |
| 📦 Recursos descargables | `prompts/cap-11/P-11-001-encargo-delegacion.md` · `prompts/cap-11/P-11-002-inventario-delegable.md` · `templates/ficha-delegacion.md` · `diagrams/cap-11-fig-01-decision-delegar.mmd` · [Soluciones](../../exercises/cap-11/soluciones.md) |

---

En el Capítulo 3 se presentó el marco de *AI Fluency* de Dakan y Feller, cuya primera competencia es precisamente **delegar**: decidir qué trabajo hace la IA y cuál haces tú. Ese marco distingue además tres formas de interacción —automatización, aumento y agencia— según cuánto decide el sistema por su cuenta. Este capítulo convierte esa competencia en un método.

La investigación sobre automatización ofrece una idea útil desde hace décadas. Parasuraman, Sheridan y Wickens (2000) propusieron que la pregunta no es «¿automatizamos esta tarea?», sino «¿qué funciones automatizamos y en qué grado?». Entre la ejecución manual y la automatización completa hay niveles intermedios: el sistema sugiere y la persona decide; el sistema decide y la persona puede vetar; el sistema actúa e informa después. Delegar en la IA es elegir uno de esos niveles para cada tarea.

## 11.1 Qué delegar

Tres preguntas deciden si una tarea es buena candidata a la delegación:

1. **¿Verificar cuesta menos que hacer?** Si comprobar el resultado exige casi tanto esfuerzo como producirlo, delegar ahorra poco. Si basta un vistazo o una comprobación automática, delegar compensa. Resumir un documento que tú no has leído es caro de verificar; reformatear una tabla es barato.
2. **¿Qué pasa si el resultado es erróneo y nadie lo detecta?** Un error en un borrador interno tiene un coste bajo. Un error en una comunicación a clientes, en un cálculo de nóminas o en un cambio en producción, no.
3. **¿Se puede deshacer?** Las acciones reversibles —un borrador, una propuesta, un cambio en una rama de pruebas— admiten más delegación que las irreversibles, como enviar, borrar, pagar o publicar.

A estas tres preguntas se añade lo que el Capítulo 3 llamó **frontera irregular**: la tarea debe estar dentro de lo que el modelo hace bien según **tus propias mediciones**, no según tu impresión. Una tarea que el modelo resolvió bien una vez no está demostrada; una que resolvió bien en veinte casos representativos, con un criterio claro, empieza a estarlo.

Con esas respuestas puedes elegir un **nivel de delegación**:

| Nivel | Qué hace la IA | Qué haces tú | Adecuado para |
|---|---|---|---|
| 1. Sugerencia | Propone opciones | Decides y ejecutas | Decisiones con criterio propio o responsabilidad |
| 2. Borrador | Produce un resultado completo | Lo revisas entero antes de usarlo | Textos y análisis con consecuencias moderadas |
| 3. Ejecución con muestreo | Produce resultados en volumen | Revisas una muestra y todos los casos marcados | Tareas repetitivas, medidas y de bajo impacto por unidad |
| 4. Ejecución por excepciones | Actúa e informa | Intervienes solo cuando el sistema avisa o un control falla | Tareas estables, reversibles y con controles automáticos |

**Figura 11.1** resume el razonamiento para elegir el nivel. Este diagrama muestra cómo las preguntas sobre responsabilidad, verificabilidad, reversibilidad y frontera medida conducen a un nivel de delegación.

`diagrams/cap-11-fig-01-decision-delegar.mmd`

Las tareas que mejor se delegan comparten rasgos: están bien definidas, se repiten, su resultado es fácil de comprobar y un error ocasional se detecta y se corrige sin daño. Primeros borradores, transformaciones de formato, clasificaciones con revisión por muestreo, extracción de datos con validación y preparación de material que después revisa una persona son ejemplos habituales.

Para delegar bien no basta con elegir la tarea: hay que **encargarla** bien. Un encargo de delegación se parece al *brief* del Capítulo 8, pero añade lo que necesita una tarea que no vas a supervisar paso a paso: criterios de aceptación, cuándo detenerse y preguntar, y cómo informar de lo hecho. El prompt `P-11-001` reúne esos elementos:

```prompt
[Rol] Ejecutas una tarea delegada. Trabajas sin supervisión continua, así que debes informar con precisión de lo que haces y de lo que no puedes hacer.

[Instrucción] [Describe la tarea con un verbo concreto]

[Contexto y datos]
"""
[Brief del proyecto y material necesario. Datos ficticios o autorizados.]
"""

[Entregable] [Qué debes entregar exactamente y en qué formato]

[Criterios de aceptación]
1. [Criterio comprobable]
2. [Criterio comprobable]

[Límites] No hagas: [acciones excluidas]. Detente y pregunta si: [situaciones que requieren decisión humana, por ejemplo datos contradictorios o casos fuera del alcance].

[Informe] Al terminar, añade un informe con: qué has hecho, supuestos que has tomado, casos que has dejado sin resolver o marcado para revisión humana y criterios de aceptación que no has podido comprobar.
```

**Resultado comentado.** El apartado de **límites** es el que distingue una delegación de una simple petición: define dónde termina la autonomía del modelo. El **informe** final no sustituye tu comprobación, pero la dirige hacia los casos marcados y los supuestos tomados, como la guía de revisión del Capítulo 10. Si el informe nunca marca nada para revisión, desconfía: o la tarea es trivial o los límites no están funcionando.

## 11.2 Qué no delegar

Algunas tareas no deben delegarse, o solo deben delegarse al nivel de sugerencia, por mucho que el modelo pueda realizarlas. Cinco criterios las identifican:

- **Responsabilidad sobre personas.** Decisiones que afectan a derechos, oportunidades o bienestar de personas concretas: contratar, evaluar el rendimiento, conceder o denegar un servicio, sancionar. La responsabilidad no se delega con la tarea.
- **Lo que no puedes verificar.** Si no tienes conocimiento suficiente para detectar un error, no puedes supervisar la delegación. Primero aprende o busca a quien pueda revisar; después delega.
- **Lo irreversible sin control previo.** Enviar, publicar, borrar, pagar o modificar sistemas en producción exige una aprobación humana o un control equivalente antes de ejecutarse, como advertía el Capítulo 2 para los agentes.
- **Lo que depende de la relación o de la confianza.** Comunicar una mala noticia, disculparse, negociar un conflicto o dar una condolencia. Un borrador puede ayudar, pero el mensaje debe ser tuyo.
- **Lo que quieres aprender.** El Capítulo 3 mostró con el estudio de Bastani et al. (2025) que delegar el razonamiento puede reducir el aprendizaje. Si la tarea es tu oportunidad de desarrollar una habilidad, delegarla tiene un coste que no aparece en el ahorro de tiempo.

📘 **Concepto — La normativa también limita la delegación.** En la Unión Europea, el Reglamento General de Protección de Datos reconoce en su artículo 22 el derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado que produzca efectos jurídicos o afecte significativamente a una persona, salvo excepciones. El Reglamento de Inteligencia Artificial (Reglamento (UE) 2024/1689) clasifica como de alto riesgo, entre otros, determinados usos en empleo, educación y acceso a servicios esenciales, y les impone obligaciones específicas, incluida la supervisión humana. No necesitas ser especialista para aplicar la regla práctica: si una tarea decide algo importante sobre una persona, consulta con quien conozca la normativa antes de delegarla. El Capítulo 28 desarrolla este marco.

El prompt `P-11-002` ayuda a hacer un inventario de tus tareas y a clasificarlas con estos criterios:

```prompt
[Rol] Analizas puestos de trabajo para identificar qué tareas pueden delegarse en asistentes de IA y en qué grado.

[Instrucción] Clasifica las tareas de la lista delimitada abajo según su potencial de delegación.

[Datos]
"""
[Lista de tareas habituales, con frecuencia aproximada y una línea de descripción de cada una]
"""

[Formato] Tabla con: tarea, coste de verificar (bajo/medio/alto), impacto de un error no detectado (bajo/medio/alto), reversible (sí/no), afecta a decisiones sobre personas (sí/no), nivel de delegación propuesto (1–4 o «no delegar») y motivo en una frase.

[Restricciones] Si una tarea afecta a decisiones sobre personas o es irreversible, no propongas un nivel superior a 2. Si te falta información para valorar un criterio, márcalo como «por determinar» en lugar de suponerlo.
```

**Resultado comentado.** La clasificación es una propuesta: los valores de coste de verificación e impacto dependen de tu contexto, que el modelo solo conoce por la descripción. Revisa especialmente las tareas marcadas con niveles 3 o 4. Antes de delegarlas, cada una necesita una medición propia que confirme que está dentro de la frontera.

## 11.3 Riesgos de la delegación

Delegar bien una tarea no elimina sus riesgos: los transforma. La investigación sobre automatización documentó hace décadas los principales, y todos reaparecen con la IA generativa.

**Complacencia.** El Capítulo 3 explicó que la confianza en un sistema automatizado reduce la vigilancia (Parasuraman y Manzey, 2010). En la delegación, el efecto es acumulativo: cuantas más veces acierta el modelo, menos atención prestas a la revisión, justo cuando un error es más difícil de esperar. El muestreo con criterios fijos, y no según cómo te parezca el resultado, contrarresta esta tendencia.

**Pérdida de habilidades.** Bainbridge (1983) describió las «ironías de la automatización»: cuanto más se automatiza una tarea, menos practican las personas las habilidades que necesitan para supervisarla y para intervenir cuando el sistema falla, que es precisamente cuando más se necesitan. Si delegas siempre la redacción de un tipo de informe, con el tiempo te costará detectar si un informe es bueno. Mantener una parte del trabajo en manual, aunque sea pequeña, conserva la capacidad de juicio.

**Errores a escala.** Una persona que se equivoca lo hace en un caso. Un proceso delegado mal configurado se equivoca en todos los casos que procesa hasta que alguien lo detecta. Cuanto mayor es el volumen, más importa la detección temprana: revisar los primeros resultados con detalle y mantener el muestreo después.

**Deriva silenciosa.** Los proveedores actualizan sus modelos y sus productos (Capítulo 6). Una tarea delegada que funcionaba en marzo puede degradarse en junio sin que nada en tu proceso haya cambiado. Un pequeño conjunto de casos de prueba con resultados conocidos, que vuelves a ejecutar periódicamente y tras cada cambio del proveedor, detecta esa deriva. El Capítulo 12 lo desarrolla.

**Vacío de responsabilidad.** Cuando un resultado delegado falla, debe estar claro quién respondía de él. «Lo hizo la IA» no es una respuesta aceptable para un cliente, un auditor ni un tribunal. Cada tarea delegada necesita una persona responsable.

La [ficha de delegación](../../templates/ficha-delegacion.md) recoge en una página los controles de cada tarea delegada: responsable, nivel, criterios de aceptación, tamaño y frecuencia del muestreo, casos de prueba para detectar deriva, parte del trabajo que se mantiene en manual y cómo se revierte si algo falla.

⚠ **Error — Medir el ahorro sin medir la revisión.** El ahorro de una tarea delegada es el tiempo que tardabas en hacerla menos el tiempo que tardas en encargarla, revisarla y corregirla. Si solo mides lo primero, cualquier delegación parece rentable. El Capítulo 3 ya mostró, con el estudio de Becker et al. (2025), que la sensación de ir más rápido no es una medición.

---

## Cierre

### 📝 Resumen

- Delegar es elegir un nivel de autonomía para cada tarea: sugerencia, borrador, ejecución con muestreo o ejecución por excepciones.
- Una tarea es buena candidata si verificar cuesta menos que hacer, si un error no detectado tiene un impacto bajo, si es reversible y si está dentro de la frontera medida con tus propios casos.
- Un encargo de delegación añade al *brief* criterios de aceptación, límites claros y un informe final que dirige la revisión.
- No delegues decisiones con responsabilidad sobre personas, lo que no puedes verificar, lo irreversible sin control previo, lo que depende de la relación o lo que quieres aprender. La normativa europea limita además las decisiones automatizadas sobre personas.
- Los riesgos de la delegación son la complacencia, la pérdida de habilidades, los errores a escala, la deriva silenciosa y el vacío de responsabilidad. Cada tarea delegada necesita una persona responsable y controles explícitos.

### ⚠ Errores frecuentes (síntesis)

| Problema | Causa | Corrección |
|---|---|---|
| Delegar una tarea que cuesta tanto verificar como hacer | No comparar coste de verificación y de producción | Aplicar la primera pregunta de 11.1 antes de delegar |
| Un error se repite en cientos de casos | Delegación en volumen sin revisión inicial ni muestreo | Revisar a fondo los primeros resultados y mantener un muestreo fijo |
| La calidad baja sin que cambie nada en el proceso | Deriva por actualizaciones del proveedor | Casos de prueba periódicos con resultados conocidos |
| Nadie sabe quién responde de un fallo | Tarea delegada sin responsable | Asignar una persona responsable en la ficha de delegación |
| La revisión se vuelve un trámite | Complacencia tras muchos aciertos | Muestreo con criterios fijos, no según la impresión |
| El equipo ya no sabe hacer la tarea sin la IA | Pérdida de habilidades | Mantener una parte del trabajo en manual |

### 💡 Buenas prácticas

- Empieza cada delegación en el nivel 2 y sube de nivel solo con mediciones propias.
- Escribe límites explícitos: qué no puede hacer el modelo y cuándo debe detenerse y preguntar.
- Pide siempre un informe final con supuestos y casos marcados para revisión.
- Mantén una ficha de delegación por cada tarea que delegues de forma recurrente.
- Revisa cada trimestre el nivel de delegación de tus tareas: algunas pueden subir y otras deben bajar.

### ✏ Ejercicios

1. **Inventario.** Enumera entre diez y quince tareas de tu trabajo con su frecuencia. Clasifícalas con `P-11-002` y revisa la propuesta. Corrige al menos dos valoraciones con información que el modelo no tenía y explica por qué.
2. **Encargo.** Elige una tarea clasificada en nivel 2 o 3 y redacta su encargo con `P-11-001`. Ejecútalo con tres casos ficticios, uno de ellos diseñado para activar un límite («detente y pregunta si…»). Comprueba si el informe final refleja correctamente lo ocurrido.
3. **Lo que no se delega.** Elige una tarea del inventario que no deba delegarse y justifícalo con los criterios de 11.2. Propón qué parte, si alguna, podría delegarse en el nivel 1 (sugerencia) sin trasladar la responsabilidad.
4. **Ficha de delegación.** Completa la ficha de delegación para la tarea del ejercicio 2. Define un muestreo concreto, cinco casos de prueba para detectar deriva y la parte del trabajo que mantendrás en manual.

Ejemplos de respuesta y criterios de aceptación: [soluciones del Capítulo 11](../../exercises/cap-11/soluciones.md).

### 🧪 Laboratorio relacionado

- Laboratorio 3 (Analista SOC, Parte VIII): aplica los niveles de delegación al triaje de alertas de seguridad, donde la frontera entre lo que se automatiza y lo que decide una persona es crítica.

### 📚 Bibliografía

- Bainbridge, L. (1983). Ironies of Automation. *Automatica*, 19(6), 775–779. <https://doi.org/10.1016/0005-1098(83)90046-8>.
- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *Proceedings of the National Academy of Sciences*, 122(26), e2422633122.
- Becker, J., Rush, N., Barnes, E., & Rein, D. (2025). *Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity*. arXiv:2507.09089 (prepublicación).
- Parasuraman, R., & Manzey, D. H. (2010). Complacency and bias in human use of automation: An attentional integration. *Human Factors*, 52(3), 381–410.
- Parasuraman, R., Sheridan, T. B., & Wickens, C. D. (2000). A model for types and levels of human interaction with automation. *IEEE Transactions on Systems, Man, and Cybernetics — Part A*, 30(3), 286–297. <https://doi.org/10.1109/3468.844354>.

### 📖 Documentación oficial

- Anthropic — AI Fluency: Framework & Foundations: <https://www.anthropic.com/ai-fluency> — consultado 2026-12-08
- EUR-Lex — Reglamento (UE) 2016/679 (Reglamento General de Protección de Datos): <https://eur-lex.europa.eu/eli/reg/2016/679/oj> — consultado 2026-12-08
- EUR-Lex — Reglamento (UE) 2024/1689 (Reglamento de Inteligencia Artificial): <https://eur-lex.europa.eu/eli/reg/2024/1689/oj> — consultado 2026-12-08

Has decidido qué delegar y con qué controles. El Capítulo 12 desarrolla la pieza que sostiene todo lo anterior: cómo evaluar los resultados de forma sistemática.
