# Propuesta aprendiz 2026-11-16: video-auditor con compuertas incompletas

Accion: ADD (leccion nueva + linea INDEX + linea checklist). Parche de agente ya aplicado (verificado en ~/.claude/agents/video-auditor.md, compuertas 7 a 13 y ciclo de correccion).

Senal de deteccion: Franco corrige que el video-auditor solo verifico las 6 compuertas de la regla 59 y no las demas exigencias (volumen de musica, subtitulos, B-roll sin texto, portada desde 0 s, clips y cortes, gancho unico), y que una falla no volvia a renderizar.

Causa raiz (una frase): las reglas de video de Franco llegan una por una y no se suman en el mismo dia a la lista viva del auditor, asi que el auditor verifica una lista vieja. Recurrencia: 3ra vez (2026-11-08 musica sin auditor previo, 2026-11-09 auditor pedia solo "musica exista", 2026-11-16). Por 3 strikes: checklist dentro de video-auditor (ya hecho), no agente nuevo.

Parche exacto (agente video-auditor, seccion "Compuertas", compuerta 4c, linea 24): aclarar que 4c mira solo el clip fuente; los subtitulos de montaje son obligatorios por compuerta 9 y no son FALLA. Sin esta aclaracion 4c puede bloquear un video que cumple la 9.

## Leccion (ADD)

Archivo: 04-lecciones/2026-11-16-video-auditor-compuertas-completas-y-ciclo-correccion.md

---
type: leccion
created: 2026-11-16
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Video-auditor con lista incompleta: corregir y volver a crear

Situacion: el video-auditor verificaba solo las compuertas de la regla 59. Las exigencias nuevas (volumen de musica, subtitulos, B-roll sin texto, portada desde 0 s, clips y cortes, gancho unico) no estaban en su lista, y ante una falla no habia ciclo de correccion.

## Punto clave
Toda regla de video que diga Franco se suma al video-auditor el mismo dia, como compuerta numerada. Una falla = CORREGIR: el creador arregla ese punto y re-renderiza el mp4 completo; la re-auditoria arranca desde la compuerta 1. Ningun video se aprueba con una compuerta sin medir.

Accion: antes de entregar un video, confirmar que video-auditor tenga todas las reglas vigentes de video; si falta una, frenar y sumarla.

## Punto de origen
Franco, 2026-11-16 (correccion). Compuertas 7 a 13 ya agregadas al video-auditor.
---

Linea INDEX (ADD, bajo la seccion de videos):
- **Estas por entregar un video de anuncio o por dar por aprobado el video-auditor** → el auditor tiene TODAS las compuertas vigentes de Franco (no solo la 59); falla = corregir, re-renderizar el mp4 completo y re-auditar desde la 1. [[2026-11-16-video-auditor-compuertas-completas-y-ciclo-correccion]]

Linea checklist (ADD, agente video-auditor; 218 caracteres):
2026-11-16 | video-auditor | Verificar que tenga todas las reglas de video vigentes (volumen, subtitulos, B-roll sin texto, portada 0 s, cortes, gancho unico); falla = corregir y re-renderizar. [[2026-11-16-video-auditor-compuertas-completas-y-ciclo-correccion]]

## Segundo punto (ADD checklist, sin leccion nueva)

Senal: Franco corrige que las 3 variantes de anuncio (TOUR, NEGACIONES + DOLOR, PROBLEMA-SOLUCION) se explicaron con jerga (B-roll, cortes, D31) en vez de decir que son y como se hacen. Ya existe feedback-hablar-simple; esta es su 2da recurrencia en explicaciones de anuncios, asi que va como checklist, no como leccion.

Linea checklist (ADD, orquestador / skill lanzar-oferta; 205 caracteres):
2026-11-16 | orquestador | Al explicarle a Franco un formato de anuncio, decir que es y como se hace en palabras simples; cada termino tecnico (B-roll, corte) se define o no se usa.

## Descartado
- Nueva leccion para el punto de jerga: ya cubierta por feedback-hablar-simple.
- Agente nuevo de auditoria: viola 3 strikes (checklist dentro del agente existente).

Devolucion: propuesta lista en ~\cerebro\_staging\aprendiz-propuestas\2026-11-16-video-auditor-compuertas-completas.md. Accion ADD. Recurrencia: 3ra vez, causa raiz + checklist ya aplicados.
