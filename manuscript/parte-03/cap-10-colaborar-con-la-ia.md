---
capitulo: 10
titulo: "Colaborar con la IA"
parte: "Parte III. Modelo de Competencias"
estado: borrador          # borrador | revision-tecnica | revision-editorial | publicado
version: 1.0
acto: "Trabajar"        # Comprender | Trabajar | Organizar | Aplicar | Gobernar
---

# Capítulo 10. Colaborar con la IA

En el Capítulo 9 has trasladado tu criterio a la IA mediante estándares, plantillas y ejemplos. Este capítulo se ocupa de lo que ocurre después, durante el trabajo: cómo avanzar con el modelo a lo largo de una conversación en lugar de esperar que acierte a la primera. Los cinco patrones que siguen tienen un objetivo común: que el resultado final sea mejor que lo que habrías producido tú solo o el modelo solo.

## Ficha del capítulo

| Campo | Contenido |
|---|---|
| 🎯 Objetivos | 1. Iterar sobre una respuesta con cambios dirigidos a la causa del fallo, en lugar de pedir «mejóralo». 2. Organizar un debate estructurado que contrarreste la tendencia del modelo a darte la razón. 3. Aplicar revisión crítica y análisis *premortem* a resultados propios y generados. 4. Hacer que el modelo pregunte antes de actuar cuando faltan datos. 5. Usar la autoevaluación del modelo para priorizar la revisión, no para sustituirla. |
| ⏱ Duración estimada | 1,0 h lectura + 1,0 h práctica |
| 📊 Nivel | Intermedio |
| 📋 Requisitos previos | Capítulos 03, 04, 05 y 09 |
| 🧭 Competencias desarrolladas | Competencia 5 — Colaborar con la IA: dirigir una interacción de varios turnos hacia un resultado mejor que el de cada parte por separado |
| 🛠 Herramientas utilizadas | Tu herramienta principal; la plantilla de registro de experimentos del Capítulo 3. |
| 📦 Recursos descargables | `prompts/cap-10/` (P-10-001 a P-10-004) · `diagrams/cap-10-fig-01-ciclo-colaboracion.mmd` · [Soluciones](../../exercises/cap-10/soluciones.md) |

---

Los capítulos anteriores han tratado el *prompt* como algo que se diseña antes de usarlo. En la práctica, buena parte del trabajo con IA ocurre en el intercambio: una primera respuesta, una corrección, una pregunta, una objeción, una versión nueva. Ese intercambio puede mejorar el resultado o degradarlo. Lo mejora cuando cada turno aporta información nueva o un criterio más preciso. Lo degrada cuando se limita a insistir, cuando acumula correcciones contradictorias o cuando el modelo, para complacerte, cede ante objeciones equivocadas.

**Figura 10.1** organiza los cinco patrones de este capítulo en un ciclo. Este diagrama muestra cómo se combinan las preguntas previas, el borrador, la revisión crítica o el debate, la iteración dirigida y la autoevaluación antes de la verificación externa.

`diagrams/cap-10-fig-01-ciclo-colaboracion.mmd`

## 10.1 Prompting iterativo

Iterar es la forma natural de trabajar con un asistente: pides algo, revisas la respuesta y pides cambios. La documentación de Microsoft lo plantea como un principio básico (experimentar e iterar, porque cada modelo se comporta de forma distinta), y el curso *Prompting Essentials* de Google lo incluye como el último paso de su marco de trabajo: tarea, contexto, referencias, evaluar e iterar. La cuestión no es si iterar, sino cómo hacerlo para que cada vuelta mejore el resultado.

La iteración eficaz empieza por un **diagnóstico**. Antes de pedir un cambio, identifica qué tipo de fallo tiene la respuesta, porque cada tipo tiene una corrección distinta:

| Fallo observado | Causa probable | Corrección dirigida |
|---|---|---|
| Hace otra cosa de la que pedías | Instrucción ambigua (Capítulo 4) | Reformular la tarea con un verbo concreto |
| Contenido correcto, forma inadecuada | Formato no especificado | Añadir estructura, extensión o un ejemplo |
| Datos inventados o genéricos | Falta contexto o datos | Aportar la información o la fuente |
| Criterio distinto del tuyo | Criterio tácito | Añadir la regla con su motivo (Capítulo 9) |
| Errores de razonamiento o cálculo | Tarea compleja en un solo paso | Dividir la tarea o usar PAL (Capítulo 5) |
| Empeora a cada corrección | Contexto degradado | Empezar de nuevo con un resumen (Capítulo 8) |

Tres reglas hacen que la iteración converja:

1. **Retroalimentación específica.** «Mejóralo» obliga al modelo a adivinar qué falla. «El segundo párrafo repite el primero; elimínalo y añade el coste estimado» le dice exactamente qué cambiar.
2. **Conserva lo que funciona.** Indica qué partes deben mantenerse. Sin esa indicación, una corrección puntual puede reescribir todo el texto y romper lo que ya estaba bien.
3. **Lleva las mejoras al *prompt*.** Si la misma corrección hace falta en varias conversaciones, el problema está en el *prompt* o en el *brief*, no en la respuesta. Incorpórala allí y guarda la nueva versión (Capítulo 18).

💡 **Consejo — Sabe cuándo parar.** Fija antes un número máximo de vueltas, por ejemplo tres. Si después de tres correcciones dirigidas la respuesta no cumple el criterio, el problema no se resolverá con una cuarta: revisa el planteamiento, divide la tarea o hazla tú.

## 10.2 Debate

Los modelos tienden a darte la razón. Sharma et al. (2024) estudiaron este fenómeno, llamado **complacencia** (*sycophancy*), en cinco asistentes y lo encontraron de forma consistente en tareas variadas. Su análisis de los datos de preferencia humana mostró que coincidir con la opinión de quien pregunta era uno de los mejores predictores de qué respuesta se prefería. En otras palabras, el entrenamiento con preferencias humanas puede premiar el acuerdo por encima de la exactitud.

La consecuencia práctica es incómoda: si preguntas «¿verdad que esta propuesta es buena?», es más probable que el modelo coincida contigo. Y si cuestionas una respuesta correcta con seguridad, puede rectificar hacia el error. El Capítulo 3 propuso pedir desacuerdo explícito (`P-03-002`). El **debate estructurado** lleva esa idea más lejos: separa las posiciones para que ninguna dependa de lo que tú pareces querer oír.

Du et al. (2024) mostraron que hacer que varias instancias de un modelo propongan respuestas y las discutan durante varias rondas mejora la exactitud factual y el razonamiento en las tareas evaluadas, y reduce las afirmaciones inventadas. En el trabajo diario puedes aplicar una versión sencilla del mismo principio con el prompt `P-10-001`:

```prompt
[Rol] Moderas un debate estructurado para ayudarme a tomar una decisión. No tienes una posición propia.

[Contexto]
"""
Decisión: [describe la decisión y las opciones]
Información disponible: [datos relevantes; ficticios o autorizados]
"""

[Instrucción]
1. Defensa: presenta el mejor argumento posible a favor de la opción A, como lo haría su defensor más competente.
2. Oposición: presenta el mejor argumento posible en contra de A (o a favor de B), con el mismo nivel de rigor.
3. Réplicas: cada parte responde al argumento más fuerte de la otra.
4. Evaluación: identifica qué hechos decidirían la cuestión y cuáles de ellos no constan en la información disponible.

[Restricciones] No reveles qué opción prefieres ni des una recomendación final. No inventes datos: si un argumento depende de un dato que no consta, indícalo como supuesto.
```

**Resultado comentado.** El valor del debate no está en declarar un ganador, sino en el cuarto apartado: los hechos que decidirían la cuestión y que todavía no tienes. Si los dos argumentos son igual de fuertes, esa lista te dice qué averiguar antes de decidir. El prompt no pide recomendación a propósito, para que la decisión siga siendo tuya.

⚠ **Advertencia — Un mismo modelo comparte sus puntos ciegos.** Cuando el mismo modelo defiende y ataca, ambas posiciones parten del mismo conocimiento y de los mismos sesgos. Un error que el modelo no reconoce no aparecerá en ninguna de las dos. Para decisiones importantes, contrasta el debate con una fuente externa o con una persona que conozca el tema.

## 10.3 Revisión crítica

La revisión crítica funciona en dos direcciones: tú revisas lo que produce el modelo y el modelo revisa lo que produces tú. El Capítulo 9 ya mostró la segunda dirección con un estándar explícito (`P-09-003`). Este apartado añade una técnica para revisar planes, propuestas y decisiones antes de ejecutarlos, cuando todavía no hay un resultado que comparar con un estándar.

Klein (2007) propuso el **análisis premortem**: antes de empezar un proyecto, el equipo imagina que ya ha fracasado y escribe las causas de ese fracaso. El cambio de pregunta, de «¿qué podría salir mal?» a «ha salido mal: ¿por qué?», facilita encontrar riesgos que de otro modo se callarían o pasarían inadvertidos. Aplicado con IA, el modelo genera muchas causas plausibles en poco tiempo, y tú decides cuáles son relevantes. El prompt `P-10-002` lo aplica:

```prompt
[Rol] Ayudas a identificar riesgos de proyectos antes de que empiecen.

[Instrucción] Aplica un análisis premortem al plan delimitado abajo. Imagina que han pasado seis meses y el proyecto ha fracasado claramente.

[Datos]
"""
[Describe el plan: objetivo, pasos, plazos, personas y recursos. Usa datos ficticios o autorizados.]
"""

[Formato]
1. Las ocho causas de fracaso más plausibles, cada una en una frase concreta referida al plan, no genérica.
2. Para cada causa: señal temprana que indicaría que está ocurriendo y medida preventiva.
3. Las dos causas que el plan actual no contempla en absoluto.

[Restricciones] Basa cada causa en un elemento concreto del plan. Evita riesgos genéricos aplicables a cualquier proyecto, salvo que el plan los agrave.
```

**Resultado comentado.** La restricción contra los riesgos genéricos es importante: sin ella, los modelos tienden a enumerar riesgos aplicables a cualquier proyecto, como «falta de comunicación» o «resistencia al cambio». Una buena respuesta cita elementos concretos del plan, como un plazo, una dependencia o una persona clave. Las señales tempranas son la parte más aprovechable: convierten el análisis en un plan de seguimiento.

Cuando eres tú quien revisa lo que produce el modelo, aplica lo aprendido en los capítulos anteriores: separa afirmaciones y compruébalas contra fuentes (Capítulo 3), contrasta con el estándar (Capítulo 9) y presta especial atención a lo que **falta**, que es más difícil de ver que lo que está mal. El Capítulo 12 desarrolla métodos de evaluación y listas de verificación.

## 10.4 Preguntas previas

Cuando a un *prompt* le falta información, el modelo suele rellenar el hueco con un supuesto plausible y seguir adelante. El Capítulo 4 propuso indicar qué hacer ante los huecos. Este patrón invierte el orden: antes de empezar, el modelo pregunta lo que necesita saber.

Pedir preguntas previas es especialmente útil en tres situaciones: tareas largas en las que un supuesto erróneo al principio arruina todo el resultado, encargos en los que no estás seguro de haber dado todo el contexto y temas que conoces poco, porque las preguntas del modelo te muestran qué aspectos importan. El prompt `P-10-003` lo aplica de forma controlada:

```prompt
[Instrucción] Antes de empezar la tarea descrita abajo, hazme las preguntas que necesites para hacerla bien. No empieces la tarea hasta que las responda.

[Tarea]
"""
[Describe la tarea y el contexto que ya tienes]
"""

[Formato] Un máximo de cinco preguntas, ordenadas por impacto en el resultado. Para cada una, indica qué supuesto harías si no la respondo.

[Restricciones] Pregunta solo lo que cambie el resultado de forma significativa. No preguntes lo que ya consta en la descripción.
```

**Resultado comentado.** Indicar qué supuesto haría el modelo para cada pregunta tiene una doble ventaja: puedes responder solo las preguntas cuyo supuesto no te convence, y ves de forma explícita las decisiones que, de otro modo, el modelo tomaría sin decírtelo. Si las preguntas no aportan nada nuevo, tu descripción ya era completa, y eso también es información útil.

💡 **Consejo — Lleva las respuestas al *brief*.** Las respuestas a las preguntas previas son contexto que probablemente necesitarás otra vez. Si la tarea forma parte de un proyecto, incorpóralas al *brief* (Capítulo 8) para no tener que responderlas de nuevo.

## 10.5 Autoevaluación

Pedir al modelo que valore su propia respuesta —su grado de confianza, los puntos débiles o el cumplimiento de los criterios— es tentador, porque es inmediato y no exige trabajo adicional. Es útil, pero con un límite claro: la autoevaluación sirve para **priorizar** tu revisión, no para **sustituirla**.

Dos resultados de investigación explican ese límite. Xiong et al. (2024) evaluaron cómo expresan su confianza varios modelos cuando se les pide verbalmente y observaron que tienden a mostrar exceso de confianza. Los métodos basados en la consistencia entre varias respuestas, como la autoconsistencia del Capítulo 5, funcionaron mejor en la mayoría de los casos. Y Huang et al. (2024), citados en el Capítulo 5, mostraron que, sin información externa, los modelos tienen dificultades para corregir su propio razonamiento.

Con esos límites, la autoevaluación aporta valor cuando se pide sobre aspectos concretos y verificables, y se usa para decidir dónde mirar primero. El prompt `P-10-004` lo plantea así:

```prompt
[Instrucción] Revisa tu respuesta anterior y prepara una guía de revisión para mí. No la reescribas.

[Formato]
1. Afirmaciones de la respuesta que dependen de datos que no te he dado o que podrían estar desactualizados.
2. Supuestos que has hecho sin que yo los indicara.
3. Partes de la tarea que has resuelto de forma parcial o que has omitido.
4. Para cada criterio de éxito que te di: cumplido, parcialmente cumplido o no cumplido, con la parte de la respuesta que lo justifica.

[Restricciones] Sé específico: cita la frase o el apartado concreto. No incluyas una valoración global de calidad ni un porcentaje de confianza.
```

**Resultado comentado.** El prompt pide información verificable, como supuestos, dependencias y omisiones, y prohíbe expresamente el porcentaje de confianza, que la investigación muestra poco fiable. El resultado es una lista de lugares donde revisar primero. Comprueba al menos uno de los criterios marcados como «cumplido»: si no lo está, no te fíes del resto de la autoevaluación.

📘 **Concepto — Tu propia autoevaluación.** La colaboración también se evalúa desde tu lado. Al terminar una tarea importante, dedica dos minutos a anotar en tu registro (Capítulo 3) qué patrón funcionó, cuántas iteraciones hicieron falta y qué habrías incluido en el *prompt* inicial para ahorrártelas. Esa revisión es la que mejora tus *prompts*, tus *briefs* y tus estándares con el tiempo.

---

## Cierre

### 📝 Resumen

- La colaboración ocurre en el intercambio. Mejora el resultado cuando cada turno aporta información o criterio nuevos, y lo degrada cuando se insiste sin diagnóstico.
- Itera con diagnóstico: identifica el tipo de fallo, da retroalimentación específica, conserva lo que funciona y lleva las mejoras recurrentes al *prompt*. Fija un límite de vueltas.
- Los modelos tienden a la complacencia. El debate estructurado separa las posiciones y revela los hechos que decidirían la cuestión. Un mismo modelo comparte sus puntos ciegos en ambas posiciones.
- El análisis *premortem* encuentra riesgos concretos de un plan antes de ejecutarlo, si se exige que cada causa se refiera a un elemento del plan.
- Pedir preguntas previas, con el supuesto que haría el modelo para cada una, hace explícitas las decisiones que de otro modo tomaría sin avisar.
- La autoevaluación verbal del modelo tiende al exceso de confianza. Úsala para decidir dónde revisar primero, nunca como verificación.

### ⚠ Errores frecuentes (síntesis)

| Problema | Causa | Corrección |
|---|---|---|
| Diez rondas de «mejóralo» sin avanzar | Iteración sin diagnóstico | Identificar el tipo de fallo y pedir un cambio concreto |
| Una corrección puntual reescribe todo el texto | No indicar qué conservar | Señalar explícitamente las partes que deben mantenerse |
| El modelo confirma lo que esperabas oír | Complacencia ante preguntas sesgadas | Debate estructurado con posiciones separadas y sin recomendación |
| El modelo rectifica una respuesta correcta al insistir | Cede a la presión del usuario | Pedir que justifique con fuentes antes de cambiar de posición |
| Lista de riesgos genéricos | Análisis sin anclaje en el plan | Exigir que cada causa cite un elemento concreto del plan |
| Confiar en un «95 % de confianza» del modelo | Confianza verbal sobreestimada | Pedir supuestos, dependencias y omisiones verificables |

### 💡 Buenas prácticas

- Diagnostica antes de corregir y corrige una cosa cada vez.
- Formula las preguntas de forma neutral: «evalúa esta propuesta», no «¿verdad que es buena?».
- Usa el debate para descubrir qué información te falta, no para delegar la decisión.
- Haz un *premortem* de cualquier plan que vaya a consumir más de unos días de trabajo.
- Pide preguntas previas en tareas largas o en temas que conoces poco.
- Termina las tareas importantes con dos minutos de revisión de tu propia colaboración.

### ✏ Ejercicios

1. **Iteración dirigida.** Toma una respuesta insatisfactoria reciente de tu herramienta. Diagnostica el fallo con la tabla de 10.1 y aplica una corrección dirigida. Compara el resultado con el que obtienes al pedir simplemente «mejóralo» en otra conversación con el mismo punto de partida.
2. **Complacencia y debate.** Elige una decisión con dos opciones defendibles. Pregunta primero de forma sesgada («creo que A es mejor, ¿no?») y después de forma sesgada hacia B, en conversaciones distintas. Compara ambas respuestas. Después aplica `P-10-001` y compara su apartado de evaluación con lo que obtuviste en las preguntas sesgadas.
3. **Premortem.** Aplica `P-10-002` al plan de tu proyecto ancla (Capítulo 6) o a un plan ficticio. Clasifica las causas obtenidas en relevantes, irrelevantes y genéricas, y convierte las dos más relevantes en acciones de tu plan.
4. **Preguntas previas y autoevaluación.** Usa `P-10-003` para una tarea de redacción de al menos una página. Responde solo las preguntas cuyo supuesto no te convenza. Al recibir el resultado, aplica `P-10-004` y verifica al menos dos de los puntos que señala.

Ejemplos de respuesta y criterios de aceptación: [soluciones del Capítulo 10](../../exercises/cap-10/soluciones.md).

### 🧪 Laboratorio relacionado

- Laboratorio 4 (Tutor personalizado, Parte VIII): aplica las preguntas previas y la revisión crítica a una interacción de aprendizaje de varias sesiones.

### 📚 Bibliografía

- Du, Y., Li, S., Torralba, A., Tenenbaum, J. B., & Mordatch, I. (2024). Improving Factuality and Reasoning in Language Models through Multiagent Debate. En *Proceedings of the 41st International Conference on Machine Learning* (PMLR 235, pp. 11733–11763).
- Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A. W., Song, X., & Zhou, D. (2024). Large Language Models Cannot Self-Correct Reasoning Yet. *International Conference on Learning Representations (ICLR 2024)*.
- Klein, G. (2007). Performing a Project Premortem. *Harvard Business Review*, 85(9), 18–19.
- Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S. R., ... & Perez, E. (2024). Towards Understanding Sycophancy in Language Models. *International Conference on Learning Representations (ICLR 2024)*.
- Xiong, M., Hu, Z., Lu, X., Li, Y., Fu, J., He, J., & Hooi, B. (2024). Can LLMs Express Their Uncertainty? An Empirical Evaluation of Confidence Elicitation in LLMs. *International Conference on Learning Representations (ICLR 2024)*.

### 📖 Documentación oficial

- Microsoft Learn — Getting started with customizing a large language model (experimentar e iterar): <https://learn.microsoft.com/azure/foundry-classic/openai/concepts/customizing-llms> — consultado 2026-12-08
- Google — Prompting Essentials (Coursera): <https://www.coursera.org/specializations/prompting-essentials-google> — consultado 2026-12-08

Ya sabes colaborar con el modelo a lo largo de una tarea. El Capítulo 11 plantea la pregunta siguiente: qué partes del trabajo conviene delegarle por completo, cuáles no y qué riesgos asumes al hacerlo.
