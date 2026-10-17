---
id: P-02-001
capitulo: 02
titulo: "Inspección de tokenización y comportamiento subléxico"
herramienta: "genérico"
version: 1.0
---

## Contexto
Analizar cómo un modelo de lenguaje procesa palabras compuestas, caracteres con acentos o diacríticos y términos técnicos, evidenciando por qué comete fallos al contar letras o invertir palabras si se confía únicamente en su capa lingüística superficial.

## Prompt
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

## Resultado comentado
El ejercicio permite comprender que el modelo no "ve" las letras 'f-e-r-r-o-c-a-r-r-i-l' como un humano, sino que recibe identificadores numéricos de fragmentos aprendidos por frecuencia estadística. Al forzarlo a razonar sobre su propia tokenización, se hace patente la necesidad de utilizar herramientas externas cuando se requiere precisión ortográfica o aritmética estricta.
