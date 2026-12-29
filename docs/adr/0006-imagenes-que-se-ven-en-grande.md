# 6. Imágenes que se ven en grande

Fecha: 2026-12-29 · Estado: aceptado. Lo pidió Juan José de Haro; la forma concreta la eligió el agente

## Contexto

Juan José de Haro pidió que todas las imágenes, salvo los iconos, se pudieran ver en grande al pulsarlas. Muchas infografías son verticales (400 × 800): encajadas enteras en una pantalla de ordenador se verían más pequeñas que en la página.

## Decisión

- `recursos/guia.js` añade el botón a todo dibujo que esté dentro de una `figure`. Las páginas nuevas del NAS lo tienen sin hacer nada.
- No se amplían los iconos ni el dibujo que identifica cada apartado (portada, cabecera e índice), que hace de icono. Los ejemplos interactivos ya tienen «Abrir en grande».
- La imagen se abre a lo ancho, al menos a 1,5 veces su tamaño en la página si la pantalla lo permite, y se recorre con la rueda, el dedo o arrastrando. En el móvil, las apaisadas se abren más anchas que la pantalla, porque encajadas apenas crecerían. Hay botones para acercar, alejar y volver al tamaño inicial.
- «Copiar» deja la imagen en el portapapeles como PNG, para pegarla en un documento (también lo pidió él). Sale con la letra de la guía y siempre en colores claros, que son los que se imprimen bien.
- Se cierra con el botón, con Escape o pulsando fuera. Es un `dialog` del navegador, sin bibliotecas.

## Consecuencias

- Sin JavaScript, las imágenes se ven como hasta ahora.
- La copia se crea al abrir: el SVG no debe depender de identificadores (`id`) propios.
