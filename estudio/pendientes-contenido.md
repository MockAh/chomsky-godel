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
