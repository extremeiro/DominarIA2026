# Capítulo 1 — Soluciones y criterios de aceptación

Usa datos ficticios. Los ejercicios evalúan el método y su justificación; una respuesta fluida del asistente no acredita exactitud.

## 1. Clasificar tareas

| Tarea | Propuesta de referencia | Comprobación |
|---|---|---|
| Total de factura con reglas fijas | Cálculo determinista | Operaciones, redondeo y resultado conocido |
| Borrador a partir de notas | IA generativa con revisión humana | Fidelidad a las notas, omisiones y tono |
| Respuesta sobre catálogo actualizado | Recuperación de registros autorizados y generación con citas | Vigencia del registro, permisos y correspondencia entre cita y afirmación |

También puedes resolver el tercer caso con una consulta directa y una plantilla si el formato es fijo. Se acepta una alternativa cuando explica por qué reduce complejidad y satisface los requisitos.

**Rúbrica:** asigna un punto por cada criterio: elección justificada; datos y permisos identificados; tolerancia al error explícita; comprobación propuesta. Objetivo: cuatro puntos por tarea. Aplica la misma rúbrica a tus ejemplos propios.

## 2. Compra ficticia

Desde la carpeta raíz del repositorio, ejecuta:

```console
python exercises/cap-01/calculo_verificado.py
```

Requiere Python 3.11 o posterior, sin paquetes adicionales. Puedes verificar los mismos pasos con una calculadora:

```text
subtotal: 738.15 EUR
descuento: 88.5780 EUR
base: 649.5720 EUR
impuesto: 136.410120 EUR
total: 785.98 EUR
```

El enunciado exige redondear solo al final. Se conserva la precisión decimal intermedia y se aplica redondeo comercial (`ROUND_HALF_UP`). Es una regla didáctica para este ejercicio, no una especificación de facturación fiscal.

**Criterios de aceptación:** subtotal correcto; descuento aplicado antes del impuesto; ausencia de redondeos intermedios; total de 785,98 €. Conserva la respuesta del asistente y registra modelo, fecha y si utilizó herramientas. Que el asistente acierte no demuestra exactitud general; que genere código tampoco demuestra que lo haya ejecutado. La comparación debe mostrar operaciones verificables.

## 3. Interpretar la evolución

Respuesta de referencia: las reglas explícitas representan conocimiento; el aprendizaje automático aprende relaciones a partir de datos; el aprendizaje profundo aprende representaciones mediante redes con múltiples capas; los modelos fundacionales se entrenan con datos amplios y se adaptan a diversas tareas.

**Criterios de aceptación:** distinguir los cuatro enfoques; reconocer su solapamiento; aportar una combinación posible, por ejemplo un LLM que propone una respuesta y una regla que comprueba un límite numérico. El diagrama muestra hitos de difusión, no fechas de invención ni sustituciones completas.
