# Lenguaje compartido: la metáfora del taller

> Construida en la Fase 1 (`reportes/fase-1-cierre.md` §10, `notas/fase-1/sintesis-carpintero-21-09.md`,
> `notas/fase-1/alu-y-unidad-de-control.md`). **Conservarla en las fases siguientes**: tutores, mapas y
> lecciones del sitio la usan como vocabulario común. Extenderla, no reemplazarla.

## Piezas

| En el taller | En la máquina |
|---|---|
| El **Maestro Mayor** (capataz): lee la orden, la descifra y grita qué hacer | Unidad de Control |
| El **Carpintero** (oficial de banco): transforma lo que hay en la mesa | ALU |
| (Juntos, «el carpintero» en la versión simple) | UC + ALU |
| El taller completo | CPU |
| La hoja de instrucciones | El código del programa, en memoria |
| El dedo sobre el renglón | `rip` |
| La mano que sostiene el renglón | Registro de instrucción (IR), invisible al programador |
| Mientras la mano trabaja un renglón, el **dedo ya está en el siguiente** (2026-12-03) | En x86-64, durante la ejecución `rip` = dirección de la instrucción siguiente |
| Los 16 huecos de la mesa | Registros de propósito general (16 × 8 bytes = 128 bytes) |
| La libreta al margen | `rflags` (en Fase 1: ZF) |
| La repisa pegada a la mesa | Caché L1 (separada: hoja = L1i, piezas = L1d) |
| Las estanterías de la habitación | Caché L2 y L3 (mixtas) |
| El almacén | RAM |
| La bodega lejana | Disco (nada se ejecuta desde ahí) |
| Las piezas | Los datos |
| La pila de hojas boca abajo | Stack |
| La marca sobre la hoja de encima | `rsp` |
| La campana del taller | Reloj |
| El ayudante que elige el segundo tablón (¿de la mesa o escrito en la hoja?) | MUX de operando (registro / inmediato) |
| El ayudante que elige qué se deja en la mesa | MUX de escritura (writeback) |
| El **dueño del taller**: decide qué hoja entra, asigna estantes, pone el dedo en el primer renglón y cierra el taller (2026-11-20) | Sistema operativo |
| **Tocar la puerta del dueño** (2026-11-20) | `syscall` |
| El **número de trámite** / el **dato del trámite** (2026-11-20) | `rax` (60 = terminar) / `rdi` (código de salida) |
| La **nota al margen** de un renglón (2026-11-20) | Etiqueta (`_start:`, `iguales:`); nasm la cambia por un número |
| El **número de estante** de un renglón (2026-11-20) | Dirección en memoria (p. ej. `0x401000`) |
| Más marcas en la libreta (2026-11-20) | SF, CF, OF además de ZF |
| La **lista de marcas encendidas** de la libreta (2026-11-22) | Los corchetes de `$eflags` en gdb, p. ej. `[ PF ZF IF ]`; lo que no aparece vale 0 |
| El **escriba** (2026-12-08) | El compilador (`gcc`): lee el borrador `.c` y escribe la hoja (`.s`) |
| El **mecanógrafo** (2026-12-08) | El ensamblador (`as`, `nasm`): copia el borrador renglón a renglón, sin decidir nada |
| Las **hojas sueltas con huecos** (2026-12-08) | El *object file* (`.o`): bytes con direcciones aún sin fijar |
| El **encuadernador** (P-41; 2026-12-08) | El enlazador (`ld`): une las hojas sueltas y llena los números de estante |
| La **hoja** / el **borrador** (2026-12-08) | El código máquina (bytes) / el `.asm` o `.s` legible |
| El **archivo de hojas prefabricadas** (2026-12-10) | Una biblioteca (libc): hojas ya compiladas que otros escribieron. Las compartidas no se copian: el dueño las trae al almacén al correr el programa |
| La **hoja de arranque** (2026-12-10) | `crt1.o`: trae `_start`, prepara el taller y manda el dedo a tu `main`; el encuadernador la une sin que se lo pidas |
| El **índice de nombres** al final del cuaderno (2026-12-10) | La tabla de símbolos: nombres (`main`, `_start`) con su estante, aparte del cuerpo; el carpintero nunca la lee y `strip` la arranca |
| El **mecanógrafo al revés** (2026-12-10) | `objdump -d`: lee el ejecutable en la bodega, sin correrlo, y devuelve un borrador legible |
| La **ventanilla** (2026-12-12) | La terminal: pasa tus teclas y dibuja el texto que vuelve; no entiende comandos |
| El **recepcionista** de la ventanilla (2026-12-12) | El shell (`bash`): lee tu línea, pide al dueño que arranque el programa y espera a que termine |
| La **cáscara** (2026-12-13) | El nombre *shell*: la capa que envuelve al dueño; tú tocas la cáscara, no el interior |
| La ventanilla es **teclado y pantalla** (2026-12-13) | La terminal: el texto va en los dos sentidos |
| **Quién firma el error** (2026-12-13) | El mensaje lleva el nombre de quien falló (`bash:` o `gcc:`); dice en qué palabra de la línea buscar |
| Un **lugar de la bodega** con otros lugares dentro (2026-12-16) | Un directorio |
| El **pasillo principal** de la bodega (2026-12-16) | La raíz `/`: no es otro lugar, es el punto de partida de todos los caminos |
| **Donde está parado el recepcionista** (2026-12-16) | El directorio actual (`pwd`); con `cd`, el recepcionista cambia de lugar |
| El **trámite** (2026-12-18) | Una llamada al sistema; el número de trámite en `rax` dice cuál (60 terminar, 80 `chdir`, 82 `rename`, 83 `mkdir`) |
| **Hoja o trámite** (2026-12-18) | El shell pide «arranca esta hoja» (`ls`, `mkdir`, `mv`, `cat`, `gcc`) o hace un trámite directo (`cd`); las hojas piden sus propios trámites |
| La **hoja del árbol** no es la hoja del taller (2026-12-18) | En los directorios, una hoja es un nodo sin hijos |
| La **marca del dueño** (2026-11-22) | IF: la pone el SO («el taller acepta interrupciones»), no una cuenta |
| Los **estantes de piezas** (2026-11-23) | `section .data`; la nota `piezas:` es el número del primer estante |
| El **dedo de lectura** sobre los estantes (2026-11-23) | Un registro con una dirección (`rsi`); `inc`/`add` lo mueven sin tocar piezas, solo `[rsi]` llega a la pieza |

## Verbos

| Verbo | En el taller |
|---|---|
| `mov` | traer una pieza del almacén a la mesa, o devolverla |
| `cmp` | medir dos piezas y anotar el resultado en la libreta, sin cortar nada |
| `jmp` | mover el dedo a otro renglón, siempre |
| `je` | mirar la libreta; mover el dedo solo si dice que coincidieron |
| `syscall` | tocar la puerta del dueño; él lee la mesa (`rax`, `rdi`) y hace el trámite (2026-11-20) |
| derramarse | un bloque sin salto ni `syscall` cae en el renglón siguiente (2026-11-20) |
| escribir en la libreta | lo hacen las cuentas del Carpintero (`sub`, `cmp`); traer piezas (`mov`) y mirar la libreta (`je`) no (2026-11-22) |

## Lo que la metáfora vuelve evidente

- La hoja también vive en el almacén: hoja y piezas compiten por el mismo camino. **Eso es von Neumann.**
- El carpintero nunca lee la hoja completa: lee un renglón, lo ejecuta y mira el siguiente. No sabe que
  existe un bucle; solo sabe que a veces el dedo va hacia atrás.
- Lo caro es ir al almacén, no cargar: por eso cada viaje trae 64 bytes (línea de caché).
- **El estante vecino no es tuyo** (2026-11-23): la máquina no sabe dónde termina un arreglo; leer o escribir
  un estante de más no da error (semilla de los buffer overflows).
- **`cat` muestra; `objdump` traduce** (2026-12-18): `cat` copia los bytes a la ventanilla tal cual; solo el
  mecanógrafo al revés convierte la hoja en un borrador legible.
- **La máquina no tiene «?»** (2026-11-22): cada hueco de la mesa y cada marca de la libreta siempre valen
  algo; al abrir el taller, el dueño los deja en 0.

**En una línea:** el carpintero lee la hoja con un dedo (`rip`), trabaja en la mesa (registros), anota en
la libreta (`rflags`), guarda copias en la repisa (caché), y todo —hoja, piezas y pila— vive en el
almacén (RAM).
