---
id: P-10-004
capitulo: 10
titulo: "Autoevaluación como guía de revisión"
herramienta: "genérico"
version: 1.0
---

## Contexto
Usar la autoevaluación del modelo para priorizar la revisión humana: supuestos, dependencias, omisiones y cumplimiento de criterios, sin porcentajes de confianza.

## Prompt
```prompt
[Instrucción] Revisa tu respuesta anterior y prepara una guía de revisión para mí. No la reescribas.

[Formato]
1. Afirmaciones de la respuesta que dependen de datos que no te he dado o que podrían estar desactualizados.
2. Supuestos que has hecho sin que yo los indicara.
3. Partes de la tarea que has resuelto de forma parcial o que has omitido.
4. Para cada criterio de éxito que te di: cumplido, parcialmente cumplido o no cumplido, con la parte de la respuesta que lo justifica.

[Restricciones] Sé específico: cita la frase o el apartado concreto. No incluyas una valoración global de calidad ni un porcentaje de confianza.
```

## Resultado comentado
Se usa en la misma conversación, después de la respuesta que se revisa. Comprueba al menos un criterio marcado como «cumplido»: si no lo está, no te fíes del resto de la autoevaluación. La investigación citada en el capítulo muestra que la confianza expresada verbalmente por los modelos tiende a ser excesiva.
