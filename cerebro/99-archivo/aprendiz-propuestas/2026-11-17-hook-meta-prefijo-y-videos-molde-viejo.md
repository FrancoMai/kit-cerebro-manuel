# Propuesta aprendiz 2026-11-17: hook de Meta mudo por prefijo + videos con molde viejo

ACCION: UPDATE (INDEX linea 15 y linea 40) + ADD leccion nueva. Recurrencia: cuenta equivocada = 2da vez (leccion 2026-11-15); video aprobado con compuertas no corridas = 3ra vez (2026-11-09, 2026-11-16, hoy) -> 3 strikes: checklist dentro de video-auditor, no agente nuevo.

## Senal de deteccion
Vas a crear/activar en Meta o aprobar/subir un video, y el conector o el formato cambiaron de nombre/version desde que se escribio la validacion.

## Causa raiz
Las validaciones (hook y auditor) se atan a un nombre fijo (prefijo del conector, molde de video) y cuando el nombre cambia quedan mudas sin avisar: "no bloqueo" se leyo como "paso".

## Leccion propuesta: 04-lecciones/2026-11-17-validacion-muda-por-nombre-viejo-cuenta-y-video.md
---
type: leccion
created: 2026-11-17
tags: [meta-ads, cerebro-ia]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-17"
---
# Validacion muda: hook con prefijo viejo y auditor con molde viejo
## Punto clave
Un hook o auditor que no se dispara no protege. Con el conector renombrado (Meta_Ads_MCP -> Facebook_Ads) el hook no corrio y la campana salio en otra cuenta; el video-auditor aprobo videos del molde viejo (musica alta, mismo gancho x3, B-roll incongruente).
## Accion
- Antes de crear/activar en Meta: probar que el hook DENIEGA una cuenta falsa con el nombre actual del conector; matcher acepta todos los prefijos.
- Cuenta unica: ID de la regla 60; cualquier otra = frenar.
- Video: auditar contra el formato vigente (formato-edicion-video-obligatorio-2026-11-16), no contra el molde viejo; gancho distinto por video; musica medida bajo la voz; B-roll del tema de la oferta.
- Antes de subir a Meta: abrir la carpeta de videos a Franco; sin su veredicto no se sube.
Ejemplo: lanzamiento IT 2026-11-17.

## Linea INDEX (anexar al final de la linea 15)
 Hook vivo: probar que deniega otra cuenta con el nombre ACTUAL del conector antes de crear; videos solo con veredicto de Franco tras abrirle la carpeta [[2026-11-17-validacion-muda-por-nombre-viejo-cuenta-y-video]]

## Lineas de checklist (reglas-de-franco-para-agentes, <=220 c.)
- 2026-11-17 meta-armador: antes de crear o activar, prueba que el hook deniega una cuenta distinta de la unica autorizada; si no deniega, frena. [[2026-11-17-validacion-muda-por-nombre-viejo-cuenta-y-video]]
- 2026-11-17 meta-auditor: BLOQUEA si la cuenta no es la autorizada o si los videos no tienen veredicto de Franco registrado tras abrirle la carpeta. [[2026-11-17-validacion-muda-por-nombre-viejo-cuenta-y-video]]
- 2026-11-17 video-auditor: audita contra el formato de edicion vigente; BLOQUEA gancho repetido, musica que tapa la voz o B-roll fuera del tema; aprobado = "listo para Franco", no para Meta. [[2026-11-17-validacion-muda-por-nombre-viejo-cuenta-y-video]]

## Parches a agentes (no aplicados)
- .claude/agents/meta-armador.md, seccion de pasos antes de ads_create_campaign: agregar paso "prueba de hook vivo + abrir carpeta de videos a Franco y esperar veredicto".
- .claude/agents/meta-auditor.md, checklist: agregar items cuenta autorizada y veredicto de Franco.
- .claude/agents/video-auditor.md, primera compuerta: "leer 02-notas/formato-edicion-video-obligatorio-2026-11-16.md; si el video no sigue ese formato, BLOQUEAR"; su salida APROBADO pasa a "LISTO PARA VEREDICTO DE FRANCO".
- Nueva regla de Franco (CLAUDE.md, a decidir por orquestador): ningun video sube a Meta sin que Franco lo vea en su carpeta y apruebe.
