# Capítulo 5 — Soluciones y criterios de aceptación

Usa datos ficticios. Registra modelo y fecha de cada prueba con la plantilla del Capítulo 3: los resultados de estos ejercicios varían entre modelos y entre ejecuciones.

## 1. Zero-shot frente a few-shot

Etiquetas de referencia para `tickets.md`:

| N.º | Categoría | Nota |
|---|---|---|
| 1 | FACTURACIÓN | |
| 2 | ACCESO | |
| 3 | TÉCNICA | |
| 4 | OTRO | |
| 5 | FACTURACIÓN | Domiciliación de pagos |
| 6 | ACCESO | Gestión de permisos, no fallo técnico |
| 7 | TÉCNICA | Rendimiento |
| 8 | ACCESO o FACTURACIÓN | Caso ambiguo: contiene dos problemas |
| 9 | OTRO | Consulta comercial |
| 10 | TÉCNICA | |

La incidencia 8 es deliberadamente ambigua. Se acepta cualquiera de las dos categorías, pero un buen análisis señala que el esquema de una sola etiqueta no la representa bien. Posibles mejoras: permitir varias etiquetas o añadir una categoría MÚLTIPLE.

**Criterios de aceptación:** las dos versiones se ejecutan sobre las diez incidencias; los aciertos se cuentan frente a esta tabla (la 8 cuenta como acierto con cualquiera de sus dos etiquetas); se identifican los errores comunes a ambas versiones; la conclusión reconoce que diez casos y una ejecución no bastan para generalizar.

## 2. PAL

El programa generado debe producir los mismos valores que `exercises/cap-01/calculo_verificado.py`:

```text
subtotal: 738.15
descuento: 88.5780
base: 649.5720
impuesto: 136.410120
total: 785.98
```

Al eliminar «sobre la base descontada», el enunciado admite dos lecturas: impuesto sobre el subtotal o sobre la base descontada. Una buena respuesta declara el supuesto elegido. Si el modelo no lo declara, el ejercicio muestra el riesgo principal de PAL: un programa exacto para una interpretación no confirmada.

**Criterios de aceptación:** el programa se ha ejecutado (no solo leído); total de 785,98 € en la versión original; uso de `decimal` sin redondeos intermedios; en la versión ambigua, se identifica el supuesto del modelo o su ausencia.

## 3. Encadenamiento

Notas ficticias de ejemplo:

```text
Reunión retrasos zona norte, 3 de marzo.
Asisten: Ana (coordinación), Luis (almacén), Pilar (transporte).
- Se decide reforzar el turno de tarde del almacén norte durante marzo.
- Luis revisará el inventario de la nave 2 antes del viernes.
- Pilar propone cambiar de proveedor de transporte; se estudiará.
- Hay que avisar a los clientes afectados (sin responsable).
```

Salida esperada del paso 1, con cita literal:

```text
DECISIÓN | Reforzar el turno de tarde del almacén norte en marzo | — | marzo | Se decide reforzar el turno de tarde del almacén norte durante marzo.
ACCIÓN | Revisar inventario de la nave 2 | Luis | antes del viernes | Luis revisará el inventario de la nave 2 antes del viernes.
ACCIÓN | Avisar a los clientes afectados | — | — | Hay que avisar a los clientes afectados (sin responsable).
```

La propuesta de Pilar no es una decisión ni una acción con responsable: «se estudiará». Una lista correcta la omite o, como mucho, la registra como ACCIÓN sin responsable ni fecha. Si aparece como DECISIÓN, corrígela antes del paso 2.

**Criterios de aceptación:** cada línea del paso 1 se ha comprobado contra las notas; los errores encontrados se han corregido antes del paso 2; la comparación final describe diferencias concretas entre el correo encadenado y el directo (por ejemplo, responsables marcados como «pendiente de asignar» en lugar de inventados).

## 4. Salida estructurada

Respuestas de referencia para los correos del ejercicio 3 del Capítulo 4:

```json
{
  "cliente": "Marta Ruiz, Papelería Ruiz",
  "numero_pedido": "4471",
  "producto": "cajas de folios A4",
  "cantidad": 30,
  "fecha_entrega": null,
  "direccion_entrega": "calle Mayor 12, Teruel"
}
```

```json
{
  "cliente": "Jorge Peña, Talleres Peña",
  "numero_pedido": "4472",
  "producto": "rollos de cinta americana",
  "cantidad": 5,
  "fecha_entrega": null,
  "direccion_entrega": "polígono Las Eras, nave 3, Albacete"
}
```

En el primer correo, «el 14 de marzo» no indica el año. Con la descripción del esquema («solo si el correo la indica explícitamente»), `null` es la respuesta prudente. Una salida `"2027-03-14"` cumple el esquema pero contiene un año supuesto: es el ejemplo de «válido no significa correcto». Si tu caso exige fecha, añade al *prompt* una regla explícita para el año o pide la fecha tal como aparece en un campo de texto aparte.

**Criterios de aceptación:** ambas respuestas cumplen el esquema (todos los campos presentes, tipos correctos, sin campos adicionales); `fecha_entrega` es `null` en el segundo correo; se discute el año ausente del primero; se distingue entre validez de forma y exactitud de contenido.
