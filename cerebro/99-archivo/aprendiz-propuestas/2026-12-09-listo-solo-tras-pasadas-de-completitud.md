# Propuesta aprendiz 2026-12-09: "listo" solo tras las pasadas de completitud

Accion: UPDATE regla 41 (CLAUDE.md) + ADD leccion + ADD hook. Recurrencia: SI, 3er strike o mas de la misma causa (declarar terminado sin pasada propia):
[[2026-10-23-no-decir-publicado-sin-verificar-en-vivo]], [[2026-11-23-probar-cada-via-antes-de-decir-funciona]], [[2026-11-24-rodear-es-temporal-no-se-entrega-a-medias]].
Por 3 strikes: checklist dentro del que falla (orquestador = CLAUDE.md regla 41 + hook de Stop), no agente nuevo.

## Senal de deteccion
El chat principal esta por escribir "listo", "completo", "ya esta", "pega esto en un chat nuevo" o entrega un prompt, nota de diseno o plan para que otro lo ejecute.

## Causa raiz
El orquestador cierra con la sensacion de terminado, sin una pasada escrita contra lo pedido, lo que ya existe y las reglas; la revision la dispara Franco al preguntar.

## Leccion (04-lecciones/2026-12-09-listo-solo-tras-pasadas-de-completitud.md)
```
---
type: leccion
created: 2026-12-09
tags: [cerebro-ia]
status: validada
moc: pendiente
source: "Franco, correccion 2026-12-09"
---
# "Listo" solo tras las pasadas de completitud

## Punto clave
Ningun entregable (oferta, nota, diseno, prompt, plan) se da por completo sin 3 pasadas escritas:
lo pedido en TODO el chat, lo existente que se puede romper y las reglas que choca o cambia.
Si Franco tiene que preguntar "estas seguro?", fallo el cierre.

## Caso
Se entrego una nota de diseno con "pega esto en un chat nuevo y construi". Al preguntar Franco aparecieron 7 huecos:
que no se rompe, vuelta atras, reglas que cambian, historial en otras carpetas, secretos al leer chats,
respaldo si un mensaje no llega, terminado por fase.

## Accion
- Antes de "listo": linea PASADAS: pedido N/N | rompe: <lista o ninguno> | reglas: <numeros o ninguna> | huecos cerrados: N.
- Prompt o diseno para otro chat: ademas, vuelta atras, terminado por fase y que pasa si algo falla.
- Hueco encontrado = se cierra antes de entregar; nunca se entrega "casi".
```

## Linea de INDEX (04-lecciones/INDEX.md, area cerebro-ia)
- **Estas por decir listo/completo/pega esto o entregas un diseno o prompt** -> 3 pasadas escritas (pedido, lo que rompe, reglas) y huecos cerrados antes. [[2026-12-09-listo-solo-tras-pasadas-de-completitud]]

## Linea de checklist (02-notas/reglas-de-franco-para-agentes.md, Checklist aprendido)
- 2026-12-09 | orquestador y todo agente que entrega | Antes de "listo": pasadas escritas (pedido entero, lo que rompe, reglas que choca); huecos se cierran antes. [[2026-12-09-listo-solo-tras-pasadas-de-completitud]]

## Moldes a cambiar
(buscado con `propagar-regla.py buscar completo`, `buscar listo` y `buscar "pega esto"`; ningun molde pide pasadas de completitud en entregables que no son ofertas)
1. `CLAUDE.md` linea 101 (regla 41), reemplazar entera por:
   `41. "LISTO" = PULIDO (Franco, 2026-10-24 y 2026-12-09, regla dura): todo entregable, 3 pasadas escritas (pedido, lo que rompe, reglas) antes de "listo"; ofertas: landing, productos, portadas, checkout, campana.`
2. `.claude/skills/investiga-oferta/SKILL.md` tras linea 62 (Paso 5), agregar:
   `Antes de pegar el PROMPT FINAL: linea PASADAS (regla 41): todo lo pedido por Franco, lo que choca con ofertas vivas y las reglas que toca; huecos cerrados antes.`
3. `02-notas/claude-md-texto-movido-2026-11-19.md`, agregar al final:
   `- 2026-12-09 regla 41 ampliada: de "verificar oferta antes de listo" a "todo entregable con 3 pasadas escritas" (Franco, correccion modo GERENTE).`
4. Hook nuevo (lo que debe pasar siempre): `~/herramientas/hook-pasadas-completitud.py`, evento Stop.
   Lee el ultimo mensaje del asistente; si dice `listo|completo|ya esta|pega(lo)? esto|chat nuevo` y no trae `PASADAS:`,
   devuelve decision=block, reason "Regla 41: 3 pasadas y linea PASADAS antes de entregar".
   Con `stop_hook_active` true sale 0 (una vuelta). Probarlo a proposito con un "listo" sin PASADAS (regla 75).
Patron viejo para `propagar-regla.py viejo`: `SE CIERRA ENTERO` (texto anterior de la regla 41; el de `claude-md-detalle-2026-12-03.md` linea 315 es historia, no se toca).

## Accion correctiva pendiente (orquestador, no aprendiz)
Sumar los 7 huecos a `02-notas/diseno-modo-gerente-unico-y-torre-de-control-2026-12-09.md` con su linea PASADAS antes de volver a entregarla.

APRENDIZAJE: "listo" sin las pasadas escritas de pedido, lo que rompe y reglas no es listo, en cualquier entregable.
