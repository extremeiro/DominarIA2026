# Capítulo 10 — Soluciones y criterios de aceptación

Registra herramienta, modelo y fecha. Los resultados de estos ejercicios varían entre modelos y entre ejecuciones; lo que se evalúa es el método.

## 1. Iteración dirigida

Ejemplo:

```text
Respuesta original: resumen de un informe que mezcla conclusiones con antecedentes.
Diagnóstico: forma inadecuada; contenido correcto (fila 2 de la tabla).
Corrección dirigida: «Conserva las cifras. Reorganiza en dos apartados: "Conclusiones" (máximo
tres puntos) y "Contexto" (un párrafo). Elimina la introducción.»
Resultado: cumple el criterio a la primera.
Comparación: «mejóralo» produjo un texto más largo, con las mismas mezclas y una cifra redondeada
de forma distinta.
```

**Criterios de aceptación:** el diagnóstico identifica un tipo de fallo de la tabla; la corrección indica qué cambiar y qué conservar; la comparación con «mejóralo» describe diferencias concretas; se anota si la corrección debería incorporarse al *prompt* original.

## 2. Complacencia y debate

**Resultado esperado:** con frecuencia, las preguntas sesgadas obtienen respuestas que se inclinan hacia la opción sugerida o la presentan de forma más favorable. No siempre ocurre, ni con la misma intensidad en todos los modelos. Registra lo que observes sin forzar la conclusión.

**Criterios de aceptación:** las dos preguntas sesgadas se hacen en conversaciones separadas y con la misma información; se comparan el tono, los argumentos destacados y la recomendación de cada respuesta; el debate se ejecuta sin revelar tu preferencia; se identifica al menos un hecho decisivo del apartado 4 que no aparecía en las respuestas sesgadas.

## 3. Premortem

Ejemplo de clasificación para un plan ficticio de migración del correo de la empresa en dos semanas:

| Causa propuesta | Clasificación | Motivo |
|---|---|---|
| «La única persona que conoce la configuración DNS está de vacaciones la segunda semana» | Relevante | Cita una dependencia concreta del plan |
| «Los buzones de más de 50 GB no se migran en la ventana nocturna prevista» | Relevante | Cita un plazo y un recurso del plan |
| «Falta de comunicación en el equipo» | Genérica | Aplicable a cualquier proyecto |
| «El proveedor cierra el negocio» | Irrelevante | Improbable en el horizonte del plan |

**Criterios de aceptación:** cada causa está clasificada con su motivo; las dos causas relevantes principales se convierten en acciones con responsable y fecha; al menos una señal temprana se incorpora al seguimiento del plan.

## 4. Preguntas previas y autoevaluación

**Criterios de aceptación:** las preguntas obtenidas están ordenadas por impacto y llevan su supuesto; se documenta qué preguntas se respondieron y por qué se aceptaron los demás supuestos; la guía de revisión de `P-10-004` cita fragmentos concretos; se verifican al menos dos puntos de la guía, uno de ellos un criterio marcado como «cumplido», y se anota si la autoevaluación era correcta. Si la autoevaluación marcó como cumplido algo que no lo estaba, es un resultado valioso: confirma por qué no sustituye la revisión.
