# 5. Iconos que dicen qué es cada parte

Fecha: 2026-12-29 · Estado: aceptado. Responde a un criterio de Juan José de Haro; la forma concreta la eligió el agente

## Contexto

Juan José de Haro pidió «más iconos que identifiquen las partes fijas», y que la guía fuera «mucho más visual» y guiara al lector en lo que está viendo. Los apartados solo se distinguían por su título, y un recuadro podía ser un mensaje para la IA, un acuerdo de clase o una cita sin que nada lo dijera. Quince páginas no tenían infografía.

## Decisión

- Hay dieciséis clases de apartado (explicación, conversación comentada, sesión, comprobaciones, precauciones, estudios…), cada una con un icono de Lucide. Están en `datos/iconos.json`.
- `construir.py` deduce la clase de cada `##` por la conversación que contiene o por las palabras de su título. Si no acierta, se corrige en `excepciones`. Así las páginas que escribe el NAS llevan sus iconos sin que el agente haga nada.
- El icono sale en el título, en la lista de apartados y, con su significado, en «Qué indica cada icono», al final del índice.
- Un recuadro es un mensaje para la IA y así se rotula. Si es otra cosa, va entre `::: ejemplo` y `:::`, y se rotula «Texto de ejemplo».
- Los rótulos y los iconos no entran en el índice del buscador.
- Cada página lleva un dibujo y una infografía. Los dibujos de las conversaciones cuentan. «Novedades» y «Créditos» no los llevan.

## Alternativas descartadas

- **Marcar la clase a mano en cada título**: obliga a retocar todos los textos, y el agente que escribe puede olvidarla o inventar una.
- **Un icono distinto para cada apartado**: decora, pero no enseña a reconocer las partes.

## Consecuencias

- Un título claro da el icono correcto; uno ambiguo sale como «Explicación».
- Si un apartado con excepción cambia de título, `construir.py` avisa.
