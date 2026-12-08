# Capítulo 6 — Soluciones y criterios de aceptación

Estos ejercicios trabajan con tus propias fuentes, así que no hay una respuesta única. Los ejemplos muestran el nivel de detalle esperado.

## 1. Auditoría de tu dieta informativa

Ejemplo de fila completa:

| Fuente | Nivel | Min/semana | Qué me aportó | Decisión |
|---|---|---|---|---|
| Canal de vídeos de novedades de IA | C | 90 | Conocí dos herramientas; no probé ninguna | Baja: sustituir por las notas de versión de mi herramienta principal (A2) |

**Criterios de aceptación:** todas las fuentes del último mes aparecen clasificadas; el tiempo total semanal está calculado; cada fuente tiene una decisión justificada con lo que aportó; se identifica al menos una fuente primaria (A1 o A2) que falta en la dieta. Un resultado habitual es descubrir que la mayor parte del tiempo se dedica a fuentes C. No es un error en sí, siempre que sirvan para descubrir y no se usen como confirmación.

## 2. Rastrear una afirmación

Ejemplo de registro:

```text
Afirmación: «El modelo X supera a los humanos en programación».
Fuente inicial: publicación en red social, sin enlace.
Cadena: publicación → artículo de blog → nota de prensa del fabricante → ficha técnica del modelo.
Fuente primaria: ficha técnica, tabla de evaluaciones.
Condiciones perdidas: la ficha mide una prueba concreta de problemas de competición, con un número de intentos por problema
y frente a la mediana de participantes, no frente a programadores profesionales en proyectos reales.
Conclusión: la afirmación original generaliza un resultado acotado.
```

**Criterios de aceptación:** se documenta la cadena completa de fuentes; se llega a una fuente primaria o se indica de forma explícita que no se ha encontrado; se identifican las condiciones concretas que se perdieron o cambiaron (prueba, versión, fecha, muestra o comparación); el plan de `P-06-001` se ha usado como guía, no como verificación.

## 3. Notas de versión

**Criterios de aceptación:** las notas proceden del canal oficial del fabricante y se indica su URL y la fecha de consulta; el resumen tiene los tres apartados; al menos dos puntos de «Me afecta» se han comprobado en el original mediante la cita; se señala cualquier cambio incompatible o retirada con su fecha. Si en tres meses no hay nada que te afecte, también es un resultado válido: indica qué has comprobado para llegar a esa conclusión.

## 4. Proyecto ancla

Ejemplo:

```text
Problema: preparo cada semana el resumen de incidencias del equipo de soporte y me lleva dos horas.
Datos disponibles: exportación semanal de incidencias; contienen datos personales de clientes, así que debo anonimizarlos o usar una herramienta autorizada por la empresa.
Primera versión: prompt que agrupa incidencias anonimizadas por categoría y redacta el resumen (capítulos 4 y 5).
Criterio de mejora: tiempo total con revisión inferior a 45 minutos sin errores en las cifras.
Capítulos que podrían ampliarlo: 8 (contexto), 12 (evaluación), 13 (automatización), 15 (protección de datos).
```

**Criterios de aceptación:** el problema es real y acotado; se identifica si los datos pueden usarse y en qué condiciones; la primera versión cabe en pocas horas; el criterio de mejora es medible; se citan al menos dos capítulos posteriores que podrían ampliarlo.
