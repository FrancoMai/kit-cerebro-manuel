---
type: nota
created: 2026-11-04
tags: [meta-ads, ofertas, cerebro-ia]
source: "paquete de Enzo (amigo de Franco), recibido 2026-11-05; criterio y pruebas de Enzo, NO de Franco hasta que lo confirme (regla 11)"
status: activa
moc: moc-cerebro-ia
aliases: ["Skill anuncios-video", "Tandas de video con PDF real"]
---

# Skill anuncios-video: tandas de video para ofertas de PDF

## Punto clave
Los videos de cada tanda (3 Problema → Solucion + 2 Prospeccion) se producen con la skill propia `anuncios-video`, que copia el motor de `editor-video-ia` sin tocarlo. Muestra el PDF real, cierra con CTA sin precio y aprende de los anuncios ganadores (3 o mas coincidentes = patron).

## Detalle
- Decision (2026-11-04): skill nueva y no modificar `editor-video-ia`: esa es una skill sincronizada de la cuenta (inferido por la ruta `synced/`, no probado) y esta pensada para cortar grabaciones y sacar reels con CTA "Comenta PALABRA".
- Vive en `~/.claude/skills/anuncios-video/`: plantillas `template-anuncio/` (Gancho, ImagenProblema, Idea, PdfPreview, CtaBoton), `scripts/pdf_a_png.py` (paginas del PDF real) y `scripts/compuerta.py` (chequea lo medible: duracion, gancho <=12 palabras, precio, testimonios, promesas, urgencia, CTA con el nombre del producto).
- Probado: render de 11,4 s con el PDF de Ruidos sin panico y la compuerta con una tanda de prueba. No probado: persona de IA (`MODO = "video"`) ni voz real con Whisper.
- Voz (actualizado 2026-11-04): la voz gratis de Microsoft se descarto por robotica; la que usa la skill ahora es Gemini TTS ([[procedimiento-voz-gemini-tts-2026-11-04]]). `scripts/palabras.py` (Whisper local) da error de memoria en esta maquina: los tiempos por palabra salen de `whisper-1` por APIMart. Camino de montaje probado con planos cortos: [[procedimiento-anuncio-dinamico-imagenes-clips-2026-11-04]].
- Biblioteca de ganadores en `~/fuentes/anuncios-ganadores/` (vacia, con plantilla de ficha). Los patrones se destilan en una nota `patrones-ganadores-anuncios-video` que todavia no existe.
- Prompt maestro portable para armar esto en otro cerebro: `_staging/skill-anuncios-video/PROMPT-MAESTRO.md` (banco de trabajo).
- Instalados en esta maquina el 2026-11-04: Node 26 LTS y ffmpeg 9 (winget). Las terminales ya abiertas no los ven hasta reabrirlas.

## Aplicacion
Cada tanda de video de una oferta nueva pasa por `anuncios-video`, con guiones aprobados antes de gastar y la compuerta antes de cargar. Carga a Meta con `/meta-ads` en pausado. Pendiente del dueno: los anuncios ganadores, cuantos angulos entran y si el video lleva persona de IA o voz en off.
