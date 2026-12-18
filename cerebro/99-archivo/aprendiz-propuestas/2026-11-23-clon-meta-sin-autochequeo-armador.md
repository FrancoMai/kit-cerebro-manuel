---
type: leccion-propuesta
created: 2026-11-23
tags: [meta-ads]
status: propuesta
moc: moc-meta-ads
source: auditoria meta-auditor de un clon, 2026-11-23 (_staging/oferta-sabiduria-oculta-cz/auditoria-meta.md)
---

# Clon en Meta: el autochequeo del armador no se corre

## Senal de deteccion
Auditoria de un clon en Meta con anuncios sin prefijo "PS - " o "PC - ", start_time del conjunto distinto de T00:00:00 y mejoras IA (enhance_cta, inline_comment) sin verificar.

## Causa raiz
clonar-oferta arma Meta directo (sin meta-armador, por contexto) y ese camino salta el autochequeo de meta-armador (paso 2: nombre, start_time, mejoras IA). Las reglas existen; no se ejecutan en el clon.

## Leccion
Todo clon que se arma en Meta pasa el mismo autochequeo que una oferta nueva, lo ejecute quien lo ejecute. Antes de decir "listo" se lee por API: nombre con prefijo PS - o PC -; start_time del conjunto en T00:00:00; enhance_cta e inline_comment en OPT_IN con ads_get_creatives (fields advantage_plus_creative_enhancements). Si no se pueden leer, el clon no se activa: se deja PAUSED y se reporta el campo sin verificar. No se asume que las mejoras IA estan prendidas por el borrador.

## Punto clave
- El borrador no muestra las mejoras IA: se leen en el creativo con ads_get_creatives, no se asumen.
- Nombre con prefijo, start_time 00:00 y mejoras IA se verifican antes de activar, en clon y en oferta nueva.
- Sin lectura verificada, no se activa.

## Accion (UPDATE, no ADD: las reglas ya existen en meta-armador y meta-auditor)
Parche exacto:
1. `.claude/skills/clonar-oferta/SKILL.md`, linea 24 (paso 5, Meta): agregar al final: "Antes de activar: autochequeo de meta-armador (paso 2) sobre los 4 anuncios: prefijo PS - / PC - en el nombre, start_time T00:00:00, enhance_cta e inline_comment OPT_IN leidos con ads_get_creatives. Sin eso, queda PAUSED."
2. `.claude/skills/clonar-oferta/SKILL.md`, linea 39 (Meta lo hace el orquestador directo): agregar: "El camino directo NO exime del autochequeo."

Linea de INDEX propuesta (meta-ads, 1 linea, <=220):
- [meta-ads] Clon o anuncio armado directo: antes de activar, prefijo PS/PC, start_time 00:00 y mejoras IA leidas en ads_get_creatives; si no se leen, PAUSED -> [[2026-11-23-clon-meta-sin-autochequeo-armador]]

Linea de checklist (agente: clonar-oferta):
2026-11-23 | clonar-oferta | Antes de activar un clon en Meta: nombre con PS - o PC -, start_time 00:00 y mejoras IA leidas en ads_get_creatives; si no se leen, PAUSED. [[2026-11-23-clon-meta-sin-autochequeo-armador]]

## Recurrencia
Misma causa en 2 reglas documentadas: prefijo (regla 13, 2026-11-14) y start_time/mejoras IA (2026-11-19). Esta es la ruta de clon que las salta. Si vuelve a pasar: checklist ya puesto en clonar-oferta; no crear agente nuevo.

## Hallazgos del mismo informe (cubiertos arriba)
- Prefijo PS/PC ausente en los 4 anuncios del clon.
- start_time 03:38 CET en vez de 00:00 (manana). Franco decide si arranca al activar o se ajusta.
- Mejoras IA: el auditor dejo SIN VERIFICAR; la regla pide leerlas en el creativo. Era CORREGIR, no SIN VERIFICAR.
