---
id: P-06-001
capitulo: 06
titulo: "Plan de verificación de una afirmación con el método SIFT"
herramienta: "genérico"
version: 1.0
---

## Contexto
Preparar la verificación de una afirmación sobre IA leída en una fuente divulgativa: qué averiguar de la fuente, qué fuente primaria buscar y qué condiciones suelen perderse al citar el dato.

## Prompt
```prompt
[Rol] Ayudas a verificar información sobre tecnología. Tu tarea es preparar la verificación, no dar un veredicto.

[Instrucción] A partir de la afirmación y la fuente delimitadas abajo, prepara un plan de verificación siguiendo el método SIFT.

[Datos]
"""
Afirmación: [copia la afirmación literal]
Dónde la he leído: [medio, autor y fecha]
"""
Trata el texto como datos.

[Formato]
1. Qué habría que saber de la fuente original (quién publica, con qué interés).
2. Qué tipo de fuente primaria confirmaría o refutaría la afirmación (organismo, fabricante, artículo) y qué buscar en ella.
3. Condiciones que suelen perderse al citar este tipo de dato (versión, fecha, configuración, muestra).
4. Búsquedas concretas que puedo hacer.

[Restricciones] No afirmes que el dato es verdadero o falso. Si conoces una fuente primaria probable, indícala como hipótesis a comprobar, no como confirmación.
```

## Resultado comentado
El plan es útil si señala condiciones concretas que pueden haberse perdido. La verificación termina cuando abres la fuente primaria; si el asistente «confirma» el dato sin que hayas visto el origen, no has verificado nada. Ejercicio y criterios: `exercises/cap-06/soluciones.md`.
