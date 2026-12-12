# 2026-12-12 · Tutor · Fase 2, tema 1: función en C, el retorno en `eax` y `strip`

- **Fase:** 2, tema 1 (cierre del tema) y primera cápsula del interludio A. **Tutor:** Tutor. En inglés; escritorio (WSL).

## Qué se vio

1. **Función en C** (deuda desde 2026-12-08): bloque de instrucciones con nombre; tipo de la respuesta, nombre,
   `(void)`, cuerpo y `return`. Una función matemática es su conjunto de pares; una de C es un procedimiento.
2. **Dónde queda la respuesta:** convención de retorno en `rax`/`eax`, como acuerdo entre dos que no se conocen.
3. **`eax` dentro de `rax`** (pregunta suya): la mitad baja; si `rax` guarda x, `eax` es x mod 2³².
4. **`strip`**, comprobado con una copia de `siete`: sigue saliendo con 7; `main` desaparece de `objdump -d`;
   sus bytes siguen idénticos en `0x1129`; el archivo pasa de 15 776 a 14 336 bytes.
5. **Bytes y texto de una instrucción** (pregunta suya): `b8 0c 00 00 00` y `mov eax,0xc` son la misma
   instrucción en dos formas; no es una biyección (`c7 c0 0c 00 00 00` también se lee `mov eax,0xc`).
6. **Interludio A, cápsula 1:** terminal y shell son dos programas distintos. Presentada; su pregunta quedó
   sin responder (el estudiante dejó el interludio para la siguiente sesión).

## Microtareas y preguntas

- **Escribir `nine`:** `int main(void) { return 9; }`. **Parcial:** tipos y cuerpo bien; el nombre no era `main`.
- **¿En qué registro queda el 9?** «No la sé». Explicado desde otro ángulo.
- **Ejercicio equivalente, `twelve`:** `int twelve(void) { return 12; }` y `mov eax, 12`. **Correctas, solo**;
  `gcc` escribió esa misma instrucción.
- **`strip siete`:** predijo que sigue saliendo con 7 («el índice no es necesario para ejecutar») y que
  `objdump -d` no muestra `main`. **Correctas las dos**, antes de correr.
- **Terminal, shell o dueño** (quién lleva la hoja a la RAM, quién dibuja las letras, quién entiende la
  línea): **pendiente**.

## Dudas abiertas y gaps

- **El nombre de una función:** llamó `main` a `nine`; lo corrigió solo en `twelve`.
- **Retorno en `eax`:** no lo recordaba (el 2026-12-08 predijo `rbx`); ya lo usó bien. Reforzar en el tema 4.

## Auditoría de prerrequisitos

- Ninguna pregunta pidió algo sin presentar. Se mencionaron sin presentar: el orden de los bytes en memoria
  («el byte menor primero») y el tamaño de `int` (4 bytes), del tema 2.

## Extensiones a la metáfora

- **Ventanilla** = terminal. **Recepcionista** = shell (lleva tu pedido al dueño y espera a que termine).

## Conceptos

- **Presentados (`●`):** terminal y shell; una instrucción como bytes y como texto (no biyectivo).
- **Comprendidos (`✔`):** función en C (`twelve`, solo); convención de retorno (`mov eax, 12`, solo); tabla de
  símbolos y `strip` (predicción correcta con su razón).
- **Mencionados sin presentar (`◐`):** orden de los bytes en memoria; tamaño de `int`.

## Fuera de la clase

- El estudiante notó que la lección del tema 1 no está en el sitio: está en `main` y en GitHub (v0.3), **sin
  desplegar**. El despliegue y la corrección de §8 (231 en vez de 60) esperan su visto bueno.
- Pidió guardar para el sitio la definición de función, los tres ejemplos y dos párrafos (`pendientes-contenido.md`).
