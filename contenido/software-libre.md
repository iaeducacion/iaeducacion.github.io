Algunos modelos de IA se pueden descargar y utilizar en el propio ordenador. Los textos no salen del equipo, no hacen falta cuentas y se puede trabajar sin conexión, aunque la calidad suele ser menor que la de los servicios en línea.

## Libre, abierto y local

Son conceptos distintos que se confunden a menudo:

- **Software libre**: se puede utilizar, estudiar, modificar y compartir.
- **Modelo de pesos abiertos**: se puede descargar y utilizar, pero no siempre se explica con qué datos se ha entrenado.
- **IA de código abierto**: según la Open Source Initiative, además del modelo deben publicarse el código y una información detallada sobre los datos de entrenamiento ([OSI, 2024](https://opensource.org/ai/open-source-ai-definition)).
- **IA local**: funciona en el propio equipo, tanto si es libre como si no.

{{figura:local|En un servicio en línea, el texto viaja a los servidores de una empresa. Con un modelo local, todo ocurre dentro del ordenador.}}

## Un asistente en el ordenador

| Programa | Características |
|---|---|
| [Jan](https://www.jan.ai/) | Programa libre con aspecto de chat. Es la opción más sencilla para empezar. |
| [Ollama](https://ollama.com/) | Programa libre que descarga y ejecuta modelos. Otros programas lo utilizan como motor. |

Jan orienta sobre la memoria necesaria en los equipos Mac: 8 GB para modelos de 3000 millones de parámetros, 16 GB para los de 7000 millones y 32 GB para los de 13 000 millones ([Jan, 2026](https://github.com/janhq/jan)). Los parámetros dan una idea del tamaño del modelo. En un equipo sin tarjeta gráfica potente, las respuestas pueden tardar.

Para la primera prueba:

1. Se instala Jan desde su página oficial.
2. Se elige un modelo pequeño de los que recomienda el programa.
3. Se desconecta Internet y se le pide que simplifique un texto breve.
4. Se compara el resultado con el de un asistente en línea.

{{figura:primeraprueba|La primera prueba de un asistente en el propio ordenador.}}

Los modelos pequeños se defienden bien al resumir o reescribir un texto que se les da. Se equivocan más con los datos, el cálculo y las lenguas con menos presencia en Internet.

El uso local reduce los riesgos para la privacidad, pero no exime de cumplir la normativa. Los datos del alumnado siguen necesitando la autorización del centro.

## Voz, imagen y traducción

- **[Vibe](https://thewh1teagle.github.io/vibe/)**: transcribe audio y vídeo en el propio ordenador. Utiliza Whisper, un modelo publicado por OpenAI con licencia libre.
- **[Piper](https://github.com/OHF-Voice/piper1-gpl)**: convierte texto en voz sin conexión. Requiere conocimientos técnicos.
- **[ComfyUI](https://www.comfy.org/)**: genera imágenes con modelos locales. Necesita una buena tarjeta gráfica.
- **[LibreTranslate](https://libretranslate.com/)**: traductor libre que un centro puede instalar en su propio servidor.

## Entrenamiento de un modelo en clase

[LearningML](https://web.learningml.org/) está pensado para enseñar cómo aprende una máquina. El alumnado reúne ejemplos de textos o imágenes, entrena un modelo, comprueba sus aciertos y lo utiliza en un programa de Scratch.

Una actividad de dos sesiones puede desarrollarse así:

1. Los equipos recogen frases amables y desagradables, escritas por ellos mismos.
2. Entrenan un modelo para distinguirlas.
3. Otro equipo intenta engañarlo con ironías o palabras nuevas.
4. Se añaden ejemplos y se comprueba si mejora.
5. Se debate qué ocurriría si ese modelo decidiera a quién se expulsa de un chat.

Con esta actividad se entiende que los errores dependen en gran parte de los ejemplos elegidos.

## Referencias

::: referencias
Jan. (2026). *Jan* [Software]. GitHub. <https://github.com/janhq/jan>

Open Source Initiative. (2024). *The Open Source AI Definition 1.0*. <https://opensource.org/ai/open-source-ai-definition>
:::
