# Propuesta aprendiz 2026-12-10: "como en <app>" = replicar la experiencia exacta

ACCION: ADD (grep "como en Claude", "replicar la experiencia", "dictado" en INDEX y moldes: 0 matches). Recurrencia: 1ra vez.

## Senal de deteccion
Franco pide una funcion "como en Claude / VS Code / <app X>" y Claude entrega algo que funciona pero distinto (mas lento, otro lugar, otra interaccion).

## Causa raiz
Se resolvio la funcion (grabar y transcribir) sin fijar antes como se ve y se comporta en la app de referencia.

## Leccion propuesta (04-lecciones/2026-12-10-como-en-app-x-replicar-experiencia-exacta.md)
---
type: leccion
created: 2026-12-10
tags: [cerebro-ia]
status: validada
moc: pendiente
source: "Franco, sesion 2026-12-10 (mic de la torre)"
---
# "Como en <app X>" = replicar la experiencia exacta
## Punto clave
Si Franco nombra una app de referencia, el entregable copia su experiencia: velocidad, ubicacion de controles e interaccion. Una version funcional aproximada es error.
## Caso
Mic de la torre: se armo grabar + transcribir despues con Gemini, boton "Hablar" abajo.
Franco queria dictado en vivo como Claude/VS Code:
texto mientras habla, tocar mic para terminar y editar, mic dentro del recuadro a la derecha, pegar capturas. Arreglo: Web Speech API es-AR en vivo + Ctrl+V/arrastrar/+ a _staging/torre/adjuntos.
## Accion
Antes de construir: listar 3 rasgos de la app de referencia (velocidad, ubicacion, gesto). Si no se sabe como se ve, captura o preguntar. Al cerrar, comparar uno a uno contra la referencia (regla 76, pasada 1).

## Linea de INDEX
- cerebro-ia | senal: "como en Claude/<app>" | copiar velocidad, ubicacion e interaccion exactas de la app; no aproximar | [[2026-12-10-como-en-app-x-replicar-experiencia-exacta]]

## Linea de checklist (cerebro-ia)
- 2026-12-10 · constructores de UI · Si piden "como en <app>", lista 3 rasgos de esa app (velocidad, ubicacion, gesto) y verificalos antes de entregar · [[2026-12-10-como-en-app-x-replicar-experiencia-exacta]]

## Moldes a cambiar
`propagar-regla.py buscar "como en Claude"`: 0 moldes nombran el tema; ninguno dice otra cosa. Sin patron viejo.
- Agregar (molde que construye la torre): 02-notas/procedimiento-modo-gerente-y-torre.md, al final de la seccion de la torre, texto nuevo:
  "Caja de la torre (Franco 2026-12-10): dictado en vivo Web Speech es-AR, mic DENTRO del recuadro a la derecha, tocar para terminar y editar;
  capturas a _staging/torre/adjuntos. Nunca grabar y transcribir despues."
- CLAUDE.md: NOOP (cabe en regla 76 pasada 1; no engordar).
