# Capítulo 3 — Soluciones y criterios de aceptación

Usa datos ficticios o autorizados. Estos ejercicios evalúan el método: no hay una única respuesta correcta, pero sí criterios comprobables.

## 1. Autodiagnóstico

Ejemplo de referencia para una tarea:

| Dimensión | Situación actual | Nivel exigido |
|---|---|---|
| Tarea | «Resúmeme esto» | Resumen de 150 palabras para dirección, con decisiones y plazos |
| Contexto | Solo el documento | Documento + qué decisiones interesan al destinatario |
| Respuesta | Enviada sin cambios | Revisada frente al original |
| Verificación | Ninguna | Comprobar cifras, fechas y responsables contra el acta |
| Aprendizaje | No se guardó | Guardar el *prompt* si cumple el criterio |

Consecuencia de un error: una decisión atribuida a la persona equivocada llega a dirección. Cambio propuesto: comprobar cifras, fechas y responsables contra el original antes de enviar.

**Rúbrica (por tarea):** un punto por cada criterio: las cinco dimensiones descritas; consecuencia del error explícita; cambio único, concreto y proporcionado al riesgo. Objetivo: tres puntos. No se valora que todas las tareas acaben en el extremo «creador»: para una consulta trivial, mantener un uso consumidor es una respuesta válida si se justifica.

## 2. Experimento deliberado

Ejemplo de referencia: tarea «resumir un acta ficticia en cinco puntos»; hipótesis «indicar el destinatario mejora la selección de puntos»; criterio «los cinco puntos incluyen las tres decisiones del acta y ninguna información que no esté en ella». La variante B añade solo «para la dirección financiera».

**Criterios de aceptación:**

- Objetivo y criterio escritos antes de ejecutar las variantes.
- Las variantes difieren en un único elemento.
- Modelo, fecha y tiempo total (con revisión) registrados.
- La conclusión distingue lo observado de lo generalizable. Con dos pruebas no puedes afirmar que una variante es mejor en general: los modelos no son deterministas y una sola ejecución puede variar. Una conclusión aceptable es «en esta prueba, B cumplió el criterio y A no; repetir con más actas antes de adoptarla».

## 3. Auditoría de afirmaciones

Fuentes primarias adecuadas para el ejemplo del enunciado: Vaswani et al. (2017) para la arquitectura *Transformer*; la documentación oficial del modelo o del proveedor para la ventana de contexto concreta. Una entrada de enciclopedia o un blog puede orientarte, pero no cuenta como verificación.

**Criterios de aceptación:**

- La tabla separa hechos verificables de interpretaciones y opiniones.
- Al menos tres hechos se contrastan con una fuente primaria identificada (autor y año, o URL y fecha de consulta).
- Cada hecho termina en uno de tres estados: confirmado, contradicho o no comprobable con las fuentes disponibles.
- No se usa otra respuesta del asistente como prueba de verificación.
- Se anota el modelo y la fecha de la respuesta auditada.

Es habitual que alguna afirmación quede como «no comprobable». Registrarla así es correcto; darla por buena sin fuente no lo es.
