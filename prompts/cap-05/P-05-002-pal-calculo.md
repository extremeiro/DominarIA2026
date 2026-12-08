---
id: P-05-002
capitulo: 05
titulo: "PAL: traducir un problema de cálculo a un programa"
herramienta: "genérico"
version: 1.0
---

## Contexto
Aplicar PAL (*Program-Aided Language models*) a la compra ficticia del Capítulo 1: el modelo escribe el programa y tú lo ejecutas.

## Prompt
```prompt
[Instrucción] Escribe un programa en Python que resuelva el problema delimitado abajo. No calcules el resultado tú: el programa se ejecutará por separado.

[Datos]
"""
37 unidades a 19,95 €. Descuento del 12 % sobre el subtotal. Impuesto del 21 % sobre la base descontada. Redondea solo el total final a dos decimales, con redondeo comercial.
"""

[Restricciones] Usa el módulo decimal para evitar errores de coma flotante. Imprime cada paso intermedio con su nombre. No uses bibliotecas externas.

[Formato] Un único bloque de código Python, seguido de una línea que explique qué supuesto has hecho, si has tenido que hacer alguno.
```

## Resultado comentado
Ejecuta el programa y compara su salida con `exercises/cap-01/calculo_verificado.py` (total: 785,98 €). Comprueba que aplica el descuento antes del impuesto y no redondea en pasos intermedios. Que el modelo genere código no significa que lo haya ejecutado. No ejecutes código generado que acceda a ficheros, red o sistema sin revisarlo antes.
