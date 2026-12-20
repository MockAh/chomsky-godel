# 2026-12-18 · Tutor · Fase 2, interludio A: `ls`, `mkdir`, `cat` y `mv`

- **Fase:** 2, interludio A (cápsulas 5 a 8). **Tutor:** Tutor. En español; escritorio (WSL).
- Siguió en la misma conversación tras el cierre anterior (commit `e900128`) y terminó el 2026-12-20.

## Qué se vio

1. **Corrección del Tutor sobre `cd`:** no arranca ninguna hoja, pero el shell sí toca la puerta y pide el trámite
   `chdir`. **Saldada.**
2. **El shell decide qué pedir según w₀** (pregunta suya: «¿todo `cd` implica un `chdir`?»): si w₀ nombra una hoja,
   pide «arráncala con estas palabras»; si es `cd`, pide «cámbiame de lugar». La puerta es la misma y el trámite,
   otro.
3. **Opción frente a argumento:** la opción dice *cómo* trabajar; los demás argumentos dicen *sobre qué*. No siempre
   son archivos (`echo hola`).
4. **Cápsula 5 · `ls`:** muestra los hijos de un nodo; es una hoja, no un trámite del shell. La salida real va en
   orden alfabético y sin `/`.
5. **Cápsula 6 · `mkdir`:** crea un directorio vacío; es una hoja que pide el trámite al dueño; no te mueve. Aviso:
   la hoja del árbol no es la hoja del taller.
6. **Cápsula 7 · `cat`:** copia los bytes de un archivo a la ventanilla, sin traducir. «`cat` muestra; `objdump`
   traduce.»
7. **Cápsula 8 · `mv`:** cambia la ruta: renombra o mueve, y no toca los bytes. Si el destino es un directorio que
   existe, el archivo entra en él. No crea carpetas. No decide por la extensión: le pregunta al dueño. El
   destino relativo se lee desde el directorio actual.
8. **Trámite = llamada al sistema** (pregunta suya): `syscall` la pide y el número en `rax` dice cuál (60 terminar,
   80 `chdir`, 82 `rename`, 83 `mkdir`). En el shell, solo `cd` (y también `echo`) se hacen sin arrancar una hoja;
   las hojas piden sus propios trámites.

## Microtareas y preguntas

- **Partes de `gcc -O0 -S siete.c twelve.c`.** **Con errores:** dijo bien que son 5 palabras, pero invirtió
  opciones y argumentos (llamó opciones a `siete.c` y `twelve.c`). Otra vez escribió `-00` con ceros.
- **`gcc -O0-S siete.c twelve.c`.** **Parcial:** vio que `-O0-S` es una sola palabra y que `gcc` la rechaza, pero dijo
  que recibe un solo argumento (son tres). La salida real lo mostró: el error sale dos veces, una por archivo
  (firma `cc1`, una pieza interna de `gcc`).
- **`objdump -d siete`: argumentos y opciones.** **Correcta, solo:** dos argumentos y una opción, `-d`. «`siete` no
  es opción del programa, es un archivo».
- **`ls` desde `fase-2`, `ls tema-1`, y si se pide una hoja o un trámite.** **Correctas las tres, solo.**
- **`mkdir tema-2` y `mkdir tema-1/notas`: el árbol, `pwd` y `ls`.** **Árbol y `ls` correctos.** En `pwd` dio solo
  `fase-2`: es la ruta absoluta. Sí entendió que `mkdir` no lo movió.
- **`cat tema-1/siete.c` y `cat tema-1/build/siete`.** **(1)** La idea es correcta, pero recordó mal el contenido
  (`main int siete{ return 7; }`; es `int main(void){ return 7; }`). **(2) Incorrecta:** creyó que `cat` del
  ejecutable muestra un borrador en Assembly. Ese Assembly, además, ponía el 7 en `eax` y no en `rdi`, y luego lo
  pisaba con `mov rax, 60`.
- **Ejercicio equivalente, `cat siete.s` y `cat siete.o`.** **Correctas las dos, solo,** con la razón: el `.o`
  «contiene los bytes crudos, igual que `siete`».
- **`mv siete.c borrador.c` y `mv borrador.c notas`.** **(1) y (3) correctas** (`ls`; los bytes no cambian).
  **(2) Parcial:** respondió «`pwd` = …/notas», como si `mv` lo hubiera movido.
- **Ejercicio equivalente, `mv tema-1/notas/borrador.c tema-2` y `mv tema-2/borrador.c tema-3`.** **Parcial:**
  `pwd` bien. Como ruta del archivo dio la del directorio (`…/tema-2`, le faltó `/borrador.c`). Acertó que
  `tema-3` es un archivo renombrado y no una carpeta, pero creyó que `ls` en `fase-2` mostraría solo
  `tema-1 tema-2`: falta `tema-3`, porque el destino relativo se lee desde `fase-2`.
- **¿Cómo renombrarlo sin sacarlo de `tema-2`?** **Pendiente** (cerró la sesión antes de responder).

## Dudas abiertas y gaps

- **Opción frente a argumento:** las invirtió una vez; en `objdump -d siete` ya lo hizo bien. Vigilar.
- **`-O0` con la letra O:** lo escribió con cero por segunda vez.
- **Hoja frente a borrador (reincide):** creyó que `cat` del ejecutable muestra Assembly. En el ejercicio
  equivalente ya distinguió bytes y texto.
- **Ruta de un archivo frente a ruta de su directorio, y `pwd` frente a dónde quedó el archivo:** confunde «dónde
  estoy» con «dónde está el archivo», y omite el nombre del archivo al final de la ruta.
- **El destino relativo de `mv` se lee desde el directorio actual**, no desde donde estaba el archivo.
- **Ideas previas corregidas:** que `mv` decide por la extensión, que solo funciona en el directorio actual y que
  puede crear carpetas.

## Auditoría de prerrequisitos

- Ninguna pregunta pidió algo sin presentar.
- Se mencionaron sin presentar: `ELF` (el inicio del ejecutable, visto con `cat`; es de la Fase 3); `cc1`, en una
  salida real; los números de otros trámites (80, 82, 83) y cómo los despacha el dueño (syscalls en profundidad,
  Fase 3); que hay otros comandos que el shell hace él mismo, como `echo`.

## Extensiones a la metáfora

- **El trámite** = una llamada al sistema. El número de trámite en `rax` dice cuál: 60 terminar, 80 cambiar de lugar,
  82 cambiar una ruta, 83 crear un lugar.
- **El shell pide una hoja o un trámite:** con `cd`, un trámite directo; con las demás, «arranca esta hoja», y la hoja
  pide sus propios trámites.
- **«`cat` muestra; `objdump` traduce.»**
- **La hoja del árbol no es la hoja del taller.** En los directorios, «hoja» es un nodo sin hijos.

## Conceptos

- **Presentados (`●`):** `mv`; trámite = llamada al sistema, con su número en `rax`.
- **Comprendidos (`✔`):** comando, argumentos y opciones (`objdump -d siete`, solo y con la razón); `ls` (tres
  respuestas correctas); `mkdir` (árbol y `ls` correctos); `cat` (el ejercicio equivalente, con la razón).
- **Mencionados sin presentar (`◐`):** formato ELF; `cc1`; syscalls en profundidad.

## Para el sitio

- Pidió «guarda y cierra». Se agregó a `pendientes-contenido.md` una entrada con las cápsulas 5 a 8, la tabla de
  trámites y la corrección de `cd`. No dictó textos textuales; es una propuesta del Escriba.
