---
type: propuesta-aprendiz
created: 2026-11-16
tags: [meta-ads]
status: pendiente-auditor
moc: pendiente
---
# Propuesta aprendiz 2026-11-16: sello, marca de agua y compuertas 14-17 del video-auditor

Accion: UPDATE (leccion ya existe; falta checklist y sincronizar copia del agente).

Senal de deteccion: Franco corrige texto o sello en la esquina inferior derecha de un video de anuncio (debe ir solo la portada en miniatura, y solo si la portada grande no esta en pantalla).

Causa raiz (una frase): el checklist del video-auditor de la copia versionada en el repo (`~\cerebro\.claude\agents\video-auditor.md`) no tiene las compuertas 14-17 que estan en la copia global (`~/.claude/agents/video-auditor.md`), asi que el sello, la musica en frases clave, el H.264 y la hoja completa no se verifican si el agente del proyecto tiene prioridad.

Verificado por artefacto: 
- Lo aplicado SI existe: la leccion `04-lecciones/2026-11-16-sello-con-texto-y-marca-de-agua-en-video.md`, la linea de INDEX (linea 85), CLAUDE.md regla 64 (lineas 409-412), `02-notas/formato-edicion-video-obligatorio-2026-11-16.md` (puntos 6, 8, 9), `creador-creativos.md`, y las compuertas 14-17 en la copia global de video-auditor.
- Hueco 1: la copia del repo NO tiene 14-17 (solo llega a la 13 y la 4c/4d). Son dos archivos distintos con mismo nombre.
- Hueco 2: `.claude/skills/anuncios-video/SKILL.md` no menciona el sello ni la regla 64 (no se pudo confirmar que el cambio este ahi).

Parche exacto:
1. Agente `video-auditor`, repo `.claude/agents/video-auditor.md`, seccion "Compuertas", despues de la compuerta 13: copiar literal las compuertas 14, 15, 16 y 17 de `~/.claude/agents/video-auditor.md` (lineas 64-67). Despues, igualar ambas copias (una sola fuente de verdad: el repo).
2. Agente `creador-creativos.md` (linea 167): agregar "sin sello en la esquina inferior derecha salvo la portada en miniatura (regla 64)". Hoy dice "sello de marca" sin la aclaracion.

Checklist (ADD, agente video-auditor; 213 caracteres):
2026-11-16 | video-auditor | Sin marca de agua ni texto fijo; solo portada en miniatura abajo a la derecha si la grande no esta; musica baja en frases clave; clips TikTok a H.264 30 fps; hoja completa antes de aprobar. [[2026-11-16-sello-con-texto-y-marca-de-agua-en-video]]

Linea INDEX: ya existe (linea 85). No se duplica.

Leccion: ya existe (`04-lecciones/2026-11-16-sello-con-texto-y-marca-de-agua-en-video.md`). No se reescribe.

Recurrencia: el patron "auditor con compuertas incompletas" ya va en 3 strikes (2026-11-08, 2026-11-09, 2026-11-16). Solucion por 3 strikes = checklist dentro del agente existente, no agente nuevo.
