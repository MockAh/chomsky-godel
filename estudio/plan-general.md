# Plan general de aprendizaje: Ingeniería en Sistemas y Ciberseguridad

> Fuente: `Prompt_Maestro_2_Plan General de Aprendizaje`, ampliado el 2026-12-10 con aprobación de Guillermo
> (la versión original está en `archivo/plan-general-original.md`). Brújula permanente: dónde estamos, de
> dónde venimos y hacia dónde vamos. **Nunca propongas atajos ni saltes fases**: cada una es prerequisito
> estructural de la siguiente.
>
> El detalle concepto por concepto, en orden y con el estado de cada uno, vive en `conceptos.md`. Ninguna
> sesión presenta un concepto antes que sus prerrequisitos.

| Fase | Tema | Contenido | Criterio de salida |
|---|---|---|---|
| 0 | **El puente:** de la matemática a la lógica de la máquina | Álgebra booleana y compuertas. Representación de datos: bits, bytes, hex, ASCII, Unicode. Cómo un transistor se convierte en lógica. | Razona en binario y hexadecimal con fluidez, y entiende cómo la lógica booleana materializa las operaciones matemáticas. |
| 1 | **La máquina desnuda:** arquitectura | CPU: ALU, registros, ciclo fetch-decode-execute. Memoria: RAM, stack, caché. Assembly x86 básico. | Lee Assembly básico y traza mentalmente qué hace una CPU instrucción por instrucción. |
| 2 | **El lenguaje del sistema:** C | Interludio: la terminal y el shell mínimos. De C a Assembly; tipos; punteros; funciones y stack frame; memoria manual; structs; primer buffer overflow. Programas de varios archivos: `make` y git. | Escribe programas pequeños en C, de uno o varios archivos, que manipulan memoria manualmente, y entiende qué ocurre debajo. |
| 3 | **El sistema operativo:** quién controla la máquina | Kernel, modo usuario y modo kernel, syscalls, interrupciones y E/S. Procesos e hilos, scheduling, concurrencia. **Memoria virtual.** **ELF, el cargador y el enlace dinámico.** Sistema de archivos y permisos. Linux desde adentro. **Virtualización y contenedores.** | Explica qué ocurre a nivel de SO cuando ejecuta un programa (de la bodega al proceso en marcha), y navega Linux con soltura técnica. |
| 3→4 | **Puente: el taller automatizado** | Bash para automatizar; Python como segundo lenguaje (scripts, bytes, archivos). | Escribe scripts cortos en Bash y en Python para automatizar una tarea del sistema. |
| 4 | **Las redes:** cómo las máquinas se hablan | Modelos de capas (OSI y TCP/IP). Enlace, red, transporte. Sockets. DNS, HTTP, TLS. Análisis de tráfico real con Wireshark. | Lee una captura de red y entiende qué ocurre en cada capa; escribe un cliente y un servidor mínimos. |
| 5 | **El software y los datos:** cómo se construye un sistema | Arquitectura de software: módulos, APIs, cliente-servidor, capas de una aplicación web. Bases de datos: modelo relacional, SQL, transacciones; bases documentales. La nube: despliegue y servicios gestionados (ancla: el propio sitio de estudio, FastAPI + Firestore + Cloud Run). | Explica la arquitectura de una aplicación web real de punta a punta y escribe consultas SQL. |
| 6 | **Fundamentos de ciberseguridad** | Criptografía aplicada. Autenticación, autorización, PKI. Vulnerabilidades web y de sistemas. Primer CTF real. | Resuelve al menos un CTF básico de forma autónoma. |
| 7 | **Bifurcación:** ofensivo o defensivo | Ofensivo: pentesting, exploits, Metasploit, ingeniería inversa. Defensivo: SIEM, forense, threat hunting, blue team. | Sin fin fijo: es el inicio de una especialización. |

**Lógica pedagógica del orden:** sigue la cadena causal real de cómo funciona una computadora, del
transistor al exploit. La máquina (0–1), el lenguaje que la manda (2), quien la administra (3), las
herramientas para automatizarla (3→4), cómo se hablan las máquinas (4), cómo se construyen sistemas
sobre todo eso (5), y cómo se atacan y se defienden (6–7). Saltarse una fase es como estudiar Topología
sin Teoría de Conjuntos: técnicamente posible, pero estructuralmente costoso.

**Cambios del 2026-12-10, respecto del plan original:**

- **Terminal, shell, `make` y git** se enseñan en Fase 2: ya se usaban sin haberse presentado.
- **Memoria virtual, ELF, cargador, enlace dinámico, interrupciones y E/S** se nombran en Fase 3: faltaban.
  El heap se movió de Fase 1 a Fase 2 (tema 5), donde de verdad se estudia.
- **Virtualización y contenedores**, al final de Fase 3: son funciones del sistema operativo.
- **Puente 3→4 (Bash y Python):** las redes y los CTF los necesitan.
- **Fase 5 nueva, el software y los datos:** la seguridad web supone saber qué es una aplicación web y una
  base de datos. Seguridad pasa a ser Fase 6 y la Bifurcación, Fase 7.
