# 2026-12-03 · Tutor Maestro · Harvard/von Neumann y `rip`

- **Fase:** 2 en curso. Preguntas de repaso sobre Fase 1 (lección «La hoja», §2, leída en inglés en el sitio).
- **Tutor:** Tutor Maestro (preguntas libres; sin microtareas). Escrito por el Escriba el 2026-12-05.

## Qué se vio

1. **¿Todo PC es un híbrido de Harvard y von Neumann?** En la práctica, sí: se llama **Harvard modificado**.
   Para el programa es von Neumann (código y datos en una sola RAM y un solo espacio de direcciones). Dentro
   del núcleo es Harvard: la L1 está dividida en L1i y L1d, así que la CPU puede leer una instrucción y un
   dato al mismo tiempo. No es Harvard puro, porque las dos son copias de la misma memoria. Matiz:
   «todo» es demasiado; algunos PC viejos (el 486) tenían una sola L1.
2. **`rip` «holds the address» frente a «apunta a la primera línea».** Guardar una dirección *es* apuntar:
   `rip` contiene un número, que es la dirección de una instrucción. «Primera» solo vale al arrancar
   (el SO pone el dedo en el primer renglón); luego avanza o salta (`jmp`, `call`, `ret`). Precisión x86-64:
   mientras una instrucción se ejecuta, `rip` ya apunta a la **siguiente** (`0x1000: mov rax, 60` de 5 bytes
   → `rip = 0x1005`). La dirección es la del **primer byte** de la instrucción.

## Microtareas

Ninguna (sesión de preguntas).

## Dudas abiertas y gaps

- Su intuición de «la primera línea» mezclaba dos ideas: el punto de entrada y el primer byte de cada
  instrucción. Quedó separada en la respuesta; sin ejercicio que lo confirme.

## Extensiones a la metáfora

- Mientras la mano trabaja el renglón actual (IR), el dedo (`rip`) ya está en el renglón siguiente.
