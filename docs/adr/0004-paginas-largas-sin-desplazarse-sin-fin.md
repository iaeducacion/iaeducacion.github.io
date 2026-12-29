# 4. Páginas largas que no obligan a desplazarse sin fin

Fecha: 2026-12-29 · Estado: aceptado. Juan José de Haro aprobó la primera página, sobre el método socrático, y se aplicó a las seis más largas

## Contexto

Las páginas nuevas rondan las 2.000 palabras. Juan José de Haro no quiere que se abrevien hasta quedar telegráficas: lo que sale tiene que ser útil. Lo que hay que evitar es el desplazamiento «casi infinito».

## Decisión

Una página es larga si lleva la marca `{{dentro|…}}`. Entonces:

- **Resumen**: `::: resumen`, tras la entrada, a la vista y con tres puntos de una sola idea. Si falta algo que evitaría un error, se añade, hasta cinco. No anuncia el contenido.
- **Apartados plegados**: cada uno con una frase que dice qué hay dentro. El primero queda abierto. Al abrir otro se pliega el anterior, salvo si se ha pulsado «Desplegar todo». Sustituyen a la lista de apartados.
- **Conversación por pasos**: un mensaje y su respuesta cada vez, con dos flechas y un bocadillo por mensaje, que lleva directamente a él, o entera. Deja pensar antes de ver cómo sigue.
- **Pestañas**: `::: pestanas`, un `###` por ejemplo equivalente.
- **Citas**: al pulsarlas se abre una ventana con la referencia y el enlace a la fuente. Las referencias siguen al pie de la página.

En una página corta nada de esto se activa: plegar 600 palabras estorba.

Además, todas las páginas tienen un botón «Compartir» (enviar o copiar el enlace) y su propia imagen de vista previa, que genera `herramientas/compartir.py`.

## Alternativas descartadas

- **Abreviar las conversaciones siempre**: se entienden peor. Se puede hacer si sobra algo, con «[…]».
- **Partir cada página en varias**: solo cuando un tema tiene entidad propia, como el método socrático.
- **Ventanas para el contenido principal**: tapan la página y no se pueden enlazar.

## Consecuencias

Sin JavaScript se ve todo seguido, salvo los apartados, que se abren igual. Un enlace a un apartado, el buscador de la guía y, donde el navegador lo admite, «Buscar en la página» abren lo que esté plegado. Al imprimir sale todo.

## Validación

El 29-12-2026, en Chromium, Firefox y WebKit, en escritorio y móvil: pasos, pestañas con teclado, citas, compartir, enlaces a un apartado y a una pestaña, llegada desde el buscador e impresión.
