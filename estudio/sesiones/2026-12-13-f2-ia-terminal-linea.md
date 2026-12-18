# 2026-12-13 · Tutor · Fase 2, interludio A: terminal y shell, las partes de la línea

- **Fase:** 2, interludio A (cápsulas 1 a 3). **Tutor:** Tutor. En español; escritorio (WSL).
- Empezó el 2026-12-13 y terminó en la madrugada del 2026-12-14 (hora local). El cierre con el Escriba se hizo
  el 2026-12-18, a partir de la transcripción de la sesión.

## Qué se vio

1. **Panorama del interludio A:** terminal y shell, partes de la línea, directorios y archivos, permiso de
   ejecución y `./`, la ayuda del sistema.
2. **Cápsula 1, otra vez (a pedido suyo):** por qué se llama *shell* (cáscara que envuelve al sistema
   operativo); la terminal es la ventanilla y el shell, el recepcionista; el recorrido de `./siete`. La
   terminal transporta cadenas y el shell les da sintaxis y significado.
3. **La ventanilla es teclado *y* pantalla** (pregunta suya: «¿es un gran teclado?»): el texto viaja en los dos
   sentidos. Las terminales originales eran aparatos físicos.
4. **El shell pide, no ordena** (pregunta suya): es un programa común, sin privilegios; toca la puerta con
   `syscall` y el dueño puede negarse.
5. **Cápsula 2 · Las partes de la línea:** el shell corta por los espacios; comando (w₀), argumentos y
   opciones. La línea vista como tupla.
6. **Quién firma el error:** `hola` falla en w₀ (firma el shell); `-Z9` falla en w₁ (firma `gcc`). `gcc` no
   ejecuta `-Z9`: lo lee e interpreta.
7. **El recorrido de `gcc -S siete.c` en seis pasos** (pregunta suya, antes de la cápsula 3): el shell
   corta y pide, el dueño revisa y carga, el carpintero ejecuta, el shell espera. `siete.c` es un dato, no se
   ejecuta.
8. **Cápsula 3 · Directorios y rutas:** presentada; su pregunta quedó para la sesión siguiente.

## Microtareas y preguntas

- **`./siete`: quién dibuja, quién entiende, quién carga.** No la respondió: pidió que se redefinieran
  terminal y shell, y la explicación ya traía las respuestas.
- **`hola` no existe: quién lo detecta y redacta el mensaje, y quién lo dibuja.** **Correcta, solo:** «tiene
  que ser shell el primero en darse cuenta […] la terminal sólo lo muestra». Salida real en su Ubuntu: un
  programa ayudante redacta el mensaje y sugiere nombres (`Command 'hola' not found, did you mean…`).
- **Partes de `gcc -S -O2 siete.c`.** **Parcial:** comando y opciones bien, y también que las opciones son
  argumentos. Tomó `-S -02 siete.c` como **un** argumento (son tres) y escribió `-02` con cero (es la letra O).
- **`-Z9`: ¿se queja el shell o `gcc`?** **Correcta, solo:** «se queja gcc, porque es un argumento pasado
  directamente a gcc». Matiz de palabra: dijo que `gcc` «ejecuta» `-Z9`; lo lee e interpreta.
- **Su propia síntesis** (pregunta suya): «son los programas los que corren […] es shell quien llama al
  dueño […] el dueño aprueba la llamada y carga él mismo las instrucciones». **Correcta.**
- **Cápsula 3, rutas relativas:** pendiente (se respondió el 2026-12-16).

## Dudas abiertas y gaps

- **Una línea es una lista de palabras, no una cadena:** creía que `gcc` recibe `-S -O2 siete.c` como un
  solo argumento. Corregido; sin ejercicio equivalente todavía.
- **`-O2` con la letra O, no con cero.**
- **«Ejecutar» frente a «interpretar»:** se ejecuta el programa; sus argumentos se leen.

## Auditoría de prerrequisitos

- Ninguna pregunta pidió algo sin presentar (`-S` y `-O2` son del tema 1).
- Se mencionaron sin presentar: *kernel* (núcleo), de la Fase 3, al explicar el nombre *shell*; el permiso de
  ejecución, que se anunció como cápsula propia del interludio; los privilegios del dueño («el shell es un
  programa sin privilegios especiales»), de la Fase 3.

## Extensiones a la metáfora

- **El shell es la cáscara** que envuelve al dueño: tú tocas la cáscara, no el interior.
- **La ventanilla es teclado y pantalla**, no solo teclado.
- **Quién firma el error:** el que firma el mensaje te dice en qué parte de la línea buscar.

## Conceptos

- **Presentados (`●`):** comando, argumentos y opciones; directorio, ruta absoluta y relativa, directorio
  actual y `pwd` (cápsula 3).
- **Comprendidos (`✔`):** terminal y shell (detectó solo quién lee y quién solo muestra en `hola`, y explicó
  con sus palabras quién pide y quién carga).
- **Mencionados sin presentar (`◐`):** kernel; privilegios del SO (modo usuario y modo kernel).

## Para el sitio

- Pidió guardar textual cuatro bloques: el recorrido de `./siete`, «el shell pide, no ordena», la cápsula 2
  completa y la regla de quién firma el error. Están en `pendientes-contenido.md`, en español; falta el inglés.
