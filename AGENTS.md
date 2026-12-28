# Inteligencia artificial en educación: instrucciones para agentes

`CLAUDE.md` y `GEMINI.md` son enlaces a este archivo. Las decisiones están en `docs/adr`.

- **Estado**: muestra local, sin publicar. Están hechas la portada, «Hablar con la IA» y los apartados «Preparar clases» y «Con el alumnado»; las demás páginas del índice salen sin enlace hasta que exista su archivo.
- **Fuentes**: textos en `contenido/*.md`, índice y colores por apartado en `datos/indice.json`. Los `.html` se generan con `python3 construir.py` y no se editan a mano.
- **Original**: `original/` (fuera de Git) tiene la guía del Cedec descargada el 28-12-2026: `texto/`, `html/` y `elpx/`. Es el punto de partida de cada página, pero no se copia sin comprobar los datos.
- **Cita del original**: en el pie de todas las páginas. No se copian el NIPO, el ISSN, el DOI ni los logotipos.
- **Sin biblioteca de prompts**: se enseña a conversar. Los ejemplos son conversaciones que han tenido lugar, con el modelo y la fecha; se abrevian con «[…]», no se retocan, y la completa queda en la página. Cada una tiene dos archivos: `PÁGINA.conversacion.json` (completa) y `PÁGINA.comentada.json` (fragmentos y notas); `construir.py` se detiene si un fragmento no es literal. No se enlazan conversaciones compartidas en un chat, porque caducan.
- **Dibujo suelto en una página**: `{{figura:nombre|Pie.}}` en un párrafo propio.
- **Datos del alumnado**: ningún ejemplo invita a dárselos a la IA ni a calificar con ella.
- **Redacción**: impersonal, frases de unas veinte palabras, títulos que describen el contenido. Cada dato, con su fuente enlazada y en español si existe.
- **Dibujos**: `recursos/dibujos/gen.py`. Usan los colores del tema y no llevan texto dentro.
- **Antes de dar un cambio por bueno**: `probar-web <página>.html -t ambos -c` y mirar las capturas.
