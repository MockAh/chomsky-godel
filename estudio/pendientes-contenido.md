# Pendientes de contenido para el sitio

> El Escriba anota aquí, al cierre de sesión, cuando un concepto consolidado debería reflejarse en una
> lección del sitio (`temas/…`). Cada entrada: fecha, tema del sitio, qué cambiar y por qué. Se atienden
> en una rama aparte, siempre en los dos idiomas (`.html` y `.en.html`, P-36), y entran con aprobación del estudiante.

## 2026-11-22 · Mapa de la CPU (`temas/cpu/mapa.html`): la libreta tiene varias marcas

- **Atendido 2026-11-24** (P-32): sección «En el taller» del Mapa de la CPU, v0.2.

- **Qué cambiar:** que la libreta (`rflags`) muestre más marcas que ZF (al menos SF y CF) y quién escribe en
  ella: las cuentas de la ALU (`sub`, `cmp`) sí; `mov` y los saltos (`je`) no, solo la leen. Opcional:
  mostrarla como gdb, con la lista de marcas encendidas (`[ PF ZF IF ]`).
- **Por qué:** en la sesión `sesiones/2026-11-22-reto-f1-mt3-mt4.md` el estudiante creía que solo `cmp`
  dejaba marcas y no sabía leer los corchetes de `$eflags`; quedó consolidado al verlo en gdb. La lección no
  menciona las marcas.

## 2026-11-23 · Mapa de la CPU (`temas/cpu/mapa.html`): el dedo de lectura y `[ ]`

- **Atendido 2026-11-24** (P-32): sección «En el taller» del Mapa de la CPU, v0.2.

- **Qué cambiar:** mostrar un registro que guarda un **número de estante** (`rsi`) y un arreglo en el
  almacén (`piezas: db 5, 3, 8, 2`). Al avanzar, que se vea que `inc rsi` cambia el número sin tocar las
  piezas y que solo `[rsi]` trae la pieza a la mesa. Opcional: el estante vecino al final del arreglo.
- **Por qué:** en la sesión `sesiones/2026-11-23-reto-f1-mt5-cierre.md` el estudiante confundió dos veces
  estante y pieza; lo destrabó una tabla con direcciones concretas (`0x402000` → 5). Es la base de los
  punteros de Fase 2.

## 2026-12-08 · Fase 2, tema 1 (lección nueva o intro de Fase 2): el compilador como escriba

- **Atendido 2026-12-10:** pestaña IV «Tema 1 · De C a Assembly» de Fase 2 (v0.3), unida a `main` con aprobación del estudiante; sin desplegar.

- **Qué cambiar:** abrir la lección de C con esta frase, que el estudiante pidió conservar tal cual (EN; dar
  su versión ES): «In Phase 1 you wrote the instruction sheet yourself, line by line. In C you write
  something shorter, and a scribe (the compiler, gcc) writes the sheet for you.» Aclarar qué es «la hoja»
  literalmente: el código máquina (bytes) en `.text`, del que el `.asm` es el borrador legible. El
  estudiante pidió conservar también esta (EN; dar versión ES): «The machine code: the bytes stored in
  memory that the finger (rip) moves over. mt2.asm and mt5.asm are the readable drafts of a sheet. nasm +
  ld turn each one into the real sheet, the bytes inside the executable. So "sheet" means those bytes, and
  the .asm is how we read them.» Y también esta (EN; dar versión ES):
  «A scribe is a program: gcc is itself a sheet that the owner loads into the storeroom when you run it.
  Different scribes (gcc, clang), versions or flags can write different sheets from the same .c. There is
  one limit. Every scribe must write a sheet that behaves the same way. Here, that means "exit with 7". The
  C standard defines what the program means, not which instructions to use. Math angle: a .c file doesn't
  name one sheet. It names an equivalence class of sheets (same observable behavior). Each scribe picks one
  representative: -O0 the long one, -O2 the short one.»
- **Cadena para la lección:** `.c` → escriba (`gcc`) → `.s` → mecanógrafo (`as`) → `.o` (*object file*:
  bytes en hojas sueltas, con huecos) → encuadernador (`ld`) une las hojas y llena los números de estante →
  ejecutable en la bodega (disco) → el dueño (SO) lo lleva al almacén (RAM) al correrlo.
- **Por qué:** sesión 2026-12-08 (Tutor, Fase 2 tema 1): el estudiante dijo que esa línea le ayudó mucho.

## 2026-12-10 · Fase 2, tema 1 (misma lección que la entrada anterior): biblioteca, compilar vs. encuadernar, hoja de arranque

- **Atendido 2026-12-10:** pestaña IV «Tema 1 · De C a Assembly» de Fase 2 (v0.3), unida a `main` con aprobación del estudiante; sin desplegar.

- **Qué cambiar:** añadir estos tres párrafos, que el estudiante pidió conservar tal cual (ES; dar su versión EN):
  1. «**Concepto: biblioteca (library).** Una biblioteca es un conjunto de hojas que otros ya escribieron,
     compiladas y guardadas en la bodega (el disco). Sirven para trámites que casi todo programa necesita.
     **libc** es la biblioteca estándar de C, la que acompaña a casi todo programa en C. Entre sus hojas está,
     por ejemplo, la de **terminar el programa**. En el taller: un **archivo de hojas prefabricadas**. No todas
     llegan igual a tu programa. Las hojas de arranque (como `crt1.o`) el encuadernador (`ld`) las **copia** a tu
     cuaderno. Las de libc normalmente no: libc es una **biblioteca compartida**, y el encuadernador solo anota
     «este cuaderno necesita libc». Al correr el programa, **el dueño** la trae al almacén y la conecta.»
     (Ajustado el 2026-12-10 a pedido del estudiante: la versión original decía que `ld` une las hojas de libc.)
  2. «**«Compiladas» es un término técnico, no una metáfora.** Compilar es lo que hace el escriba (`gcc`):
     convierte un borrador en C en hoja. En rigor el escriba produce el `.s` y el mecanógrafo lo pasa a bytes,
     pero en el uso común «compilar» nombra todo ese tramo, de `.c` a hojas sueltas `.o`. Así que una biblioteca
     son **hojas ya compiladas**: alguien escribió el borrador en C, el escriba y el mecanógrafo lo convirtieron
     en bytes hace tiempo, y quedaron guardadas en la bodega. Tu programa no las vuelve a compilar: solo se
     **unen** a las tuyas (las de arranque, el encuadernador; las compartidas, como libc, el dueño al correr el programa). Compilar es *escribir la hoja*; encuadernar es *juntar hojas*.
     Son dos pasos distintos.»
  3. «**Concepto: la hoja de arranque.** El dueño siempre pone el dedo en `_start`, igual que en Fase 1. En C,
     tú no escribes `_start`: viene en una hoja suelta prefabricada, `crt1.o`, que acompaña a libc. El
     encuadernador la une a tu `main` sin que se lo pidas. Esa hoja prepara el taller y luego manda el dedo a
     tu `main`.»
  4. «**`main` no está en `crt1.o`.** `main` es **tu** función: la que escribes en tu `.c`
     (`int main(void){ return 7; }`). Termina en tus hojas sueltas, no en las prefabricadas. Lo que hay en
     `crt1.o` es `_start`.»
  5. «Entonces, ¿por qué `_start` va primero? Porque el encuadernador anota en el ejecutable **en qué estante
     empieza** (el punto de entrada), y anota el de `_start`. El dueño pone el dedo ahí. Es la misma regla que
     en Fase 1. Lo único que cambió es **quién escribió** `_start`: antes tú (`mt2.asm`), ahora `crt1.o`.»
- **Por qué:** sesión 2026-12-10 (Tutor, Fase 2 tema 1): el estudiante preguntó quién llama a `main`; los
  pidió para el sitio (el 4 y el 5 corrigen que creyera que `main` vive en `crt1.o`). Metáfora nueva: el **archivo de hojas prefabricadas** (biblioteca) y la **hoja de
  arranque** (`crt1.o`), para `lenguaje-compartido.md`.

## 2026-12-10 · Fase 2, tema 1 (`temas/fase-2/leccion.html`, §8): el número del trámite de salida de libc

- **Qué cambiar:** el cuarto paso de «¿Quién toca la puerta del dueño con el 7?» dice que libc hace `syscall`
  con `rax = 60`. En glibc, `exit` termina con el trámite `exit_group` (`rax = 231`), que cierra todos los hilos
  del proceso; el 60 es el `exit` que el estudiante usó en Fase 1. Matizar: «el mismo tipo de trámite que en
  Fase 1 (glibc usa el número 231, `exit_group`; lo verás en Fase 3)», o quitar el número. En `.html` y `.en.html`.
- **Por qué:** imprecisión del Tutor detectada por el Escriba al cierre de la sesión 2026-12-10
  (`sesiones/2026-12-10-f2-t1-arranque.md`). Puede comprobarse con `strace ./siete` cuando `strace` esté presentado.

## 2026-12-12 · Fase 2, tema 1 (`temas/fase-2/leccion.html`, secciones nuevas tras §8): función en C, retorno y `strip`

- **Qué cambiar:** añadir lo que sigue. 1, 2, 4 y 5 los pidió el estudiante (EN, conservar el texto; dar su
  versión ES); 3 y 6 son añadidos del Tutor, que él autorizó («add anything that you consider relevant»).
  1. **Definición completa:** «**Function in C.** A **function** is a block of instructions with a name. Others
     can send the finger to it, and when it finishes, it leaves an answer and the finger returns to whoever
     called it.»
     Partes de `int main(void) { return 7; }`:
     - «`int`: the kind of answer it gives, a whole number (exact sizes come in Topic 2).»
     - «`main`: its name. In the sheet, this is a label, so a shelf number.»
     - «`(void)`: what it receives. Here, nothing.»
     - «`{ … }`: the body, meaning the work it does.»
     - «`return 7;`: leave 7 as the answer and go back.»

     «**In the workshop:** a section of the sheet with its own title. The finger jumps there, the work gets done,
     the answer stays on the table, and the finger returns.»
     «**Math connection:** the first line reads like a signature, `main : {∗} → int`. But a mathematical function
     *is* its set of pairs, while a C function is a **procedure** that computes them. Two different bodies can give
     the same mathematical function, much like your equivalence class of sheets.»
  2. **Los tres ejemplos:**
     ```c
     int main(void)   { return 7; }
     int nine(void)   { return 9; }
     int twelve(void) { return 12; }
     ```
     Predicción y corrección: a `nine` la llamó `main`. El nombre es como los demás encuentran la función; `main`
     es el que busca el arranque, y un programa tiene exactamente uno.
  3. **Dónde queda la respuesta:** «Think of two workers who never meet: one wrote `nine`, the other wrote the code
     that calls it. If each worker picked their own slot, the caller wouldn't know where to look. So everyone agreed
     on one slot: a function leaves its whole-number answer in `rax`. For an `int`, that's `eax`, the lower 4 bytes
     of `rax`.» Es una convención, no se deduce. `eax` no es otro hueco: si `rax` guarda x, `eax` es x mod 2³².
     Respuesta del estudiante para `twelve`: `mov eax, 12`, la misma instrucción que escribió `gcc`.
  4. **`strip`:** «The bytes of `main` are still at `0x1129`, identical. Only the name is gone, because the
     carpenter follows shelf numbers and never reads names.» El estudiante pidió incluir también la aclaración
     que iba delante: «(And yes, I meant looking at `siete` after stripping it.)»; en la lección, como
     contexto: lo que se mira es `siete` después de `strip`. Acompañar con la tabla comprobada:

     | | `siete` | tras `strip` |
     |---|---|---|
     | Código de salida | 7 | 7 |
     | `main` en `objdump -d` | sí, en `0x1129` | no |
     | Tamaño del archivo | 15 776 bytes | 14 336 bytes |

     Su predicción, correcta en ambas: el índice no es necesario para que el programa se ejecute.
  5. **Bytes y texto:** «One detail for a mathematician: it isn't a bijection. `c7 c0 0c 00 00 00` also means
     `mov eax,0xc`. Several byte sequences can share one text, but each sequence has a single meaning.»
  6. **Contexto para el 5:** `b8 0c 00 00 00` y `mov eax,0xc` son la misma instrucción en dos formas: los bytes son
     la hoja (lo que lee la CPU) y el texto es el borrador. `nasm` va de texto a bytes; `objdump`, de bytes a texto.
     `b8` = «pon esto en `eax`»; `0c 00 00 00` = el 12. Ambas codificaciones se comprobaron con `objdump`.
- **Al hacerlo:** presentar la función antes de la primera vez que la lección usa la palabra, o enlazarla desde ahí.
- **Por qué:** sesión 2026-12-12 (`sesiones/2026-12-12-f2-t1-funcion-strip.md`); cierra la deuda «función en C».

## 2026-12-13 · Fase 2, interludio A (lección nueva): la terminal, el shell y las partes de la línea

- **Qué agregar** (textos que el estudiante pidió guardar; esta vez la clase fue en español, falta el inglés):
  1. **El recorrido de `./siete`:** «tú → ventanilla (pasa las teclas) → recepcionista (entiende la línea) → dueño
     (lleva la hoja de la bodega al almacén y pone el dedo en el primer renglón)». «En términos de lenguajes
     formales, la terminal transporta **cadenas** y el shell les da **sintaxis y significado**.»
  2. **El shell pide, no ordena:** «¿El shell procesa la lógica y le habla al dueño? Sí, con un matiz: no le da una
     *instrucción*, le hace una **petición**. El dueño es quien manda, y puede negarse. El shell es un programa
     común, sin privilegios especiales: toca la puerta con `syscall`, igual que tu programa de la Fase 1 cuando
     pedía terminar con `rax = 60`.»
  3. **Las partes de la línea (cápsula 2, completa):** «El recepcionista corta tu línea por los espacios, y obtiene
     una lista de palabras: `objdump -d siete` → (`objdump`, `-d`, `siete`).»
     - «**Comando** (`objdump`): la primera palabra; *qué* ejecutar.»
     - «**Argumentos** (`-d`, `siete`): todas las demás; lo que se le entrega a ese programa.»
     - «**Opción** (`-d`): un argumento que, por convención, empieza con guion y cambia *cómo* trabaja el programa.»

     «El shell usa la primera palabra para saber a quién llamar. Las demás las entrega sin saber qué significan: es
     `objdump` quien sabe qué quiere decir `-d`.»
     «**Conexión:** la línea es una tupla (w₀, w₁, …, wₙ). w₀ nombra la función y el resto es su entrada. Las
     opciones son un subconjunto de los argumentos.»

     **Ejercicio:** separar `gcc -S -O2 siete.c` en comando, argumentos y opciones; y si se escribe `-Z9`, que no
     existe, ¿quién se queja, el shell o `gcc`? **Solución:**

     | w₀ | w₁ | w₂ | w₃ |
     |---|---|---|---|
     | `gcc` | `-S` | `-O2` | `siete.c` |
     | comando | argumento (opción) | argumento (opción) | argumento |

     Son tres argumentos, no uno; `-S-O2`, pegado, sería una sola palabra. Es `-O2` con la letra O, no con un cero.
  4. **Quién firma el error:** «Un ajuste de palabra: `gcc` no *ejecuta* `-Z9`, lo **lee e interpreta**. Lo que se
     ejecuta es `gcc`.» «**Regla práctica:** ante un error, mira quién firma. Eso te dice en qué parte de la línea
     buscar.» Salidas comprobadas: `bash: line 1: hola: command not found` (falla w₀, firma el shell) y
     `gcc: error: unrecognized command-line option '-Z9'` (falla w₁, firma `gcc`). En el Ubuntu del estudiante, para
     `hola` el shell llama a un programa ayudante que redacta el mensaje y sugiere nombres parecidos.
- **Por qué:** es la base del interludio A, y el estudiante pidió expresamente los cuatro puntos. Sesión `sesiones/2026-12-13-f2-ia-terminal-linea.md`.

## 2026-12-18 · Fase 2, interludio A (misma lección): directorios, rutas y `cd`

- **Qué agregar** (en español; falta el inglés). Al cerrar, el estudiante pidió incluir lo que corresponde para el
  sitio, pero no pidió textos textuales esta vez: lo que sigue es una propuesta del Escriba, armada con lo dicho en
  clase. Va después de los cuatro puntos de la entrada anterior.
  1. **Contexto, antes de las rutas** (respuesta a su síntesis del 2026-12-13): el recorrido de `gcc -S siete.c` en
     seis pasos. El shell corta la línea y encuentra la hoja de `gcc`. Pide al dueño que la arranque con las palabras
     `-S` y `siete.c`. El dueño revisa que exista y que haya permiso. La carga en el almacén y pone el dedo. El
     carpintero ejecuta. El shell espera y vuelve a atenderte. «`siete.c` no se ejecuta: es un dato, un borrador que
     `gcc` lee.»
  2. **Cápsula 3 · Directorios y rutas:** directorio (un lugar de la bodega con archivos y otros directorios), raíz
     `/`, ruta, directorio actual (donde está parado el recepcionista; lo dice `pwd`), ruta absoluta (empieza con
     `/`, significa lo mismo estés donde estés) y relativa (parte del directorio actual). Conexión: un árbol con
     raíz.
     **Ejercicio** con el árbol `fase-2/tema-1/{siete.c, build/siete}`: la ruta relativa de `siete` desde `tema-1`
     (`build/siete`) y desde `fase-2` (`tema-1/build/siete`).
  3. **La raíz no es la bodega:** «La bodega es el lugar completo donde se guardan los archivos (el disco). La raíz
     `/` es el orden de esa bodega visto desde arriba: el pasillo principal del que salen todos los demás.» La raíz
     es solo `/`; un prefijo compartido, como `/home/g/repo/`, es un ancestro común.
  4. **La `/` inicial es una instrucción:** «olvida dónde estás y empieza arriba». Con `pwd` =
     `/home/g/repo/fase-2/tema-1`, `build/siete` llega a tu ejecutable y `/build/siete` a otro archivo. Conexión: el
     mismo vector leído desde un origen móvil (el directorio actual) o desde el origen fijo (`/`).
  5. **Cápsula 4 · `cd`:** cambia el directorio actual. **Ejercicio:** desde `fase-2`, `cd tema-1/build`; `pwd`
     muestra `/home/g/repo/fase-2/tema-1/build` y la ruta relativa más corta del ejecutable es `siete`.
     **Al redactarlo, corregir lo que dijo el Tutor:** el shell no arranca ninguna hoja para `cd`, pero sí le pide el
     trámite al dueño (`chdir`).
- **Al hacerlo:** en los ejemplos, usar rutas genéricas (`/home/g/…`), nunca las reales de la máquina del estudiante.
- **Por qué:** completa la lección del interludio A. Sesión `sesiones/2026-12-16-f2-ia-rutas-cd.md`.

## 2026-12-20 · Fase 2, interludio A (misma lección): `ls`, `mkdir`, `cat`, `mv` y el trámite

- **Qué agregar** (en español; falta el inglés). El estudiante pidió «guarda y cierra» sin dictar textos textuales:
  lo que sigue es una propuesta del Escriba, armada con lo dicho en clase. Va después de la entrada del 2026-12-18.
  1. **`cd` y el trámite (sustituye la frase corregida):** `cd` no es una hoja de la bodega, así que el shell no
     arranca ningún programa. Pero el lugar donde está parado lo anota el dueño, y para cambiarlo el shell toca la
     puerta con el trámite `chdir`. «En los dos casos toca la misma puerta; lo que cambia es el trámite.»
  2. **Opción frente a argumento:** la opción dice *cómo* trabajar; los demás argumentos dicen *sobre qué*, y no
     siempre son archivos (`echo hola`). **Ejercicio:** `gcc -O0 -S siete.c twelve.c` (cinco palabras, cuatro
     argumentos, dos opciones) y `gcc -O0-S siete.c twelve.c` (tres argumentos; el error sale dos veces, una por
     archivo). Recordar: `-O0` lleva la letra O.
  3. **`ls`:** los hijos de un nodo. Es una hoja, no un trámite del shell. La salida real va en orden alfabético y
     sin `/`.
  4. **`mkdir`:** crea un directorio vacío y no te mueve. Avisar que la hoja del árbol no es la hoja del taller.
  5. **`cat`:** «`cat` muestra; `objdump` traduce». `cat siete.c` muestra el borrador; `cat siete` muestra `ELF` y
     símbolos raros (ELF, aún no visto: Fase 3). **Ejercicio:** `cat siete.s` (legible) y `cat siete.o` (bytes; se
     cuelan nombres como `main`, del índice de nombres).
  6. **`mv`:** renombrar y mover son lo mismo, cambiar el camino desde la raíz, y los bytes no cambian. Un destino
     que es un directorio existente recibe el archivo; si no existe, es el nombre nuevo. `mv` no crea carpetas, no
     decide por la extensión y lee el destino relativo desde el directorio actual. **Ejercicio:** desde `fase-2`,
     `mv tema-1/notas/borrador.c tema-2` y luego `mv tema-2/borrador.c tema-3` (`tema-3` queda en `fase-2`, como
     archivo).
  7. **El trámite, técnicamente:** una llamada al sistema. `syscall` la pide y el número en `rax` dice cuál:

     | `rax` | Trámite |
     |---|---|
     | 60 | terminar el programa |
     | 80 | cambiar de directorio (`chdir`) |
     | 82 | cambiar una ruta (`rename`) |
     | 83 | crear un directorio (`mkdir`) |
- **Al hacerlo:** rutas genéricas (`/home/g/…`), y la corrección de `cd` en vez de la versión del 2026-12-16.
- **Por qué:** completa la lección del interludio A. Sesión `sesiones/2026-12-18-f2-ia-ls-mkdir-cat-mv.md`.
