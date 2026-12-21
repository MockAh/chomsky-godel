# chomsky-godel

Repositorio del programa de estudio de **Ingeniería en Sistemas y Ciberseguridad** de Guillermo, y del
sitio privado donde viven sus lecciones interactivas. Todo en español.

Hay dos partes:

| Parte | Carpeta | Qué es |
|---|---|---|
| **Estudio** (lo central) | `estudio/`, `retos/` | Perfil, plan, progreso, bitácora de sesiones, reportes y retos. Memoria del programa entre sesiones. |
| **Sitio** | `sitio/`, `temas/`, `docs/` | Sitio web (FastAPI + Firestore en Cloud Run) que publica las lecciones de `temas/`. Specs en `docs/plantilla-sitio-estudio/`, decisiones en `docs/sitio/decisiones.md`. |

## Sesiones de estudio

El estudiante entra desde el escritorio (Claude Code en WSL) o desde el teléfono (Claude Code en la nube).
Cada sesión empieza en frío: **la memoria es `estudio/`**.

- Si quiere estudiar, continuar la clase o resolver microtareas → skill **tutor**.
- Si quiere conversar libre o pide un «reporte» → skill **tutor-maestro**.
- Al terminar («cierre») o si pregunta dónde va → skill **escriba**. Toda sesión de estudio termina con
  el Escriba: si el estudiante se despide sin pedirlo, ofrécelo en una línea.
- Si solo saluda sin decir qué quiere, lee `estudio/progreso.md` y ofrece en una línea: seguir con el
  Tutor (y en qué tema), conversar con el Tutor Maestro, o el reto pendiente.

Retos de fase: trabajo en `retos/fase-N/`, herramientas en `retos/herramientas/` (ver `retos/README.md`).

Formato por defecto en sesiones de estudio: respuestas cortas, aptas para pantalla de teléfono.

**Regla de prerrequisitos:** ningún tutor pregunta ni se apoya en un concepto que no se haya presentado.
`estudio/conceptos.md` es el mapa del programa y el estado de cada concepto; el Tutor lo consulta antes de
cada cápsula y el Escriba lo actualiza al cierre. El sitio lo muestra como «Mapa del programa» (P-42), generado por
`sitio/armar_mapa_programa.py` (no se edita a mano).

## Trabajar desde la nube (P-43)

**La copia que manda es `main` en GitHub.** El escritorio y la nube (Claude Code en la nube, desde el teléfono) son copias de trabajo.

- **Al abrir**, el hook `.claude/hooks/al-iniciar.sh` trae lo último y escribe líneas `SINCRONÍA:`. Si avisa de un choque, de
  copias separadas o de que no hubo red, díselo al estudiante **antes de editar**. Nunca lo arregles con `push --force` ni `reset --hard`.
- **Al terminar**, todo queda en GitHub: en la nube, lo que no se sube se puede perder.
  - **Estudio** (`estudio/`, `retos/`, `temas/programa/`): va directo a `main`, también desde la nube, con
    `git fetch origin main && git rebase origin/main && git push origin HEAD:main`. El estudiante lo autorizó así para que la siguiente
    sesión, en cualquier equipo, lo encuentre. Si el rebase choca, `git rebase --abort`, sube la rama y avísale. Si el
    `push` a `main` no se permite, sube la rama, abre un PR y dile que falta fusionarlo.
  - **Todo lo demás** (sitio, lecciones, skills): en una rama con PR; entra a `main` cuando el estudiante lo apruebe.
- **Ver cambios del sitio sin PC:** `bash sitio/preparar-nube.sh` y luego `sitio/.venv/bin/python sitio/vista.py <tema> <pestaña>`
  (`--en`, `--texto "…"`, `--completa`). Enséñale las capturas en el chat; el `localhost` de la nube no se abre desde su teléfono.
- **Producción se despliega solo desde el escritorio:** no pongas credenciales de `gcloud` en la nube.
- En la nube no están `docs/bitacoras-estudio/`, `docs/notas-altas/`, `sitio/.env` ni la memoria local de Claude.

## Trabajo en el sitio

- Pruebas: `cd sitio && .venv/bin/python -m pytest -q`.
- Probar en local: `sitio/.venv/bin/python sitio/local.py --puerto 8090` (el 8080 lo usa otro proyecto).
- Orden de trabajo: fases F0–F8 de `docs/plantilla-sitio-estudio/05-pruebas-y-orden-de-trabajo.md`.
  F0–F6 hechas (F4: Firestore + emulador, P-25; F5: proyecto GCP `chomsky-godel`, P-26; F6: imagen construida, P-27; F7: publicado e invitación de admin, P-28; F8: contenido real publicado el 2026-11-25, P-30–P-33).
- Toda decisión nueva se anota en `docs/sitio/decisiones.md` con su clave P-n.
- **Publicar = desplegar, y solo con visto bueno explícito del estudiante.** Nunca despliegues por tu cuenta.
- Versión de solo lectura («museo», P-34): `/m/<clave>/`, sin login ni anotaciones; la clave se crea o cambia con
  `sitio/museo.py abrir URL` (enlace en `sitio/.museo.txt`, que no se imprime). En inglés bajo `/m/<clave>/en/` (P-35).
- **Todo es bilingüe (P-36):** un solo núcleo (`temas.json` + `temas/*.html` y `*.en.html`) para el sitio con login
  (`/` y `/en/`) y el museo; el armado se niega si falta el inglés. Lo que se forje (pendientes, Fases) va en los dos idiomas
  (`temas/instrucciones-html.md` §5).
- Para editar o crear HTML de `temas/`: reglas en `temas/instrucciones-html.md` (P-31); se comprueban con
  `sitio/revisar_html.py` y el armado se niega si no se cumplen.
- Cambios al contenido de `temas/` (p. ej. lo que pida `estudio/pendientes-contenido.md`): en una rama,
  subiendo la `version` de la pestaña en `sitio/temas.json`, con pruebas y una revisión visual en
  navegador; entran solo con aprobación del estudiante.

## Datos personales

- `docs/bitacoras-estudio/` y `docs/notas-altas/` son material en bruto, **fuera de git** (P-8).
- En archivos versionados, el estudiante es «Guillermo»: nunca su nombre completo ni sus correos.

## Estado y próximos pasos (al 2026-11-25)

Hecho: sitio F0–F6 (servidor, front con login 3D, anotaciones), capa de estudio (`estudio/`, skills),
herramientas de retos (paso 2) y Fase 1 del estudio cerrada (2026-11-23; sigue Fase 2, C). Plan acordado con el estudiante, en orden:

1. **Paso 3 · GitHub (P-20, P-22, P-23): hecho el 2026-11-23.** Repo **público** (P-39, 2026-11-30: todo lo versionado se escribe como público)
   `MockAh/chomsky-godel`, autor «Guillermo» + noreply (config local). P-22: el `push` usa un token clásico en
   `~/.git-credentials`; el estudiante decidió conservarlo y autoriza el `push` desde Claude (el modo automático de Claude Code lo
   bloquea: el estudiante corre `! git push origin main`). No usar `gh auth login`.
2. **Paso 3b · Claude Code en la nube: retomado el 2026-12-21 (P-43)**; falta la primera sesión de prueba desde el teléfono. Se estudia en Claude Code, en el escritorio o en la nube;
   el sitio es un «museo» de lo hecho y aprendido, no el lugar donde se aprende.
3. **Paso 4 · Sitio en línea:** F4 y F5 hechas el 2026-11-23 (P-25, P-26); F6 el 2026-11-24 (P-27, imagen
   `sitio:1bc84ee`). F7: publicado el 2026-11-24 (`sitio-00001-mzc`, imagen `e829479`); invitación de admin creada (P-28), tester pendiente. Los comandos de `gcloud` llevan siempre `--project=chomsky-godel`: el
   proyecto activo del `gcloud` del estudiante es otro y no debe tocarse. Claude corre los comandos con el
   visto bueno del estudiante en el chat (P-26). F8 publicada el 2026-11-25 (`sitio-00002-h8h`, imagen `153809b`); museo (P-34) en línea el 2026-11-26 (`sitio-00004-sbt`, imagen `86c2734`), en inglés (P-35) el mismo día (`sitio-00005-bxz`, imagen `28e83b8`); admin bilingüe, barra del teléfono y Mapa de la CPU vertical (P-36–P-38) el 2026-11-30 (`sitio-00006-k2l`, imagen `97d8a5c`); esfera con sesión y zoom (P-40) el 2026-12-01 (`sitio-00007-lnt`, imagen `e8a4b05`); Placa 02 «Primer programa» y `ld` como «el encuadernador» (P-41) el 2026-12-05 (`sitio-00008-hk8`, imagen `2edc084`); cuenta admin activada el 2026-11-24. Cada
   despliegue nuevo: `construir` (la etiqueta es HEAD) y luego `publicar`, con visto bueno, y anotarlo en el registro.
   P-21 decidida: B (a mano).
4. **Paso 5 · Agente de contenido:** atender `estudio/pendientes-contenido.md` (Mapa CPU, ALU 3D) en ramas
   con aprobación. Resolver P-7 (propuesta nueva: `script-src 'self'` en la CSP de contenido).

