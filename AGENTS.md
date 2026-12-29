# Inteligencia artificial en educación: instrucciones para agentes

`CLAUDE.md` y `GEMINI.md` son enlaces a este archivo. Las decisiones están en `docs/adr`.

- **Estado**: publicada en <https://iaeducacion.github.io/> desde el repositorio `iaeducacion/iaeducacion.github.io`, rama `main`. Está completa, en castellano.
- **Mantenimiento**: lo hace el NAS los miércoles (repositorio privado `guia-ia`). Antes de trabajar aquí, `git pull`: puede haber cambios suyos.
- **Datos que cambian**: cada uno, con su página oficial y su cita literal en `datos/fuentes.json`, que se comprueba cada semana. Su campo `comprobado` es la fecha que sale en las páginas (`{{comprobado}}`).
- **Versiones**: un cambio de contenido se apunta en `datos/novedades.json` y sube la versión.
- **Fuentes**: textos en `contenido/*.md`, índice y colores por apartado en `datos/indice.json`. Los `.html` se generan con `python3 construir.py` y no se editan a mano.
- **Original**: `original/` (fuera de Git) tiene la guía del Cedec descargada el 28-12-2026: `texto/`, `html/` y `elpx/`. Es el punto de partida de cada página, pero no se copia sin comprobar los datos.
- **Cita del original**: en el pie de todas las páginas. No se copian el NIPO, el ISSN, el DOI ni los logotipos.
- **Evaluación VCER**: la mención del pie es de la versión que nombra; no se actualiza sin repetir la evaluación. En los créditos, lo que ha comprobado Juan José de Haro solo se cambia cuando él lo diga.
- **Sin biblioteca de prompts**: se enseña a conversar. Los ejemplos son conversaciones que han tenido lugar, con el modelo y la fecha; se abrevian con «[…]», no se retocan, y la completa queda en la página. Cada una tiene dos archivos: `PÁGINA.conversacion.json` (completa) y `PÁGINA.comentada.json` (fragmentos y notas); `construir.py` se detiene si un fragmento no es literal. No se enlazan conversaciones compartidas en un chat, porque caducan.
- **Dibujo suelto en una página**: `{{figura:nombre|Pie.}}` en un párrafo propio. Se amplía al pulsarlo sin añadir nada (ADR 6).
- **Ejemplo que se mueve** (ADR 3): `{{interactivo:nombre|Pie.}}`, con `nombre.html` y `nombre.json` en `recursos/interactivos/`. Es lo que devolvió la IA y no se retoca. Los ejemplos que se pueda se muestran completos, sobre todo los de insertar código (criterio de Juan José de Haro).
- **Páginas largas** (ADR 4): a partir de unas 1.200 palabras, `::: resumen` tras el párrafo de entrada, `{{dentro|Frase.}}` bajo cada `##` para plegar el apartado y `::: pestanas` con un `###` por ejemplo equivalente. No se recorta el texto para acortar la página.
- **Iconos** (ADR 5): los pone `construir.py` según el título del apartado, con `datos/iconos.json`; tras añadir o cambiar un título, se mira que el icono sea el suyo y, si no, se añade a `excepciones`. Un recuadro (`>`) se rotula «Mensaje para la IA»; si es otra cosa, va entre `::: ejemplo` y `:::`.
- **Compartir**: el botón de la cabecera copia el enlace de la página con un solo clic, sin menú (criterio de Juan José de Haro). Cada página tiene su imagen en `recursos/compartir/`. Tras añadir una página o cambiar un título, `python3 herramientas/compartir.py` y después `construir.py`.
- **Datos del alumnado**: ningún ejemplo invita a dárselos a la IA ni a calificar con ella.
- **Redacción**: impersonal, frases de unas veinte palabras, títulos que describen el contenido. Sin «quien» ni «quienes» con el sentido de «la persona que», salvo en citas literales. Cada dato, con su fuente enlazada y en español si existe.
- **Imágenes**: una página nueva lleva al menos un dibujo y una infografía (criterio de Juan José de Haro). Los hace el dibujante de `guia-ia` como SVG sueltos en `recursos/dibujos/`; los primeros salen de su `gen.py`.
- **Dibujos**: `recursos/dibujos/gen.py`. Usan los colores del tema; solo llevan texto si sin él no se entienden (`prediccion`, `fracciones`).
- **Buscador** (ADR 2): el índice sale solo de las páginas. En `datos/busqueda.json` están los sinónimos y, por apartado, cómo lo preguntaría quien no sabe el título; si un apartado cambia de título, `construir.py` avisa. `node herramientas/busquedas.mjs --fallos` lo mide.
- **Antes de dar un cambio por bueno**: `probar-web <página>.html -t ambos -c` y mirar las capturas.
