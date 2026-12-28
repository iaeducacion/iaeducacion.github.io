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

Para mostrar una sola idea en la pantalla del aula puede bastar con [un gráfico interactivo creado en el chat](graficos-y-simulaciones.html).

La guía [Vibe coding en marcha](https://vibe-coding-educativo.github.io/vibe-en-marcha/es/index.html) explica cómo crear la primera aplicación, corregir los fallos y publicarla.

## Agentes

Un agente es una IA que realiza varios pasos sin que se le indique cada uno. Puede ordenar carpetas, preparar una serie de documentos o buscar información de forma periódica. Al tener acceso a archivos o cuentas, sus errores tienen más consecuencias. Conviene empezar con una carpeta de prueba, con copia de seguridad y sin datos del alumnado.

## Referencias

::: referencias
Google. (2026a). *Crear y gestionar habilidades para las aplicaciones de Gemini*. <https://support.google.com/gemini/answer/17094296?hl=es>

Google. (2026b). *Acerca de la transición de los Gems a las habilidades*. <https://support.google.com/gemini/answer/18560919?hl=es>

OpenAI. (2026). *Creación de un GPT*. OpenAI Help Center. <https://help.openai.com/es-es/articles/8554397-creating-a-gpt>
:::
