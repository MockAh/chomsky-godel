# Progreso del estudiante

> Documento vivo. **Solo lo actualiza el Escriba**, al cierre de cada sesión, con base en lo que pasó en
> ella. No se inventa progreso: si algo no está registrado, se dice «sin registro».
> Fechas siempre absolutas (AAAA-MM-DD).

## Estado actual

- **Fase actual:** 2 — El lenguaje del sistema: C. Plan aprobado el 2026-11-23 (`fases/fase-2.md`); ampliado
  el 2026-12-10 (interludio A: terminal y shell; tema 8: `make` y git). Temario general ampliado el mismo día
  (`plan-general.md`; el anterior en `archivo/plan-general-original.md`).
- **Último tema:** Fase 2, interludio A, cápsulas 1 a 8 (sesiones 2026-12-13, 2026-12-16 y 2026-12-18): terminal y
  shell; comando, argumentos y opciones; rutas y `pwd`; `cd`; `ls`; `mkdir`; `cat`; `mv`; trámite = llamada al sistema.
- **Siguiente sesión:** interludio A. (1) Pregunta pendiente: ¿cómo renombrar `tema-2/borrador.c` a `tema-3` sin
  sacarlo de `tema-2`? (`mv tema-2/borrador.c tema-2/tema-3`). (2) Un ejercicio más de `mv`: la ruta de un archivo
  frente a la de su directorio y frente a `pwd`, y el destino relativo leído desde `pwd`. (3) Cápsulas que quedan:
  `rm`; permiso de ejecución y `./`; `man` y `--help`. Después, el tema 2. Antes de cada cápsula, revisar
  `conceptos.md`.
- **Nivel de dificultad actual:** alto al cierre de Fase 1 (escribe solo un bucle con indirección).

## Fases cerradas

| Fase | Cierre | Reporte |
|---|---|---|
| 0 — El puente | Criterio cumplido (fecha sin registro) | `reportes/fase-0-cierre.md` |
| 1 — La máquina desnuda | Teoría 2026-10-04; reto de escritorio 2026-11-23; cierre aprobado 2026-11-23 | `reportes/fase-1-cierre.md` (Apéndice B: las 5 mini-tareas) |

### Registro de Fase 1: reto de cierre de escritorio (`retos/fase-1-reto-cierre.md`)

- Mini-tarea 1 (preparar el taller): cumplida 2026-11-20 (nasm 2.16.01, ld 2.42, gdb 15.1, x86_64).
- Mini-tarea 2 (primer programa verificable): cumplida 2026-11-20 (`retos/fase-1/mt2.asm`).
- Mini-tarea 3 (traducir A.1): cumplida 2026-11-22 (`retos/fase-1/mt3.asm`, ejercicio equivalente solo).
- Mini-tarea 4 (paso a paso en gdb): cumplida 2026-11-22.
- Mini-tarea 5 (bucle con indirección): cumplida 2026-11-23 (`retos/fase-1/mt5.asm`, solo; código 18).

## Dudas abiertas y gaps detectados

### Para vigilar en Fase 2

- **La línea son palabras, no una cadena** (2026-12-13): creía que `gcc` recibe `-S -O2 siete.c` como un solo
  argumento; son tres. También escribió `-02` con cero (es la letra O). El 2026-12-18 contó bien las palabras, pero
  dijo que `-O0-S siete.c twelve.c` era un solo argumento (son tres).
- **Raíz frente a ancestro común** (2026-12-16): llamó raíz a `/home/g/repo/`. Corregido: la raíz es solo `/`.
  **Resuelto 2026-12-18:** en los ejercicios siguientes leyó bien las rutas absolutas.
- **«Ejecutar» frente a «interpretar»** (2026-12-13): dijo que `gcc` ejecuta `-Z9`. Matizado: se ejecuta el
  programa, y él lee sus argumentos.
- **Corrección del Tutor sobre `cd`** (2026-12-18): dijo que `cd` «lo hace el recepcionista mismo». **Saldada el
  2026-12-18:** el shell sí toca la puerta (`chdir`), aunque no arranque otra hoja.
- **Ruta del archivo frente a ruta del directorio y `pwd`** (2026-12-18): tras `mv` dio `pwd` como si él se hubiera
  movido, y como ruta del archivo dio la de su directorio, sin el nombre. Tampoco leyó el destino relativo desde
  `pwd`. `mv` quedó en `●`.
- **Hoja frente a borrador, reincide** (2026-12-18): creyó que `cat` del ejecutable muestra Assembly (como el
  2026-12-08). En el ejercicio equivalente distinguió bien bytes y texto.
- **Opción frente a argumento** (2026-12-18): las invirtió una vez y luego las distinguió bien, con la razón. Escribe
  `-O0` con cero (dos veces).
- **Falla del Tutor: conceptos sin presentar** (2026-12-10): preguntó o se apoyó en libc/biblioteca,
  `crt1.o`, `objdump` (pidió predecir su salida) y la tabla de símbolos antes de presentarlos; usa «función en
  C» sin presentarla desde el 2026-12-08. Lo señaló el estudiante. Medida: `conceptos.md` y la regla de
  prerrequisitos en las skills. Función en C: **saldada 2026-12-12** (la escribió solo).
- **`main` vs. `_start`** (2026-12-10): creía que `gcc` traduce `main` a `_start` y que `main` vive en
  `crt1.o`. Corregido: `_start` es de la hoja de arranque; `main` es suya y `_start` la llama (vía libc).
- **Nombre vs. bytes** (2026-12-10): predijo que `main` no aparecería en `objdump`; aparece por la tabla de
  símbolos. **Resuelto 2026-12-12:** predijo bien el efecto de `strip`.
- **Convención de retorno** (2026-12-08): predijo que `main` deja el 7 en `rbx`; es `rax`/`eax`. El 2026-12-12
  no la recordaba; tras explicarla escribió solo `mov eax, 12`. Reforzar en el tema 4 (`call`/`ret`).
- **Quién carga qué** (2026-12-08): creía que el encuadernador (`ld`) pone los bytes en el almacén; corregido
  (escribe el ejecutable en la bodega y el dueño lo carga).
- **Estante vs. pieza (dirección vs. contenido)** (2026-11-23): en la mini-tarea 5 ignoró los `inc` y luego
  sumó a la pieza en vez de al estante. Lo resolvió con direcciones concretas en hexadecimal. Clave para
  punteros (Fase 2, tema 3).
- **Lectura de ZF** (2026-11-23): la lee como «son iguales» aun tras `dec`; matizado: «la última cuenta dio 0».
- **`rip` y «la primera línea»** (2026-12-03): mezclaba el punto de entrada con el primer byte de cada
  instrucción; aclarado (en x86-64, durante la ejecución `rip` ya apunta a la siguiente). Útil para
  `call`/`ret` y direcciones de retorno.
- Siguen abiertos de Fase 1: finitud, «el hardware se recupera solo», SF y CF sin ejercicio propio.

### Registro de Fase 1

- **La finitud** (gap central como matemático): registros contados, memoria finita, costo por ciclo.
  Seguir reforzándolo en Fase 2 (tamaños de tipos, overflow, memoria manual).
- **Intuición de «el hardware se recupera solo»:** ante `rip` desalineado respondió que el procesador
  detectaría el desfase (Fase 1, ejercicio conceptual 4). Corregido; vigilarlo en buffer overflows.
- **Escribir ramas desde cero** (2026-11-20): aún no lo lograba solo; pidió la solución de A.1 en código.
  Avance 2026-11-22: con el ejemplo resuelto delante, escribió solo un programa con dos ramas.
  **Resuelto 2026-11-23:** escribió solo el bucle con indirección a partir de un ejemplo sin indirección.
- **Qué instrucciones escriben en la libreta** (2026-11-22): creía que solo `cmp` deja marcas; corregido
  (`sub` también; `mov` y `je` no). **Resuelto 2026-11-23:** vio en la traza que `dec` enciende ZF.
- **«?» en registros sin asignar** (2026-11-22): misma raíz que la finitud: en la máquina todo bit tiene
  valor (al arrancar, Linux deja los registros en 0).
- **SF y CF** (2026-11-22): no supo qué marca enciende un resultado negativo; explicado (SF = 1, CF = 1 en
  14 − 15), sin ejercicio propio todavía.
- **Disciplina de predicción** (2026-11-22): en un extra corrió antes de predecir; señalado. En la
  mini-tarea 5 (2026-11-23) predijo antes de correr.
- **Finitud, avance** (2026-11-20): predijo 300→300; tras la explicación razonó solo en ℤ/256ℤ
  (256→0, 511→255).
- **Resueltos 2026-11-20:** separación hoja / mesa / libreta; etiqueta = dirección (número de estante).
- **Resueltos 2026-11-22:** semántica de `je` (la predijo y usó bien solo); lectura de `$eflags` en gdb
  (los corchetes = marcas en 1, el soporte f⁻¹(1)).

## Observaciones de los tutores

- Responde mejor con metáforas físicas sostenidas (el grifo, el taller) que con densidad técnica sin ancla;
  ver `lenguaje-compartido.md`.
- Las correspondencias formales (MT ↔ CPU, memoria como función f: D → {0,1}⁸, F(F(x)) como indirección)
  le dan intuición inmediata: usarlas.
- En el reto de escritorio (2026-11-20) aprende mejor con un ejemplo resuelto primero y luego un ejercicio
  equivalente que hace solo. Los desensamblados reales (`objdump`) le aclararon que las etiquetas son números.
- Ese formato funcionó (2026-11-22): resolvió solo el ejercicio equivalente. Ver la salida real de gdb
  contra su predicción, en tabla, le resultó claro; la lectura como conjunto (f⁻¹(1)) le resolvió los
  corchetes de `eflags`.

- Fase 1, mini-tarea 5 (2026-11-23): un ejemplo que **no** contiene la parte nueva (bucle sin indirección)
  lo obligó a integrar solo; funcionó. Las direcciones concretas en hex (`0x402000` → 5) le aclararon
  estante vs. pieza mejor que `piezas + k`.

- Fase 2, tema 1 (2026-12-08): pidió estudiar en inglés y «nice and easy». Le sirvieron mucho las
  frases cortas que fijan qué es cada cosa («la hoja = los bytes; el `.asm` es el borrador»); pidió guardarlas
  para el sitio. La clase de equivalencia de hojas le cerró la idea de que un `.c` no determina una sola hoja.

- Fase 2, tema 1 (2026-12-10): exige que cada término se defina antes de usarse; cuando el Tutor no lo
  hizo, lo detectó y lo pidió explícitamente. Pide reformular las preguntas ambiguas. Sigue pidiendo guardar
  para el sitio los párrafos que le cierran una idea.

- Fase 2, tema 1 (2026-12-12): de nuevo en inglés. El ejercicio equivalente tras una corrección volvió a
  funcionar (`nine` → `twelve`). Pregunta por su cuenta cómo se corresponden bytes y texto.

- Interludio A (2026-12-13 y 2026-12-16): pide guardar para el sitio, textuales, los párrafos que le cierran una
  idea («Note-Sites»). Hace preguntas de síntesis por su cuenta («entonces son los programas los que corren…»)
  y las acierta. Los ejercicios equivalentes con árboles de directorios concretos funcionaron.
  La sesión del 2026-12-13 no se cerró ese día; se registró el 2026-12-18 a partir de la transcripción.

- Interludio A (2026-12-18): pregunta con frecuencia por qué hay detrás de cada cosa (el trámite como término técnico,
  si todo `cd` implica un `chdir`). Ver la salida real, como el error repetido una vez por archivo, le resolvió
  cuántos argumentos había. Mostrar el `siete.c` real de su repo le corrigió el recuerdo.

## Registro de sesiones

Ver `sesiones/` (una nota por sesión, escrita por el Escriba). Antes de 2026-11-07 el registro vivía en
documentos sueltos: ver `reportes/` y `notas/`.
