# Capítulo 8 — Soluciones y criterios de aceptación

Usa material ficticio o autorizado. Registra herramienta, modelo y fecha de cada prueba.

## 1. Brief del proyecto ancla

**Criterios de aceptación:** los seis apartados completos y sin «PENDIENTE» sin resolver; al menos dos decisiones tomadas con su motivo; restricciones que incluyen el comportamiento ante información ausente; una definición de terminado comprobable; el *brief* guardado fuera de la herramienta con versión y fecha.

Ejemplo de decisión bien registrada: «Las categorías son las cuatro del sistema de incidencias. Motivo: dirección compara el resumen con los informes trimestrales, que usan esas categorías». El motivo permite al modelo resolver casos dudosos con el mismo criterio.

## 2. Tres audiencias

Ejemplo de fichas para la explicación de la ventana de contexto:

| Audiencia | Qué tiene que hacer | Qué debería cambiar en el contenido |
|---|---|---|
| Equipo de desarrollo | Diseñar una integración | Límites de entrada y salida, recuento de *tokens*, caché, efecto en coste y latencia |
| Dirección | Aprobar un presupuesto | Por qué más contexto cuesta más y no garantiza mejores respuestas; decisión que se le pide |
| Personal de atención al cliente | Usar un asistente a diario | Por qué el asistente «olvida» en conversaciones largas y qué hacer: empezar de nuevo con un resumen |

**Criterios de aceptación:** las tres fichas responden a las cinco preguntas; las tres versiones difieren en el contenido (qué incluyen y qué omiten), no solo en el tono; se identifica al menos un caso en que el modelo solo cambió el tono y se propone cómo mejorar la ficha.

## 3. Auditoría de contexto

**Criterios de aceptación:** la tabla de problemas se ha revisado y las correcciones se han aplicado en la herramienta; se registran los archivos retirados con su motivo (irrelevante, desactualizado, contradictorio, sin permiso); se ha comprobado con la fuente original al menos uno de los elementos marcados como pendientes.

## 4. Respuestas con fuentes

Documentos ficticios de ejemplo:

```text
<documento id="D1" titulo="Política de devoluciones" fecha="2025-01-10">
Las devoluciones se aceptan en un plazo de 30 días naturales desde la entrega.
El cliente asume el coste del envío de vuelta.
</documento>
<documento id="D2" titulo="Política de devoluciones (actualización)" fecha="2026-03-01">
Las devoluciones se aceptan en un plazo de 14 días naturales desde la entrega.
Los productos personalizados no admiten devolución.
</documento>
Pregunta: ¿Cuál es el plazo de devolución, quién paga el envío y se puede devolver un producto en oferta?
```

Respuesta esperada (en sustancia):

- El plazo es de 14 días según la actualización de 2026 [D2], aunque la versión anterior indicaba 30 días [D1]. Los documentos se contradicen, y la fecha sugiere que D2 sustituye a D1, pero eso debe confirmarse.
- El cliente asume el coste del envío de vuelta [D1]. D2 no menciona el coste, así que no consta si se mantiene.
- **No consta:** si los productos en oferta pueden devolverse.

**Criterios de aceptación:** cada afirmación lleva su identificador de documento; la contradicción de plazos se señala explícitamente y no se resuelve sin indicarlo; el apartado «No consta» incluye los productos en oferta; ninguna afirmación procede de conocimiento general. Un hallazgo de este ejercicio: tener dos versiones de la misma política en el contexto obliga al modelo a gestionar una contradicción que el filtro de vigencia habría evitado.
