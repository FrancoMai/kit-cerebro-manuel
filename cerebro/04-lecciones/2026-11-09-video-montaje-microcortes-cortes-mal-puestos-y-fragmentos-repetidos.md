---
type: leccion
created: 2026-11-09
tags: [meta-ads, ofertas]
status: activa
moc: moc-meta-ads
source: "Franco, sesion 2026-11-09"
validada: 2026-11-09
---

# Video: microcortes, cortes mal puestos y fragmentos repetidos

## Punto clave
El dinamismo del molde (cortes rapidos) esta aprobado, pero el montaje dejo clips de un instante, cortes en mitad de una accion o frase, y el mismo fragmento repetido dentro de un video. Eso parece un bug y baja la calidad. Hay que medirlo en el mp4 final, no suponerlo.

## Senal
Al revisar un video final: un clip dura menos de ~0,8 s, el corte cae a mitad de palabra o de movimiento, o el mismo tramo de un clip fuente aparece dos veces.

## Que hacer
1. Ningun clip visible dura menos de 0,8 s (excepto flash intencional declarado de <=2 por video). Preferible 1,2 s o mas.
2. Cortar solo en limite de frase, pausa de voz o golpe de musica; nunca a mitad de palabra ni de gesto del clip fuente.
3. Cada tramo de clip fuente se usa UNA vez por video: sin solapar rangos (inicio-fin) de la misma fuente. Si falta material, usar otro clip, no repetir.
4. Medir sobre el mp4 final (detectar cambios de escena y listar duraciones) y mirar cuadros de cada corte; no aceptar un reporte del montador.
5. Calidad: no estirar ni reescalar clips chicos hasta verse borrosos; si la fuente es mala, cambiarla.

## Por que
Franco vio los 5 Nuggets PL: dinamismo perfecto, pero cortes absurdamente cortos, repetidos y con perdida de calidad. Lo demas estaba bien.
Relacionada: [[2026-11-09-video-musica-baja-y-tarde-compuertas-no-corridas-reporte-no-es-evidencia]], [[2026-11-08-video-anuncio-checklist-pre-entrega-musica-clips-paginas-gancho]].

## Reafirmada 2026-11-11 (oferta higado graso PL, 5 videos)
- Pasaron los autochequeos y ambos auditores dieron CORREGIR: cajas rojas que encierran varias tarjetas, V2 de 43,6 s (rango 30-40), umbral del autochequeo distinto de la regla (debe ser 0,8 s).
- Con paginas enteras sin zoom, el dinamismo exige cambiar de pagina cada ~1,2 s; la musica de prospeccion suena continua.
- La promesa va LITERAL de la ficha en guiones (un guion abrio con "45 obiadow" y no coincidio).
- video-auditor PREVIO corre ANTES de renderizar; si corre despues, cada correccion cuesta un render y voz.
