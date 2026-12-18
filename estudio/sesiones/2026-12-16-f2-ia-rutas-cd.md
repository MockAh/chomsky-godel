# 2026-12-16 · Tutor · Fase 2, interludio A: rutas y `cd`

- **Fase:** 2, interludio A (cápsulas 3 y 4). **Tutor:** Tutor. En español; escritorio (WSL).
- Empezó el 2026-12-16 y terminó el 2026-12-18, en la misma conversación.

## Qué se vio

1. **Cápsula 3 · Directorios y rutas, repetida completa** (a pedido suyo): directorio, raíz `/`, ruta,
   directorio actual y `pwd`; ruta absoluta y relativa; el árbol con raíz.
2. **La raíz no es la bodega** (pregunta suya): la bodega es el lugar completo (el disco); `/` es el pasillo
   principal, el punto de partida de todos los caminos.
3. **UC, ALU y el SO** (pregunta suya): la UC y la ALU son hardware. El SO es software, hojas como las de
   `gcc`: vive en la bodega como archivos y, con la máquina encendida, está cargado en el almacén. Se estudia
   en la Fase 3.
4. **La raíz es solo `/`:** `/home/g/repo/` es un ancestro común (un prefijo compartido), no una raíz.
5. **La `/` inicial es una instrucción:** «olvida dónde estás y empieza arriba». Analogía: un mismo vector
   leído en dos marcos de referencia (el origen móvil y el fijo).
6. **Cápsula 4 · `cd`:** cambia el directorio actual; lo hace el recepcionista mismo, no arranca otra hoja.

## Microtareas y preguntas

- **Ruta relativa de `siete` desde `tema-1` y desde `fase-2`:** `build/siete` y `tema-1/build/siete`.
  **Correctas, solo.**
- **Ruta absoluta de `siete` con `pwd` = `/home/g/repo/fase-2`:** `/home/g/repo/fase-2/tema-1/build/siete`.
  **Correcta.**
- **¿Cambia esa ruta si te mueves a `tema-1`?** «No cambia». **Correcta**, pero la razón traía un error:
  llamó raíz a `/home/g/repo/`. Corregido. Dio bien la ruta absoluta de `tema-1`.
- **Clasificar `build/siete` y `/build/siete` (con `pwd` en `tema-1`).** **Correcta:** relativa y absoluta.
  Dijo que «ambas llevan al archivo `siete`». Luego aclaró que ya sabía que `/build/siete` es otro archivo,
  aunque se llame igual.
- **Ejercicio equivalente, `tema-1/siete.c` y `/tema-1/siete.c` con `pwd` en `fase-2`.** **Correcto, solo:**
  `/home/g/repo/fase-2/tema-1/siete.c` para (a); (b) ya es absoluta y no es su borrador.
- **`cd tema-1/build` desde `fase-2`: ¿qué muestra `pwd`, y cuál es la ruta relativa más corta de
  `siete`?** `/home/g/repo/fase-2/tema-1/build` y «en `build` ya vive `siete`», es decir, `siete`.
  **Correctas, solo.**

## Dudas abiertas y gaps

- **Raíz frente a ancestro común:** llamó raíz a un prefijo compartido. Corregido; las respuestas
  siguientes ya no lo repitieron.

## Correcciones del Tutor pendientes

- **`cd` y el dueño:** el Tutor dijo que `cd` lo hace el recepcionista «mismo» y que «no le pide nada al dueño
  para arrancar otro programa». Lo segundo es cierto, pero el shell **sí toca la puerta** para cambiar de
  directorio: pide el trámite al dueño (la llamada `chdir`) y no arranca ninguna hoja. Hay que precisarlo al
  empezar la próxima sesión.

## Auditoría de prerrequisitos

- Ninguna pregunta pidió algo sin presentar.
- Se mencionaron sin presentar: el arranque de la máquina («la primera hoja que se carga al encender»), de la
  Fase 3; los privilegios del SO, otra vez; `./siete`, anunciado como cápsula propia del interludio.

## Extensiones a la metáfora

- **Directorio** = un lugar de la bodega que contiene archivos y otros lugares.
- **La raíz `/`** = el pasillo principal de la bodega, del que salen todos los demás.
- **Directorio actual** = donde está parado el recepcionista; **`cd`** = el recepcionista cambia de lugar.

## Conceptos

- **Presentados (`●`):** `cd`.
- **Comprendidos (`✔`):** directorio, raíz, ruta absoluta y relativa, directorio actual y `pwd` (rutas
  relativas y absolutas resueltas solo, más el ejercicio equivalente); `cd` (predijo bien `pwd` y la ruta
  relativa después de `cd`).
- **Mencionados sin presentar (`◐`):** arranque de la máquina; privilegios del SO (modo usuario y modo kernel).

## Para el sitio

- No pidió guardar textos textuales esta vez. Al cerrar pidió incluir lo que corresponde para el sitio: se
  agregó una entrada con las cápsulas 3 y 4 en `pendientes-contenido.md`.
