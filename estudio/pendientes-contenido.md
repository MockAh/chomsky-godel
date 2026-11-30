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
