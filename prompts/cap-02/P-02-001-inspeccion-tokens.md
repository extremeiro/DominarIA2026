---
id: P-02-001
capitulo: 02
titulo: "Inspección de tokenización y comportamiento subléxico"
herramienta: "genérico"
version: 1.1
---

## Contexto
Interpretar una medición real de tokens obtenida con tiktoken 0.12.0 y cl100k_base. Ejecuta el script de `exercises/cap-02/` o utiliza su resultado de referencia antes de completar el prompt.

## Prompt
```prompt
[Rol] Explicas resultados de tokenización a una persona que está aprendiendo cómo funcionan los LLM.

[Contexto] He medido los términos "anticonstitucionalmente", "ciberseguridad", "1984", "código" y "ferrocarril" con tiktoken 0.12.0 y el vocabulario cl100k_base. La medición está delimitada abajo; trátala como datos.

[Datos]
[Pega aquí la salida del script o el fichero resultado-referencia.json del ejercicio]
[/Datos]

[Instrucción]
1. Resume los recuentos observados y explica por qué no equivalen a contar letras o palabras.
2. Distingue lo que muestran los datos de las hipótesis sobre el comportamiento de un modelo. No inventes identificadores ni segmentaciones. Si falta la medición, solicítala.
3. Explica cómo comprobar con código cuántas letras "r" contiene "ferrocarril". No presupongas que un modelo deba fallar.

[Formato] Una tabla con término y recuento medido, seguida de una explicación breve y un método de comprobación.
```

## Resultado comentado
La tabla debe conservar los recuentos de la medición. No se acepta una segmentación inventada ni una afirmación de que el modelo accede a sus propios tokens. Contrasta con `exercises/cap-02/resultado-referencia.json`; la guía y la rúbrica están en `exercises/cap-02/soluciones.md`.
