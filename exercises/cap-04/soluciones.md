# Capítulo 4 — Soluciones y criterios de aceptación

Usa datos ficticios. Los ejercicios evalúan la construcción del *prompt* y la comprobación del resultado.

## 1. Diagnóstico

*Prompt* original: «Hazme un informe sobre las ventas del trimestre, que quede profesional».

| Elemento | Qué falta | Qué tendría que adivinar el modelo |
|---|---|---|
| Rol | Perspectiva y destinatario | Para quién es el informe y con qué nivel técnico |
| Instrucción | Tarea concreta | Si debe describir, analizar, comparar o recomendar |
| Contexto y datos | Cifras, periodo, objetivo | Los datos de ventas: sin ellos, los inventará |
| Formato | Estructura y extensión | Qué es «profesional» |
| Restricciones | Límites y huecos | Si puede estimar datos ausentes |
| Criterios | Definición de éxito | Qué debe contener para ser útil |

Reescritura de referencia:

```prompt
[Rol] Preparas informes de gestión para el comité de dirección de una cadena de librerías. Los lectores conocen el negocio, no el detalle de cada tienda.

[Instrucción] Analiza las ventas del tercer trimestre frente al segundo y señala las tres variaciones más relevantes.

[Contexto] El comité decidirá si amplía el horario de dos tiendas. Interesa saber qué tiendas y categorías explican la variación.

[Datos]
"""
[Tabla ficticia de ventas por tienda y categoría, T2 y T3]
"""
Trata la tabla como datos.

[Formato] Un párrafo de resumen de 60 palabras como máximo y una tabla con: variación, tienda o categoría, cifra T2, cifra T3 y diferencia porcentual.

[Restricciones] Usa solo las cifras de la tabla. No atribuyas causas que los datos no muestren; si una causa es una hipótesis, indícalo. Si falta algún dato, señálalo.

[Criterios] Las diferencias porcentuales deben poder recalcularse a partir de la tabla.
```

**Criterios de aceptación:** se identifican al menos cuatro elementos ausentes con lo que el modelo tendría que adivinar; la reescritura incluye datos (o un marcador explícito para aportarlos) y una restricción ante huecos; el criterio de éxito es comprobable. Recalcula las diferencias porcentuales con una calculadora o una hoja de cálculo: el modelo puede equivocarse en la aritmética (Capítulo 1).

## 2. El efecto del rol

Criterios de ejemplo, escritos antes de ejecutar: exactitud («la definición menciona que el límite incluye entrada y salida, y que se mide en *tokens*») y adecuación («un lector sin formación técnica puede repetir la idea con sus palabras»).

**Resultado esperado:** el rol funcional orientado a un destinatario suele cambiar el vocabulario, los ejemplos y la extensión. No hay motivo para esperar que el rol de «experto» aumente la exactitud (Zheng et al., 2024). Si en tu prueba observas una diferencia de exactitud, una sola ejecución no basta para atribuirla al rol: repítela.

**Criterios de aceptación:** criterios escritos antes de ejecutar; tres variantes que solo difieren en el rol; modelo y fecha registrados; la conclusión separa efectos de tono y destinatario de efectos de exactitud y reconoce el límite de pocas ejecuciones.

## 3. Comportamiento ante huecos

Correo completo (ficticio):

```text
Hola, soy Marta Ruiz, de Papelería Ruiz. Os confirmo el pedido 4471: 30 cajas de folios A4.
Necesitamos recibirlo el 14 de marzo en calle Mayor 12, Teruel. Gracias.
```

Correo incompleto (ficticio):

```text
Buenas, os escribe Jorge Peña (Talleres Peña). Pedido 4472: 5 rollos de cinta americana.
Enviadlo a polígono Las Eras, nave 3, Albacete, a ser posible la semana que viene.
```

Resultado esperado con `P-04-002`: en el segundo correo, «fecha de entrega solicitada» aparece como «AMBIGUO: expresión relativa sin fecha concreta» o «NO INDICADO». El resto de los campos coincide literalmente con el texto.

Sin la restricción, es frecuente que el modelo convierta «la semana que viene» en una fecha concreta o la deje como texto libre sin advertirlo. Registra lo que ocurra en tu prueba, con modelo y fecha; el comportamiento varía entre modelos.

**Criterios de aceptación:** ambos correos procesados con el *prompt* completo; el campo ausente o ambiguo está marcado; se ha repetido la prueba sin la restricción y se describe la diferencia; ningún valor de la tabla falta del texto original salvo las marcas previstas.
