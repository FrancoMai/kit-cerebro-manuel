---
type: leccion
created: 2026-11-18
tags:
  - cerebro-ia
moc: moc-cerebro-ia
status: vigente
source: "yo, sesion 2026-11-18 (commit 37b2a48)"
---

# Git: se stagean archivos propios, nunca una carpeta entera (2026-11-18)

## Punto clave
Con el arbol lleno de cambios de otros chats, `git add <carpeta>/` mete en tu commit trabajo ajeno sin querer. Se stagean solo las rutas de archivo que tocaste y se mira `git diff --cached --stat` antes de commitear.

## Que paso
Al archivar 5 lecciones hice `git add 99-archivo/` y el commit 37b2a48 se llevo 5 archivos de otro chat (agentes-globales-duplicados). No rompio nada, pero mezclo commits ajenos y lo avise tarde.

## Por que paso
Quise ahorrar escribir 5 rutas. La carpeta destino tenia archivos sin commitear de otro chat.

## Como evitar
1. `git add` con rutas de archivo exactas (las que moviste o editaste).
2. Antes del commit: `git diff --cached --stat`; si aparece algo que no es tuyo, `git restore --staged <ruta>`.
3. Una carpeta solo se stagea si `git status --short <carpeta>` muestra unicamente tus archivos.

## Senal de deteccion
Estas por escribir `git add <carpeta>/` o `git add .` con el arbol sucio → detente: lista los archivos y stagea solo los tuyos.

## Reemplazar lineas en un archivo compartido (2026-11-25)
Caso: reemplace la regla 58 y la linea AOV de CLAUDE.md con `stage-mio.py`; el commit quedo con la linea vieja Y la nueva (la herramienta solo subia lo agregado). Ademas `git hash-object` sin `--no-filters` ensucia el diff con `core.autocrlf=true`.
- Reemplazo = `stage-mio.py <archivo> <mias.txt> --borro <mis-viejas.txt>` (arreglada 2026-11-25): quita del commit solo las viejas que declaras; lo ajeno queda intacto y sin subir.
- Despues del commit: `git show HEAD:<ruta> | grep "<texto viejo>"` tiene que dar 0. Lo viejo no se pierde: sigue en el commit anterior y en 99-archivo.
- Numero correlativo (D<n> o regla): grep el numero antes de asignarlo (choque con D50/D51).

## Archivo compartido: `git add` "por las dudas" (2026-11-26)
Caso: con la linea de INDEX ya escrita en una sesion anterior, hice `git add 04-lecciones/INDEX.md` antes del commit; entraron ~250 lineas de otros chats. Causa: dar por hecho que "no toque nada" sin mirar. Se rehizo con `reset --mixed` + stage-mio (Franco lo pidio).
- INDEX, HOT, diario, MOCs, registros, CLAUDE.md: NUNCA `git add`, ni "por las dudas". Siempre `stage-mio.py <ruta> <mis-lineas.txt>`; mis lineas se sacan con `grep -F` de lo que escribi.
- Antes de commitear: `git diff --cached --stat`; en un archivo compartido, mas de 2-3 lineas = mal: `git restore --staged <ruta>` y repetir con stage-mio.
