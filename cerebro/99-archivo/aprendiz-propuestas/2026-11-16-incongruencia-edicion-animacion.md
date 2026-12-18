# Propuesta aprendiz 2026-11-16: incongruencias de edicion y animacion en video

Accion: UPDATE (linea 19 de 04-lecciones/INDEX.md, bloque "Estas por renderizar o entregar un video de anuncio") + leccion nueva + checklist en video-auditor (compuerta 18) + parche en creador-creativos.

## Reflexion

- Que paso: Franco corrigio que los videos tienen incoherencias de edicion y animacion (cortes, transiciones, animaciones que no cuadran con el guion, la portada o las paginas). El video-auditor no lo bloqueo.
- Por que: el auditor verifica cumplimiento de compuertas (clips, subtitulos, musica, portada) pero no hace una pasada de coherencia de montaje: que cada transicion y animacion acompane la frase que suena y la pagina que se ve. Tampoco compara la animacion de la portada y las paginas contra el guion. Es la 3ra vez que el montaje sale por fuera de lo que el auditor revisa (2026-11-09 microcortes, 2026-11-16 compuertas incompletas, hoy).
- Como evitar: antes de aprobar, recorrer el mp4 final con la tabla frase-clip y anotar cada corte, transicion y animacion: que frase la dispara y que se ve. Si alguna no cuadra con el guion, la portada o el paso de pagina, es FALLA y el video vuelve a renderizar.
- Senal (segunda persona): "Estas por aprobar o entregar un video y no anotaste, corte por corte, que frase dispara cada transicion y animacion y que pagina o portada se ve en ese momento: no lo des por bueno."

## Leccion (UPDATE de la leccion 2026-11-09 de montaje, o nueva si Franco prefiere)

Archivo propuesto: 04-lecciones/2026-11-16-incongruencia-edicion-animacion-video.md

---
type: leccion
created: 2026-11-16
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Video con incoherencias de edicion y animacion

Situacion: el video de anuncio salio con cortes, transiciones y animaciones que no cuadraban con el guion, con la portada ni con las paginas del libro. El video-auditor lo aprobo porque solo verificaba cumplimiento de compuertas.

Regla general: antes de aprobar un video, revisar corte por corte que cada transicion y animacion acompane la frase que suena y la pagina o portada que se ve. Si no cuadra, es falla y vuelve a renderizar.

## Punto clave
- La coherencia de edicion es compuerta propia, no un detalle estetico.
- Cada corte, transicion y animacion se anota con la frase que la dispara y lo que se ve.
- Una animacion que no coincide con el guion o la pagina bloquea el video.

Accion: en el momento posterior, abrir la hoja de cuadros de cada corte y completar la tabla corte -> frase -> imagen. Cualquier fila sin coincidencia bloquea.
---

## Linea de INDEX (UPDATE de la linea 19, agregar al final)
"... + transiciones y animaciones que cuadren con la frase y la pagina/portada (corte por corte); si no, vuelve a renderizar. [[2026-11-16-incongruencia-edicion-animacion-video]]"

## Checklist (video-auditor, compuerta 18, "Momento POSTERIOR")
2026-11-16 | video-auditor | Antes de aprobar, anota corte por corte la frase, transicion/animacion y pagina o portada que se ve; si alguna no cuadra con el guion, BLOQUEA y vuelve a renderizar. [[2026-11-16-incongruencia-edicion-animacion-video]]

(Largo: 226 caracteres sin el enlace; acortar "y vuelve a renderizar" si el auditor lo exige a 220.)

## Parche de agentes (no aplicado)

- Agente video-auditor, seccion "## MOMENTO POSTERIOR (mp4 final)", despues de la linea 36 (compuerta 4): agregar item 4b "COHERENCIA DE EDICION Y ANIMACION: tabla corte -> frase -> transicion o animacion -> pagina o portada visible; cualquier fila que no cuadre bloquea".
- Agente video-auditor, seccion "## COMPUERTAS DE FRANCO 2026-11-16", tras la compuerta 17: agregar compuerta 18 con la checklist de arriba.
- Agente creador-creativos, seccion "### 6. Montaje" (linea 73 del agente): agregar "Antes de renderizar, la tabla corte -> frase -> transicion/animacion; las animaciones solo cuando la frase o la pagina lo piden."
- Skill anuncios-video: mismo paso en su seccion de montaje, si existe.
