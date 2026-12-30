La inteligencia artificial (IA) generativa da mejores resultados cuando se conversa con ella. Se le explica la situación, se lee la respuesta con atención y se le piden cambios hasta que el resultado sirve para la clase. Vale cualquier asistente que autorice el centro. Los principales tienen un plan gratuito, como muestra la [Comparación de asistentes](asistentes.html).

## Una conversación comentada

Una docente quiere preparar una actividad de Biología de una hora. Su alumnado diseña experimentos en los que cambian dos variables a la vez y no se da cuenta. Junto a cada mensaje suyo se comenta por qué ayuda.

{{conversacion}}

## Información que conviene dar

La IA no conoce el centro ni el grupo, y rellena los huecos con suposiciones. Anthropic, la empresa que desarrolla Claude, compara a su asistente con «un empleado brillante pero nuevo que carece de contexto» ([Anthropic, 2026](https://platform.claude.com/docs/es/build-with-claude/prompt-engineering/claude-prompting-best-practices)). Al empezar conviene explicarle:

- **La edad y la materia**, junto con el punto en el que se encuentra el grupo.
- **La dificultad que se quiere resolver.** Es el dato que más cambia la respuesta, ya que permite proponer algo distinto de una actividad genérica.
- **Las condiciones del aula**, como el tiempo, los agrupamientos y los medios disponibles.
- **El tipo de respuesta que se espera**: varias ideas breves, un borrador completo o una opinión.

{{figura:contexto|Cuatro datos que mejoran la respuesta desde el primer mensaje.}}

El mensaje que se escribe a una IA se llama ***prompt***. Existen fórmulas para redactarlo, como indicar siempre un papel, una tarea y un contexto. Pueden servir de recordatorio, pero no es necesario aprenderlas, porque los datos que faltan se añaden en el mensaje siguiente.

## Cambios que se pueden pedir

La primera respuesta es un borrador. OpenAI, la empresa de ChatGPT, también recomienda empezar con un mensaje inicial, revisar la respuesta y ajustar la petición según el resultado ([OpenAI, 2026](https://help.openai.com/es-es/articles/10032626-prompt-engineering-best-practices-for-chatgpt)). Las peticiones siguientes funcionan mejor si incluyen el motivo:

| Situación | Ejemplo de mensaje |
|---|---|
| La propuesta no cabe en la clase | «Me quedan 50 minutos. ¿Qué quitarías?» |
| El nivel no es adecuado | «Es demasiado fácil para este grupo. Mantén el caso, pero esconde mejor el segundo error.» |
| Hay una parte que gusta y otra que no | «Conserva el caso y cambia solo el reparto del tiempo.» |
| Se duda de la propia idea | «Dime con franqueza qué inconvenientes le ves.» |
| La respuesta es demasiado larga | «Dame solo el esquema. Después decidiré qué parte desarrollamos.» |

Pedir los inconvenientes es especialmente útil, porque los asistentes tienden a dar la razón a la persona con la que hablan, como se comprobó en 2023 en un estudio con cinco de ellos ([Sharma et al., 2023](https://arxiv.org/abs/2310.13548)). Cuando la conversación cambia de tema o se ha enredado, es preferible empezar otra, ya que los mensajes anteriores influyen en las respuestas.

También se puede [conversar por voz y con la cámara](voz-y-camara.html), con algunas precauciones.

## Datos que no deben escribirse

En la conversación no se escriben nombres, calificaciones, informes ni ningún otro dato que permita identificar al alumnado. La guía del Instituto Nacional de Tecnologías Educativas y de Formación del Profesorado (INTEF) advierte de que «cualquier detalle compartido puede ser almacenado, tratado o reutilizado según las condiciones del servicio» ([INTEF, 2026, p. 10](https://www.libreria.educacion.gob.es/libro/guia-sobre-el-uso-de-la-inteligencia-artificial-en-el-ambito-educativo_187146/)). Para adaptar una actividad basta con describir la dificultad: «una parte del grupo lee con lentitud».

## Comprobaciones antes de llevarlo a clase

La IA puede presentar un dato falso con la misma seguridad que uno correcto. Antes de utilizar el resultado conviene:

- **Contrastar los datos**, las fechas y las citas con una fuente fiable.
- **Resolver la actividad** como lo haría el alumnado, para detectar errores y calcular el tiempo.
- **Revisar que se ajusta** al currículo y a los criterios de evaluación propios.

La decisión final corresponde siempre al profesorado, que conoce al grupo y responde de los materiales que utiliza.

## Referencias

::: referencias
Anthropic. (2026). *Mejores prácticas de prompting*. Claude Platform Docs. <https://platform.claude.com/docs/es/build-with-claude/prompt-engineering/claude-prompting-best-practices>

Instituto Nacional de Tecnologías Educativas y de Formación del Profesorado. (2026). *Guía sobre el uso de la inteligencia artificial en el ámbito educativo* (versión 2.0). <https://www.libreria.educacion.gob.es/libro/guia-sobre-el-uso-de-la-inteligencia-artificial-en-el-ambito-educativo_187146/>

OpenAI. (2026). *Buenas prácticas de ingeniería de prompts para ChatGPT*. OpenAI Help Center. <https://help.openai.com/es-es/articles/10032626-prompt-engineering-best-practices-for-chatgpt>

Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S. R., Cheng, N., Durmus, E., Hatfield-Dodds, Z., Johnston, S. R., Kravec, S., Maxwell, T., McCandlish, S., Ndousse, K., Rausch, O., Schiefer, N., Yan, D., Zhang, M., y Perez, E. (2023). *Towards understanding sycophancy in language models*. arXiv. <https://arxiv.org/abs/2310.13548>
:::
