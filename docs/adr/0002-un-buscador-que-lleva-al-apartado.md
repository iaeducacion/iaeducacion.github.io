# 2. Un buscador que lleva al apartado

Fecha: 2026-12-28 · Estado: aceptado

## Contexto

La guía crece cada semana y solo se podía recorrer por el índice. Juan José de Haro pidió un buscador como los de sus otras webs, por ejemplo Escuela Bilateria.

## Decisión

- El motor es el de «Vibe coding en marcha», que sigue el de la Escuela y ya busca por apartados. Entiende la misma raíz, los sinónimos, las erratas y las palabras sin tildes; lo que va entre comillas es literal.
- Se abre desde el botón de la cabecera, con Ctrl+K o con la barra «/». Cada resultado lleva el color de su apartado y, al llegar, se señalan las palabras.
- Todo ocurre en el navegador: lo que se busca no se envía ni se guarda. El índice se pide la primera vez que se abre.
- El índice lo genera `construir.py`, así que lo que añade el mantenimiento automático se encuentra sin hacer nada más.
- Una entrada de `datos/busqueda.json` que habla de un apartado que ya no existe avisa, pero no detiene la construcción: el mantenimiento no debe pararse por eso.

## Validación

Las 180 búsquedas de `herramientas/busquedas.json` las escribió otro modelo sin ver el buscador ni sus sinónimos, en tres tandas. Buena respuesta entre las tres primeras, a la primera: 47 de 60 (78 %), 43 de 60 (72 %, la más difícil a propósito) y 47 de 60 (78 %). Con preguntas nuevas se espera algo así, unas tres de cada cuatro; la cifra de ahora, más alta, incluye lo corregido con esas mismas preguntas. Son búsquedas inventadas: no se sabe qué escribe la gente de verdad.
