# Registro de conceptos: mapa del programa y estado de cada concepto

> Creado el 2026-12-10 a pedido de Guillermo, tras varias preguntas sobre conceptos que nunca se habían
> presentado (biblioteca, `crt1.o`, el índice de nombres, `objdump`).
>
> Este archivo cumple dos funciones a la vez:
> 1. Es el **mapa** de todo lo que el programa debe cubrir, fase por fase y en orden. Así ningún componente
>    de la arquitectura de sistemas queda sin ver.
> 2. Es el **registro** de en qué estado está cada concepto para Guillermo. Así ninguna cápsula usa o
>    pregunta algo que no se haya presentado.
>
> **Lo leen** el Tutor (antes de cada cápsula) y el Tutor Maestro. **Lo actualiza el Escriba** al cierre
> de cada sesión. Busca un concepto con `grep -n -i "<término>" estudio/conceptos.md`.

## Estados

| Marca | Estado | Qué significa | Qué permite |
|---|---|---|---|
| `○` | **por ver** | Está en el mapa y aún no se ha presentado | Nada: no se usa ni se pregunta |
| `◐` | **mencionado** | Apareció (en una salida real o por descuido) sin definirse. Es una **deuda** | Nombrarlo como «aún no visto» y nada más |
| `●` | **presentado** | Se definió en una cápsula: qué es, para qué sirve y su lugar en el taller | Preguntar por él, pedir predicciones |
| `✔` | **comprendido** | Hay evidencia: lo usó bien solo (microtarea o predicción correcta) o lo explicó con sus palabras | Usarlo como base de un concepto nuevo |

**Evidencia** = fecha + sesión (`sesiones/…`) o sección de un reporte. Sin evidencia no hay `✔`.

## Las reglas, en corto (detalle en `.claude/skills/tutor/SKILL.md`)

1. Ninguna cápsula **pregunta** por un concepto que no esté en `●` o `✔`.
2. Ningún concepto nuevo se **apoya** en otro que no esté en `✔` (salvo que ese otro se presente antes).
3. Antes de pedir una predicción sobre una **herramienta** (`gcc`, `objdump`, `gdb`, `strip`…), la
   herramienta tiene que estar presentada: qué lee, qué produce y para qué sirve.
4. Si una salida real trae términos `○` o `◐`, se dicen en voz alta: «esto aún no lo vemos; es del tema N».
   No se explican a medias.
5. Un concepto nuevo por cápsula, presentado **antes** de la pregunta.
6. **Cada ejercicio, reto o pregunta se verifica** antes de plantearse: todo lo que exige (conceptos,
   instrucciones, herramientas, comandos, notación) está en `●` o `✔`. Los enunciados de retos lo declaran
   en una sección «Conceptos que usa». El Escriba lo audita al cierre.

---

## Fase 0 · El puente (cerrada) · evidencia: `reportes/fase-0-cierre.md`

| Concepto | Estado | Evidencia |
|---|---|---|
| Álgebra de Boole, operaciones derivadas | ✔ | §1, ejercicios 1–4 |
| Completitud funcional, NAND | ✔ | §2, ejercicios 5–7 |
| Compuertas y transistores | ✔ | §3, ejercicios 20–21 |
| Representación posicional, binario, hexadecimal | ✔ | §4, ejercicios 8–11 |
| Suma binaria, half/full adder | ✔ | §5.1–5.2, ejercicio 12 |
| Complemento a dos, rango, bit de signo | ✔ | §5.3–5.5, ejercicios 13–16 |
| ASCII, Unicode, code point vs codificación (UTF-8, UTF-32) | ✔ | §6, ejercicio 17 |
| Bit, byte, palabra; direccionamiento por byte; atomicidad | ✔ | §7, ejercicios 18–19 |

## Fase 1 · La máquina desnuda (cerrada) · evidencia: `reportes/fase-1-cierre.md`

| Concepto | Taller | Estado | Evidencia |
|---|---|---|---|
| CPU: Unidad de Control, ALU, registros | Maestro Mayor, Carpintero, mesa | ✔ | §1 |
| Von Neumann: código y datos en la misma memoria | la hoja vive en el almacén | ✔ | §2 |
| Registros de propósito general, tamaños (`rax`/`eax`) | los 16 huecos de la mesa | ✔ | §3 |
| `rip`, registro de instrucción | el dedo, la mano | ✔ | §3.4, §5; matiz 2026-12-03 |
| Jerarquía de memoria, caché, línea de caché, localidad | repisa, estanterías, almacén, bodega | ✔ | §4 |
| Ciclo fetch-decode-execute; correspondencia con la MT | | ✔ | §5 |
| `rflags`: ZF | la libreta | ✔ | §6, B.5 |
| `rflags`: SF, CF, OF | más marcas en la libreta | ● | explicadas 2026-11-22, sin ejercicio propio |
| Saltos `jmp`, `je`; derramarse | mover el dedo | ✔ | §6, B.3 |
| Regiones de memoria: código, datos, stack, heap | | ● | §7.1 (el heap solo nombrado: es del tema 5 de Fase 2) |
| Stack, `rsp`, LIFO | la pila de hojas | ✔ | §7.2–7.3 |
| Dirección, indirección, `[ ]` | número de estante, viaje al estante | ✔ | §8, B.5 |
| Assembly x86-64: `mov add sub dec cmp jmp je hlt` | los verbos | ✔ | §9.3, B.2–B.5 |
| Etiqueta (nota al margen) = dirección | | ✔ | B.2 (2026-11-20) |
| `section .text`, `section .data` | estantes de piezas | ✔ | B.5 |
| `_start`, `global _start` (punto de entrada en Assembly) | donde el dueño pone el dedo | ✔ | B.2 |
| Sistema operativo (visión mínima) | el dueño del taller | ● | 2026-11-20; se desarrolla en Fase 3 |
| `syscall`, `rax = 60`, `rdi` = código de salida | tocar la puerta del dueño | ✔ | B.2, B.5 |
| Código de salida (`echo $?`) | | ✔ | B.2 |
| `nasm` (ensamblador) | el mecanógrafo (nombre desde 2026-12-08) | ✔ | B.1–B.5 |
| `ld` (enlazador) | el encuadernador (P-41) | ● | B.1; papel aclarado 2026-12-08 |
| `gdb` paso a paso, `$eflags` | | ✔ | B.4 |
| `objdump -d` | | ◐ | se usó en Fase 1 sin definirlo; presentado en Fase 2 (2026-12-10) |
| `call`, `ret`, dirección de retorno | | ◐ | la idea en §7.3–7.4; las instrucciones son del tema 4 de Fase 2 |

## Fase 2 · El lenguaje del sistema: C (en curso)

### Tema 1 · De C a Assembly

| Concepto | Taller | Estado | Evidencia / nota |
|---|---|---|---|
| Compilador (`gcc`) | el escriba | ● | 2026-12-08 |
| Hoja = código máquina (bytes); `.asm`/`.s` = borrador | la hoja / el borrador | ● | 2026-12-08 (confundió hoja con libreta; corregido) |
| Cadena `.c` → `.s` → `.o` → ejecutable | escriba, mecanógrafo, encuadernador | ● | 2026-12-08 |
| `as` (ensamblador de la cadena de `gcc`) | el mecanógrafo | ● | 2026-12-08 |
| Archivo objeto `.o` | hojas sueltas con huecos | ● | 2026-12-08 |
| Ejecutable: vive en el disco y el SO lo carga en la RAM | la bodega → el almacén | ● | 2026-12-08 (creía que `ld` lo pone en el almacén; corregido) |
| Convención de retorno: la respuesta de una función va en `rax`/`eax` | | ✔ | 2026-12-12: escribió solo `mov eax, 12` para `twelve` (el 2026-12-08 predijo `rbx`) |
| `-O0` vs `-O2`; un `.c` nombra una clase de equivalencia de hojas | | ✔ | 2026-12-08: predijo bien que fijando escriba y flags los bytes quedan determinados |
| Compilar (como término técnico) vs encuadernar | | ● | 2026-12-10 |
| Biblioteca; libc | archivo de hojas prefabricadas | ● | 2026-12-10 |
| Biblioteca compartida (libc no se copia; el SO la carga al correr) | el dueño trae libc | ● | 2026-12-10 (corrige una simplificación previa del Tutor) |
| Hoja de arranque `crt1.o`; `_start` en un programa de C | la hoja de arranque | ✔ | 2026-12-10 (`sesiones/2026-12-10-f2-t1-arranque.md`): respondió bien que el primer renglón no es suyo |
| `main` es tu función, en tus hojas (no en `crt1.o`) | | ● | 2026-12-10 (creía que estaba en `crt1.o`; corregido) |
| Punto de entrada (lo anota `ld` en el ejecutable) | el estante donde el dueño pone el dedo | ● | 2026-12-10 |
| `objdump -d`: lee el ejecutable sin correrlo y lo desensambla | el mecanógrafo al revés | ● | 2026-12-10 |
| Tabla de símbolos | el índice de nombres, aparte del cuerpo | ✔ | 2026-12-12: predijo bien que el programa no la necesita para ejecutarse |
| `strip` (borra la tabla de símbolos) | | ✔ | 2026-12-12: predijo bien que sigue saliendo con 7 y que `main` ya no aparece |
| Función en C (qué es, en mínimo) | una sección de la hoja con título propio | ✔ | 2026-12-12: escribió solo `int twelve(void) { return 12; }` |
| Una instrucción como bytes y como texto (no es una biyección) | la hoja y el borrador | ● | 2026-12-12 |
| Orden de los bytes en memoria (el byte menor primero) | | ◐ | se mencionó el 2026-12-12; es del tema 2 |
| `cc1` (pieza interna de `gcc`) | | ◐ | firmó un error en una salida real el 2026-12-18 |
| `__libc_start_main` | | ◐ | se nombró el 2026-12-10 sin presentarlo; no se pregunta |
| PLT (`@plt`), `_init`, `_fini`, `*_tm_clones`, `frame_dummy` | | ◐ | salieron en `objdump` el 2026-12-10; «aún no vistos» |
| `endbr64` | | ◐ | salió con `-O2` el 2026-12-08 |
| `push rbp`, `mov rbp, rsp`, `pop rbp` (prólogo y epílogo) | | ◐ | salieron con `-O0`; son del tema 4 |
| Direcciones del ejecutable de C (`0x1129`) frente a Fase 1 (`0x401000`) | | ○ | PIE y ASLR: se nombran en el tema 7 y se ven en Fase 3 |

### Interludio A · La terminal y el shell

| Concepto | Taller | Estado | Evidencia / nota |
|---|---|---|---|
| Terminal y shell (el shell es otro programa) | la ventanilla y el recepcionista | ✔ | 2026-12-13: dijo solo que el shell detecta `hola` y la terminal solo lo muestra; explicó quién pide y quién carga |
| Comando, argumentos y opciones | el shell corta la línea en palabras | ✔ | 2026-12-18: en `objdump -d siete` dijo solo que hay dos argumentos y una opción, con la razón. Antes invirtió opciones y argumentos (2026-12-18) y tomó tres como uno (2026-12-13) |
| Directorio, raíz, ruta absoluta y relativa; directorio actual y `pwd` | lugares y pasillos de la bodega; donde está parado el recepcionista | ✔ | 2026-12-16: resolvió solo rutas relativas y absolutas y el ejercicio equivalente (llamó raíz a un ancestro común; corregido) |
| `cd` (lo hace el shell mismo, sin arrancar otra hoja) | el recepcionista cambia de lugar | ✔ | 2026-12-18: predijo bien `pwd` y la ruta relativa tras `cd`; el shell pide el trámite `chdir` (precisado el mismo día) |
| `ls` (muestra los hijos de un nodo) | | ✔ | 2026-12-18: tres respuestas correctas, solo (contenido, otra ruta, hoja y no trámite) |
| `mkdir` (crea un directorio vacío; no te mueve) | | ✔ | 2026-12-18: árbol y `ls` correctos; en `pwd` dio solo el nombre, no la ruta absoluta |
| Trámite = llamada al sistema; su número en `rax` (60, 80 `chdir`, 82 `rename`, 83 `mkdir`) | el número de trámite | ● | 2026-12-18 |
| `cat` (copia los bytes a la ventanilla, sin traducir) | | ✔ | 2026-12-18: el ejercicio equivalente (`.s` legible, `.o` no), con la razón; antes creyó que `cat` del ejecutable muestra Assembly |
| `mv` (renombra o mueve; el destino relativo se lee desde el directorio actual) | | ● | 2026-12-18: confundió la ruta del archivo con la del directorio y con `pwd`; olvidó que el destino se lee desde `pwd` |
| `rm` | | ◐ | |
| Permiso de ejecución; `./programa` | | ◐ | anunciado como cápsula propia el 2026-12-13 y el 2026-12-18 |
| `echo $?` (código de salida del último programa) | | ✔ | B.2 |
| `man` y `--help` | | ○ | |

### Tema 2 · Tipos y tamaños

| Concepto | Estado |
|---|---|
| Variable, declaración, asignación | ○ |
| `char`, `short`, `int`, `long`; `sizeof` | ◐ |
| Con signo / sin signo como dos interpretaciones de ℤ/2ⁿℤ | ○ |
| Overflow con y sin signo; SF, CF, OF en ejercicio propio | ○ |
| Conversiones (ensanchar, truncar, extensión de signo) | ○ |
| `printf` y formatos (`%d`, `%u`, `%x`) | ○ |

### Tema 3 · Punteros

| Concepto | Estado |
|---|---|
| `&` (dirección de) y `*` (desreferencia) | ○ |
| Tipo puntero; `NULL` | ○ |
| Aritmética de punteros (`p + 1` avanza el tamaño del tipo) | ○ |
| Arreglos; arreglo como puntero al primer elemento | ○ |
| Cadenas de C (terminadas en `\0`) | ○ |

### Tema 4 · Funciones y stack frame

| Concepto | Estado |
|---|---|
| Función: parámetros, valor de retorno | ○ |
| `call` / `ret`; dirección de retorno en el stack | ○ |
| Convención de llamada System V (`rdi`, `rsi`, `rdx`…; `rax`) | ○ |
| Stack frame: `rbp`, `rsp`, prólogo y epílogo | ○ |
| Variables locales en el stack; su vida útil | ○ |

### Tema 5 · Memoria manual

| Concepto | Estado |
|---|---|
| Heap | ○ |
| `malloc`, `free` | ○ |
| Fugas de memoria | ○ |
| *Use-after-free*, doble `free` | ○ |

### Tema 6 · Structs

| Concepto | Estado |
|---|---|
| `struct` como producto cartesiano | ○ |
| *Layout* y *padding* | ○ |
| Puntero a struct, `->` | ○ |
| Lista enlazada en el heap | ○ |

### Tema 7 · Primer buffer overflow

| Concepto | Estado |
|---|---|
| Arreglo local sin control de límites | ○ |
| Sobrescribir una variable vecina | ○ |
| Sobrescribir la dirección de retorno | ○ |
| Defensas, solo nombradas: canario, NX, ASLR | ○ |

### Tema 8 · Programas de varios archivos: `make` y git

| Concepto | Estado |
|---|---|
| Varios `.c` → varios `.o` → un ejecutable | ○ |
| Declaración frente a definición; archivos de cabecera `.h` | ○ |
| `make`: reglas y grafo de dependencias | ○ |
| git: commit, historia, diff | ◐ |
| git: ramas | ◐ |

## Fase 3 · El sistema operativo

> Grano medio; el Tutor lo afina al abrir la fase.

### El kernel y el hardware

| Concepto | Estado |
|---|---|
| Kernel; modo usuario y modo kernel | ◐ |
| Syscalls en profundidad (la puerta del dueño por dentro) | ◐ |
| Interrupciones y excepciones | ○ |
| Entrada/salida, drivers, DMA | ○ |
| Arranque: firmware, bootloader, init | ◐ |

### Procesos e hilos

| Concepto | Estado |
|---|---|
| Proceso, PID, estados de un proceso | ○ |
| `fork`, `exec`, `wait` | ○ |
| Señales; fallo de segmento | ○ |
| Hilos; cambio de contexto | ○ |
| Scheduling | ○ |
| Concurrencia: condición de carrera, mutex, deadlock | ○ |

### Memoria virtual

| Concepto | Estado |
|---|---|
| Dirección virtual y dirección física | ○ |
| Páginas, tabla de páginas, MMU, TLB | ○ |
| Espacio de direcciones de un proceso | ○ |
| Permisos de página; NX | ○ |

### Del ejecutable al proceso

| Concepto | Estado |
|---|---|
| Formato ELF: secciones y segmentos | ◐ |
| El cargador del SO | ○ |
| Enlace dinámico: `ld.so`, PLT y GOT | ○ |
| PIE y ASLR | ○ |

### Archivos y permisos

| Concepto | Estado |
|---|---|
| Sistema de archivos: inodos, directorios, enlaces | ○ |
| Descriptores de archivo; `open`, `read`, `write` | ○ |
| Usuarios y grupos; permisos `rwx`; `setuid` | ○ |
| Principio de privilegio mínimo | ○ |

### Linux desde adentro

| Concepto | Estado |
|---|---|
| Pipes y redirección | ○ |
| Variables de entorno | ○ |
| `/proc`; `strace` | ○ |
| Gestión de paquetes y servicios | ○ |

### Virtualización y contenedores

| Concepto | Estado |
|---|---|
| Máquina virtual e hipervisor (ancla: WSL) | ○ |
| Contenedores: namespaces y cgroups | ○ |
| Imagen y contenedor; Docker | ○ |

## Puente 3→4 · El taller automatizado

### Bash

| Concepto | Estado |
|---|---|
| Scripts de shell: variables, condicionales, bucles | ○ |
| Códigos de salida y `set -e` | ○ |

### Python

| Concepto | Estado |
|---|---|
| Intérprete frente a compilador | ○ |
| Tipos, listas, diccionarios, funciones | ○ |
| Bytes y cadenas; codificaciones | ○ |
| Archivos y módulos de la biblioteca estándar | ○ |

## Fase 4 · Las redes

### Modelos

| Concepto | Estado |
|---|---|
| Capas; OSI frente a TCP/IP; encapsulamiento | ○ |

### Enlace y red

| Concepto | Estado |
|---|---|
| Ethernet, dirección MAC, switch | ○ |
| ARP | ○ |
| IPv4 e IPv6; subredes y CIDR | ○ |
| Enrutamiento; ICMP | ○ |
| NAT | ○ |

### Transporte

| Concepto | Estado |
|---|---|
| Puertos | ○ |
| TCP: handshake, fiabilidad, control de flujo | ○ |
| UDP | ○ |
| Sockets: cliente y servidor mínimos | ○ |

### Aplicación y observación

| Concepto | Estado |
|---|---|
| DNS | ○ |
| HTTP: métodos, cabeceras, códigos de estado | ○ |
| TLS | ○ |
| Captura de tráfico; Wireshark | ○ |
| Firewall | ○ |

## Fase 5 · El software y los datos

### Arquitectura de software

| Concepto | Estado |
|---|---|
| Módulos, interfaces y APIs | ○ |
| Cliente-servidor | ○ |
| Capas de una aplicación web (front, servidor, datos) | ○ |
| APIs HTTP y JSON | ○ |
| Pruebas automáticas | ○ |

### Bases de datos

| Concepto | Estado |
|---|---|
| Modelo relacional (ancla: álgebra relacional) | ○ |
| SQL: consultas, joins | ○ |
| Índices | ○ |
| Transacciones y ACID | ○ |
| Bases documentales (ancla: Firestore) | ○ |

### La nube

| Concepto | Estado |
|---|---|
| Despliegue; imagen y servicio | ○ |
| Servicios gestionados (ancla: Cloud Run) | ○ |
| Secretos y configuración | ○ |

## Fase 6 · Fundamentos de ciberseguridad

### Criptografía aplicada

| Concepto | Estado |
|---|---|
| Cifrado simétrico | ○ |
| Funciones hash; MAC | ○ |
| Cifrado asimétrico; firma digital | ○ |
| Intercambio de claves | ○ |

### Identidad

| Concepto | Estado |
|---|---|
| Autenticación frente a autorización | ○ |
| Contraseñas con sal y hash lento | ○ |
| Sesiones y tokens; MFA | ○ |
| PKI: certificados y cadena de confianza | ○ |

### Vulnerabilidades y práctica

| Concepto | Estado |
|---|---|
| Modelo de amenazas | ○ |
| Inyección (SQL, comandos) | ○ |
| XSS y CSRF | ○ |
| Primer CTF | ○ |

## Fase 7 · Bifurcación

Se mapea al elegir la rama (ofensiva o defensiva).
