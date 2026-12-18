# Propuesta aprendiz 2026-11-16: voz en idioma equivocado
ACCION: UPDATE linea 41 de INDEX (bloque voz) + ADD leccion + checklist. Recurrencia 2 (voz PL con estilo argentino 2026-11-08; voz IT salio en espanol 2026-11-16).

- Senal: estas por generar voz o aprobar un video de una oferta cuyo mercado no es espanol.
- Causa raiz: el idioma de la voz salia de un default del script (espanol) y no de la ficha, y ninguna compuerta transcribia la voz final para compararla con el mercado.

## Leccion: 04-lecciones/2026-11-16-voz-idioma-del-mercado-transcribir-y-bloquear.md
---
type: leccion
created: 2026-11-16
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Voz en idioma distinto al del mercado
## Punto clave
El idioma de la voz sale de la ficha maestra (mercado), nunca de un default. Toda voz final se transcribe y si el idioma no es el del mercado, BLOQUEA.
## Accion
1. creador-creativos: setear VOZ_IDIOMA=<idioma de la ficha> en cada llamada a voz_gemini.py (el script ya aborta sin ella).
2. Transcribir la voz final (Whisper local en el idioma del mercado) y anotar idioma detectado en oir.txt.
3. video-auditor: compuerta nueva "idioma de voz = idioma de la ficha"; distinto o sin transcripcion = BLOQUEA.
4. Revisar coherencia edicion/animacion contra el guion plano por plano (hoja de cuadros) antes de aprobar.
Ejemplo: Fegato Grasso IT v3 salio con voz en espanol y el auditor no lo freno.

## Linea INDEX (anexar al bloque de linea 41)
‖ [Vas a generar voz o aprobar video de un mercado no hispano] VOZ_IDIOMA = idioma de la ficha; transcribir la voz final y BLOQUEAR si no coincide. [[2026-11-16-voz-idioma-del-mercado-transcribir-y-bloquear]]

## Linea checklist (<=220)
2026-11-16 | creador-creativos, video-auditor | Seteá VOZ_IDIOMA desde la ficha y transcribí la voz final: idioma distinto al del mercado = BLOQUEA. [[2026-11-16-voz-idioma-del-mercado-transcribir-y-bloquear]]

## Parches (no aplicados)
- .claude/agents/video-auditor.md, seccion compuertas: agregar "Compuerta 18: idioma de voz (transcripcion Whisper) = idioma de la ficha; si no, BLOQUEA".
- .claude/agents/creador-creativos.md, paso de voz: "export VOZ_IDIOMA=<idioma ficha> antes de voz_gemini.py; adjuntar oir.txt con idioma detectado".

## Anexo 2026-11-17 (rehacer v4): 3 puntos a sumar a la misma leccion (UPDATE, no leccion nueva)
Accion, agregar a la seccion "## Accion":
5. B-roll de frase negativa ("deja de comer X") nunca muestra algo que el producto PERMITE; chequear cada clip contra la lista de permitido/prohibido del ebook. Ejemplo: salio pizza.
6. Antes de renderizar, revisar cada clip cuadro a cuadro (hoja de cuadros) buscando logos, handles o marca de agua; si hay, se recorta o se cambia el clip.
7. Tras cada re-render, volver a correr TODOS los auditores que pidieron cambios (congruencia incluido); sin re-corrida no hay "aprobado".
Linea checklist extra (<=220): 2026-11-17 | creador-creativos, video-auditor, congruencia-auditor | Tras re-render, re-corre cada auditor que pidio cambios; B-roll negativo nunca muestra algo permitido; clip con logo = fuera. [[2026-11-16-voz-idioma-del-mercado-transcribir-y-bloquear]]
Parche (no aplicado): video-auditor, seccion compuertas: "Compuerta: re-render sin re-corrida de los auditores que lo pidieron = BLOQUEA".
