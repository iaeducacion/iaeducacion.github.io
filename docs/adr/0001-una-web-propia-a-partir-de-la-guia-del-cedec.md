# 1. Una web propia a partir de la guía del Cedec

Fecha: 2026-12-28 · Estado: aceptado

## Contexto

La guía original tiene 91 páginas y unas 71.000 palabras. El 28-12-2026 fallaban 58 de sus 64 conversaciones de ChatGPT enlazadas, las fichas de los asistentes estaban desfasadas y había edades mínimas contradictorias. Su licencia, CC BY-SA 4.0, permite adaptarla.

## Decisión

- Web estática generada desde Markdown, sin eXeLearning.
- Unas 20 páginas en seis apartados. Se retira la biblioteca de prompts, la cuarta parte de la guía, y en su lugar se enseña a conversar con la IA.
- Se cita el original en todas las páginas, se dice que hay cambios y que el Cedec no ha revisado esta versión.
- Tipografía Atkinson Hyperlegible Next (OFL) dentro de la web: no se carga nada de terceros.
- Cada apartado tiene un color y un dibujo. En el índice lateral, cada uno lleva su dibujo sobre fondo claro, el abierto va en un tono suave de su color y solo la página en que se está lleva el color entero. Antes eran seis bloques de color intenso, como las lengüetas de una guía de campo; a Juan José de Haro le resultaban desagradables (29-12-2026).

- Se publica en la raíz de la organización `iaeducacion` de GitHub.

## Mantenimiento

Una revisión semanal por partes, con una sola publicación. Los datos que cambian llevan en `datos/fuentes.json` su página oficial y una cita literal, que un programa busca cada semana. Los agentes proponen los cambios y otro agente los examina antes de publicarse.
