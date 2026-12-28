# 3. Ejemplos que funcionan dentro de la página

Fecha: 2026-12-28 · Estado: aceptado

## Contexto

Un gráfico con controles no se entiende con una imagen fija. Juan José de Haro pidió que los ejemplos que se pueda se muestren completos, sobre todo los de insertar código.

## Decisión

- `{{interactivo:nombre|Pie.}}`, en un párrafo propio, pone el ejemplo funcionando. Debajo van el modelo y la fecha, los enlaces para abrirlo en grande y descargarlo, el prompt y el código completo, con un botón para copiarlo.
- Son dos archivos en `recursos/interactivos/`: `nombre.html`, tal como lo escribió la IA, y `nombre.json`, con el modelo, la fecha, todos los mensajes y los altos medidos. No se retocan a mano.
- Va en un `iframe` con `sandbox="allow-scripts"`: no puede leer ni cambiar la página. No carga nada de terceros.
- El alto del recuadro es el medido para cuatro tramos de anchura (hasta 350, 420 y 600 píxeles, y más), que coinciden con los de `recursos/estilos.css`. Si se cambian unos, se cambian los otros en `scripts/interactivos.py` de `guia-ia`.
- El buscador encuentra el pie, pero no el código.

## Alternativas descartadas

- **Un alto único**: dejaba el gráfico cortado en las tabletas pequeñas o con mucho espacio vacío en el ordenador.
- **Adaptar los colores al tema oscuro**: habría que cambiar lo que escribió la IA. El recuadro se ve claro en los dos temas.

## Consecuencias

Cada ejemplo añade a la página su código completo, unos 7 KB en el primero.
