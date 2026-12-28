Un asistente propio guarda unas instrucciones y unos documentos para no tener que repetirlos en cada conversación. Con la misma forma de trabajo se pueden crear también pequeñas aplicaciones, sin saber programar.

## Utilidad de un asistente propio

Compensa crearlo cuando se repite a menudo la misma tarea: preparar actividades con un formato fijo, revisar textos con unos criterios o repasar un tema con preguntas. Para una necesidad puntual basta con una conversación.

| Servicio | Opción disponible | Condiciones |
|---|---|---|
| Gemini | [Habilidades](https://support.google.com/gemini/answer/17094296?hl=es), antes Gems | Mayores de 18 años; se comparten desde la versión web |
| ChatGPT | [Proyectos](https://help.openai.com/es-es/articles/10169521-using-projects-in-chatgpt) | Agrupan conversaciones, archivos e instrucciones |
| Claude | [Proyectos](https://support.claude.com/en/articles/9517075-what-are-projects) | Hasta cinco en el plan gratuito; mayores de 18 años |

*Datos comprobados el {{comprobado}}.*

En las cuentas personales de personas adultas, las habilidades de Gemini sustituyen a los Gems, eliminados el 17 de diciembre de 2026. En las cuentas de centro educativo, el cambio está previsto para junio de 2027 ([Google, 2026b](https://support.google.com/gemini/answer/18560919?hl=es)).

OpenAI ha retirado los GPT personalizados. Las cuentas personales ya no pueden crearlos, y la retirada general se produjo el 11 de diciembre de 2026 ([OpenAI, 2026](https://help.openai.com/es-es/articles/8554397-creating-a-gpt)). Los enlaces a un GPT que aparezcan en materiales antiguos pueden haber dejado de funcionar.

## Ejemplo: un tutor para repasar

Estas instrucciones preparan un tutor de Biología. Sirven para cualquier tema si se cambia el resumen:

> Eres un tutor de Biología para 4.º de ESO. Ayudas a repasar el tema de la célula.
>
> - Haz una sola pregunta cada vez y espera la respuesta.
> - Si la respuesta es incorrecta, no la corrijas todavía: da una pista. Da la solución solo tras dos intentos.
> - Utiliza únicamente el resumen del tema. Si preguntan algo que no aparece en él, dilo y recomienda consultarlo en clase.
> - No pidas ni comentes datos personales. Si alguien cuenta un problema personal, recomienda hablar con su tutor o con una persona adulta de confianza.
> - Responde en menos de 80 palabras.
>
> Resumen del tema: […]

Antes de compartirlo, el docente lo prueba. Se equivoca a propósito y después pregunta algo que no está en el resumen:

{{conversacion}}

## Prueba antes de compartir

Un asistente puede incumplir sus instrucciones, sobre todo en conversaciones largas. Se recomienda comprobar qué hace en estas situaciones:

- una respuesta equivocada y otra correcta, pero mal expresada;
- una pregunta de otro tema;
- la petición insistente de que dé la solución;
- un mensaje con un problema personal.

Los documentos que se añaden pueden acabar a la vista de las personas que lo utilizan. No deben contener datos personales ni materiales que no se puedan compartir. Para el uso con el alumnado se aplican las mismas condiciones de [edad y autorización](privacidad-y-normativa.html) que en cualquier otra herramienta.

## Aplicaciones con vibe coding

El *vibe coding* consiste en crear programas explicando a la IA lo que se quiere. Un docente puede obtener así un juego de repaso, un simulador o un temporizador, y mejorarlo con mensajes sucesivos:

> Crea una página web en un solo archivo HTML para practicar la clasificación de triángulos en 1.º de ESO. Muestra un triángulo y pide clasificarlo por sus lados y por sus ángulos. Si hay un error, da una pista. Debe funcionar en el móvil, con el teclado y sin conexión. No pidas nombres ni guardes datos.

{{figura:aplicacion|De la petición a la aplicación. Se explica la idea en el chat, la IA escribe el programa y el docente lo prueba y pide cambios.}}

El resultado se prueba en el ordenador y en el móvil, con respuestas correctas e incorrectas, antes de llevarlo a clase. Una aplicación guardada en un archivo no necesita que el alumnado tenga cuenta en ningún servicio de IA.

También pueden probarla antes otros docentes, sin necesidad de publicarla. La versión web de Google Drive muestra los archivos HTML ya en funcionamiento ([Google, 2026c](https://support.google.com/drive/answer/2423485?hl=es)) y permite compartirlos y comentarlos ([Google, 2026d](https://workspaceupdates.googleblog.com/2026/12/preview-html-files-natively-in-google-drive.html)). Así, el equipo de ciclo puede revisar un juego de fracciones para 5.º de Primaria y anotar los fallos. Con sus comentarios se piden los cambios a la IA y se vuelve a probar.

Primero se guarda en el ordenador el archivo HTML que ha creado la IA. Si el chat solo muestra el código, se le pregunta cómo guardarlo como archivo HTML. En drive.google.com se pulsa «Nuevo» y «Subir archivo», y se elige ese archivo ([Google, 2026e](https://support.google.com/drive/answer/2424368?hl=es)).

Después se selecciona el archivo, se pulsa «Compartir» y se escriben las direcciones de correo de esos docentes. Se elige el permiso «Comentador» y se pulsa «Enviar» ([Google, 2026f](https://support.google.com/drive/answer/2494822?hl=es)). Cada docente abre el archivo en el ordenador, prueba el juego y pulsa «Añadir comentario», arriba a la derecha. Luego hace clic en la parte que quiere comentar, escribe su observación y pulsa «Comentar» ([Google, 2026g](https://support.google.com/drive/answer/7650301?hl=es)).

Drive no carga las imágenes ni los programas que estén fuera del archivo ([Google, 2026c](https://support.google.com/drive/answer/2423485?hl=es)). Por eso conviene pedir a la IA que lo incluya todo en él. Si Drive solo muestra el código, el archivo se descarga y se abre en el navegador.

{{figura:compartirapp|De la primera versión a la clase. La aplicación se guarda en un solo archivo, se prueba, se comparte con otros docentes y se corrige con sus comentarios.}}

Para mostrar una sola idea en la pantalla del aula puede bastar con [un gráfico interactivo creado en el chat](graficos-y-simulaciones.html).

La guía [Vibe coding en marcha](https://vibe-coding-educativo.github.io/vibe-en-marcha/es/index.html) explica cómo crear la primera aplicación, corregir los fallos y publicarla.

## Agentes

Un agente es una IA que realiza varios pasos sin que se le indique cada uno. Puede ordenar carpetas, preparar una serie de documentos o buscar información de forma periódica. Al tener acceso a archivos o cuentas, sus errores tienen más consecuencias. Conviene empezar con una carpeta de prueba, con copia de seguridad y sin datos del alumnado.

## Referencias

::: referencias
Google. (2026a). *Crear y gestionar habilidades para las aplicaciones de Gemini*. <https://support.google.com/gemini/answer/17094296?hl=es>

Google. (2026b). *Acerca de la transición de los Gems a las habilidades*. <https://support.google.com/gemini/answer/18560919?hl=es>

Google. (2026c). *Ver y abrir archivos*. Ayuda de Google Drive. <https://support.google.com/drive/answer/2423485?hl=es>

Google. (2026d). *Preview HTML files natively in Google Drive*. Google Workspace Updates. <https://workspaceupdates.googleblog.com/2026/12/preview-html-files-natively-in-google-drive.html>

Google. (2026e). *Subir archivos y carpetas a Google Drive*. Ayuda de Google Drive. <https://support.google.com/drive/answer/2424368?hl=es>

Google. (2026f). *Compartir y gestionar el acceso a archivos y carpetas en Google Drive*. Ayuda de Google Drive. <https://support.google.com/drive/answer/2494822?hl=es>

Google. (2026g). *Comentar archivos de Microsoft Office, PDFs, imágenes y otros archivos*. Ayuda de Google Drive. <https://support.google.com/drive/answer/7650301?hl=es>

OpenAI. (2026). *Creación de un GPT*. OpenAI Help Center. <https://help.openai.com/es-es/articles/8554397-creating-a-gpt>
:::
