Algunos asistentes pueden responder con un gráfico que tiene controles: se cambia un valor y se ve el efecto. El docente lo prepara sin programar y lo proyecta, de modo que el alumnado no necesita ninguna cuenta.

::: resumen
- Un buen gráfico deja ver una sola idea, con uno o dos controles.
- El docente lo comprueba antes de clase.
- El alumnado escribe su predicción antes de que se mueva nada.
:::

## Asistentes que lo ofrecen

{{dentro|Disponibilidad en ChatGPT, Claude y Gemini.}}

| Asistente | Disponibilidad | Conviene saber |
|---|---|---|
| ChatGPT | [Todos los planes](https://openai.com/es-ES/index/new-ways-to-learn-math-and-science-in-chatgpt/), con la sesión iniciada | Tiene explicaciones interactivas de más de 70 conceptos de matemáticas y ciencias. También puede incluir [elementos interactivos](https://help.openai.com/es-es/articles/20001598-intelligent-ui-in-chatgpt) en otras respuestas. |
| Claude | [Todas las cuentas](https://support.claude.com/es/articles/13979539-custom-visuals-in-chat-and-cowork), en versión de prueba | Funciona en la web y en la aplicación de escritorio. No se ve en las aplicaciones para móvil. |
| Gemini | [Cuentas personales](https://blog.google/innovation-and-ai/products/gemini-app/3d-models-charts/) y [de Google Workspace](https://workspaceupdates.googleblog.com/2026/08/generate-interactive-simulations-and-models-in-the-Gemini-app.html) | Para las cuentas personales, Google no menciona una suscripción e indica que se elija el modelo Pro. La nota de agosto sobre Workspace avisa de que hay límites de uso, sin detallarlos. |

*Datos comprobados el {{comprobado}}.*

En abril de 2026, Google excluía expresamente las cuentas educativas y las de Workspace ([Google, 2026a](https://blog.google/innovation-and-ai/products/gemini-app/3d-models-charts/)). En agosto anunció la función para todos los clientes de Google Workspace y también para los usuarios que cumplan una edad mínima, que no concreta ([Google, 2026b](https://workspaceupdates.googleblog.com/2026/08/generate-interactive-simulations-and-models-in-the-Gemini-app.html)). Esa segunda nota no menciona las cuentas de los centros educativos, así que conviene comprobar antes si la función aparece.

## Datos para la petición

{{dentro|Cuatro datos y un mensaje completo para la función afín.}}

Un gráfico útil para clase deja ver una sola idea. Antes de pedirlo se deciden cuatro cosas:

1. **El concepto y el curso.** Con ellos se ajustan el vocabulario y los números.
2. **Lo que se mueve.** Bastan uno o dos controles, con su valor mínimo y máximo.
3. **Lo que se observa.** Puede ser un punto que no cambia, una curva que se aplana o una cantidad que se duplica.
4. **Lo que no debe aparecer.** Si el gráfico lleva escrita la explicación, el grupo ya no tiene que buscarla.

Si el gráfico tiene ejes, se indica además su valor mínimo y máximo, y que no cambien al mover los controles.

## Un ejemplo para mover: la recta de 3.º de ESO

Este gráfico sobre la función afín se ha hecho en tres mensajes. El primero reúne todos esos datos, pero el resultado se veía muy pequeño en el móvil y se corrigió con el segundo. El tercero separó dos números del eje horizontal que se confundían en la pantalla ancha. Los dos controles cambian la pendiente (m) y la ordenada en el origen (n), con el ratón o con el dedo. Al cambiar la pendiente quedan en azul claro las rectas anteriores, que sirven para comparar. Se quitan con el botón «Borrar rastro».

{{interactivo:rectaafin|La recta y = mx + n, con un control para la pendiente y otro para la ordenada en el origen.}}

Los gráficos de los asistentes de la tabla aparecen dentro de la conversación. Este ejemplo es un archivo HTML, es decir, una página web guardada en un archivo, porque así lo pide la última frase del primer mensaje. Una vez descargado, se abre en el navegador del ordenador, sin conexión y sin cuenta en ningún servicio de IA. Se puede proyectar o enviar al alumnado por el aula virtual.

En algunos móviles y tabletas, sobre todo en iPhone y iPad, el archivo puede abrirse sin que funcionen los controles. Para este ejemplo basta con enviar el enlace de «Abrir en grande», que necesita conexión. Antes de enviar un gráfico propio conviene probarlo en un móvil y, si algo no se ve bien, pedir el cambio en otro mensaje.

Si el chat solo muestra el código, se le pregunta cómo guardarlo como archivo HTML. En [Asistentes propios y vibe coding](asistentes-propios.html) se explica cómo compartir ese archivo con otros docentes. También se enlaza allí una guía para publicarlo, de modo que el alumnado lo abra con un enlace.

Para obtener el gráfico dentro de la conversación, se cambia la última frase del primer mensaje por «Muéstralo aquí, en el chat». Si el asistente contesta solo con texto, se repite la petición de otra forma: «muéstralo como un gráfico con controles que yo pueda mover».

## Una conversación para decidir el gráfico

{{dentro|Un docente de Física y Química prepara una simulación sobre los gases.}}

Cuando no está claro qué conviene mover, primero se habla del diseño y al final se obtiene el prompt. Un docente de Física y Química prepara así una simulación sobre la presión y el volumen de un gas.

{{conversacion}}

La conversación termina con el prompt y no muestra el gráfico. Falta decidir la escala del eje vertical y enviar el prompt a un asistente que cree gráficos. Después se comprueba el resultado con las tres parejas de valores.

## Ideas para distintas materias

{{dentro|Cuatro ejemplos, de Primaria a 4.º de ESO.}}

| Materia y curso | Qué se mueve | Qué se pregunta |
|---|---|---|
| Matemáticas, 5.º de Primaria | La base de un rectángulo que siempre tiene 20 cm de perímetro | ¿Cambia el área? ¿Cuándo es mayor? |
| Geografía, 1.º de ESO | La latitud de un lugar y la época del año | ¿Dónde cambian más las horas de luz? |
| Música, 1.º de ESO | La frecuencia y la amplitud de una onda | ¿Qué control hace el sonido más agudo y cuál lo hace más fuerte? |
| Economía, 4.º de ESO | Los años y el tipo de interés de un ahorro | ¿Se gana lo mismo cada año? |

## Actividad: predecir, mover y explicar

{{dentro|40 minutos para 3.º de ESO con la pantalla del aula.}}

La predicción se escribe antes de mover nada. En un estudio sobre demostraciones en clase, los estudiantes que solo miraban no entendían mejor los conceptos que los que no las habían visto. Los que predecían antes el resultado mostraron una comprensión significativamente mayor ([Crouch et al., 2004](https://works.swarthmore.edu/fac-physics/203)). El estudio no analizó gráficos creados con IA, pero la forma de trabajar se puede aplicar a ellos.

Esta propuesta para 3.º de ESO dura unos 40 minutos. Se puede hacer con la recta de esta página y solo necesita la pantalla del aula:

1. **Punto de partida (5 minutos).** Se proyecta la recta y = x + 2 y se comenta por dónde corta al eje vertical.
2. **Predicción (8 minutos).** Cada pareja dibuja en papel cómo quedará la recta al duplicar la pendiente y escribe por qué.
3. **Comparación (7 minutos).** Se copian en la pizarra dos o tres dibujos distintos, sin decir cuál es correcto.
4. **Movimiento (5 minutos).** El docente lleva la pendiente de 1 a 2, despacio. El grupo dice qué cambia y qué sigue igual.
5. **Explicación (10 minutos).** Cada pareja escribe la diferencia entre lo que había previsto y lo que ha visto.
6. **Caso nuevo (5 minutos).** Se predice qué ocurrirá con pendiente −1. Si se usa la recta de esta página, se pulsa «Borrar rastro» para quitar las rectas anteriores. Después se comprueba en la pantalla.

La explicación debería recoger dos ideas. La recta sigue pasando por el punto (0, 2) y, por cada unidad que avanza, ahora sube dos en lugar de una.

{{figura:pendiente|Lo previsto y lo que se ve. En el papel, una pareja ha dibujado una recta paralela más alta. En la pantalla, la recta gira alrededor del punto donde corta al eje vertical.}}

## Comprobaciones antes de proyectarlo

{{dentro|Seis puntos que se revisan con antelación.}}

El gráfico puede tener un error o no aparecer. Anthropic avisa, por ejemplo, de que la calidad y la complejidad de los que crea Claude varían ([Anthropic, 2026](https://support.claude.com/es/articles/13979539-custom-visuals-in-chat-and-cowork)). Por eso se prepara con antelación y se revisa:

- **La fórmula.** Se calculan a mano dos o tres valores. En y = 2x + 2, si x vale 3, la recta tiene que pasar por 8.
- **Las unidades.** Deben estar escritas y ser las que se usan en clase.
- **Los ejes.** Si la escala cambia sola al mover el control, puede parecer que la recta no se ha movido. En ese caso se pide que los ejes queden fijos.
- **Los extremos.** Se lleva cada control al mínimo, al máximo y al cero. Con pendiente 0, la recta debe quedar horizontal.
- **Lo que se ha simplificado.** Una simulación deja cosas fuera, y conviene decirlo en clase.
- **El equipo del aula.** Se prueba en el mismo ordenador y con la misma cuenta que se vayan a utilizar.

## Cómo conservarlo para la clase

{{dentro|Descargarlo y tener capturas por si falla la conexión.}}

Un gráfico del chat puede no estar disponible más tarde. Los de Claude son «efímeros por defecto», aunque se pueden descargar como archivo o guardar como artefacto, que es un documento aparte de la conversación ([Anthropic, 2026](https://support.claude.com/es/articles/13979539-custom-visuals-in-chat-and-cowork)). Las páginas consultadas de ChatGPT y Gemini no explican cómo descargarlos. Otra posibilidad es pedir el gráfico desde el principio en un archivo HTML, como el de la recta.

Si se descarga en formato HTML, se abre en el navegador y se comprueba que los controles funcionan. También es útil guardar dos capturas, una del estado inicial y otra del final. Con ellas se puede hacer la actividad si falla la conexión.

## Otras opciones

{{dentro|Simulaciones ya hechas y aplicaciones propias.}}

**Una simulación ya hecha.** Para muchos temas es la opción más segura. PhET, de la Universidad de Colorado, ofrece simulaciones gratuitas de ciencias y matemáticas, y afirma que evalúa cada una para garantizar su eficacia educativa ([PhET, 2026](https://phet.colorado.edu/es/about)). Tiene una sobre [la pendiente y el punto de corte de una recta](https://phet.colorado.edu/es/simulations/graphing-slope-intercept). El chat interesa cuando no existe la que se busca o se necesitan otros datos.

**Una aplicación propia.** Compensa crearla cuando hace falta algo más que un gráfico, como preguntas, pistas o varias pantallas. Se explica en [Asistentes propios y vibe coding](asistentes-propios.html).

{{figura:graficointeractivo|Del concepto a la clase. Se decide qué se mueve y qué se observa, se comprueba el gráfico y el grupo predice antes de verlo.}}

## Referencias

::: referencias
Anthropic. (2026). *Elementos visuales personalizados en chat y Cowork*. Centro de ayuda de Claude. <https://support.claude.com/es/articles/13979539-custom-visuals-in-chat-and-cowork>

Crouch, C. H., Fagen, A. P., Callan, J. P., y Mazur, E. (2004). Classroom demonstrations: Learning tools or entertainment? *American Journal of Physics*, *72*(6), 835-838. <https://works.swarthmore.edu/fac-physics/203>

Google. (2026a). *The Gemini app can now generate interactive simulations and models*. <https://blog.google/innovation-and-ai/products/gemini-app/3d-models-charts/>

Google. (2026b). *Generate interactive simulations and models in the Gemini app*. Google Workspace Updates. <https://workspaceupdates.googleblog.com/2026/08/generate-interactive-simulations-and-models-in-the-Gemini-app.html>

OpenAI. (2026a). *Nuevas formas de aprender matemáticas y ciencias en ChatGPT*. <https://openai.com/es-ES/index/new-ways-to-learn-math-and-science-in-chatgpt/>

OpenAI. (2026b). *La interfaz inteligente en ChatGPT*. OpenAI Help Center. <https://help.openai.com/es-es/articles/20001598-intelligent-ui-in-chatgpt>

PhET. (2026). *Acerca de PhET*. Universidad de Colorado. <https://phet.colorado.edu/es/about>
:::
