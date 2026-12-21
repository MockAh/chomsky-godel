#!/usr/bin/env bash
# Al abrir una sesión: trae lo último de GitHub (origin/main) antes de tocar nada (P-43).
# Solo avanza si es un avance limpio (--ff-only): nunca mezcla, descarta ni sube nada.
# Lo que imprime lo lee Claude al empezar. Siempre termina en 0 para no estorbar la sesión.
cd "${CLAUDE_PROJECT_DIR:-$(dirname "$0")/../..}" || exit 0
export GIT_TERMINAL_PROMPT=0
nube=no; [ "${CLAUDE_CODE_REMOTE:-}" = "true" ] && nube=si
rama=$(git branch --show-current)

if ! timeout 20 git fetch -q origin main:refs/remotes/origin/main 2>/dev/null; then
  echo "SINCRONÍA: no se pudo consultar GitHub (¿sin red?). El repo puede estar atrasado: avísale al estudiante."
  exit 0
fi
atras=$(git rev-list --count HEAD..origin/main)
adelante=$(git rev-list --count origin/main..HEAD)

if [ "$atras" -eq 0 ]; then
  echo "SINCRONÍA: al día con GitHub (rama «$rama»)."
elif [ "$adelante" -eq 0 ] && { [ "$rama" = main ] || [ "$nube" = si ]; }; then
  if git merge -q --ff-only origin/main >/dev/null 2>&1; then
    echo "SINCRONÍA: se trajeron $atras commits de GitHub (rama «$rama»)."
  else
    echo "SINCRONÍA: GitHub va $atras commits adelante, pero hay cambios locales sin commit que chocan. No se tocó nada: avísale al estudiante antes de editar."
  fi
else
  echo "SINCRONÍA: la rama «$rama» y GitHub se separaron ($adelante commits aquí, $atras en origin/main). No se mezcló nada: avísale al estudiante antes de editar."
fi
[ "$adelante" -gt 0 ] && echo "SINCRONÍA: hay $adelante commits de esta rama que no están en origin/main."
[ -n "$(git status --porcelain)" ] && echo "SINCRONÍA: hay cambios sin commit en esta copia."
[ "$nube" = si ] && echo "NUBE: máquina temporal; lo que no llegue a GitHub se puede perder. Sigue «Trabajar desde la nube» de CLAUDE.md."
exit 0
