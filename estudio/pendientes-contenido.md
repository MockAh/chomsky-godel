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
