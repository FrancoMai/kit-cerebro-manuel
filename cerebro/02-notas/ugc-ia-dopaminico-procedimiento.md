---
type: nota
created: 2026-10-21
tags: [meta-ads, ofertas]
source: "Lautaro, cerebro propio (criterio: sesion 2026-10-17, al ver las versiones V1 y V2 de sus UGC; procedimiento: produccion de Claude 2026-10-16/17), destilado para Nahue 2026-10-21"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["UGC IA dopaminico", "Videos UGC con persona de IA y edicion de winners"]
---

# UGC con IA dopaminico: criterio y procedimiento

## Punto clave
La persona de IA que habla (metodo 6C) sola no alcanza: todo UGC lleva gancho viral, edicion
dopaminica (cortes, graficos, subtitulo con salto), el producto igual al real y un CTA
clarisimo, acelerado x1,25. El procedimiento completo es la skill `ugc-dopamina`; en una Mac
chica se produce de a un proceso pesado por vez.

## Criterio de Lautaro (sesion 2026-10-17)
- Gancho viral SI O SI en el arranque (texto + imagen que frenen el scroll).
- Cambios de plano dopaminicos (cortes, zoom, inserts), elementos graficos impactantes,
  subtitulos mas dinamicos que la palabra suelta del 6C, gesticulacion y urgencia para que la
  persona se quede.
- CTA SUPER claro: que diga exactamente que tocar y que pasa, dicho y escrito, con flecha al boton.
- Referencia: la carpeta WINNERS de la oferta en Drive (videos con IA que ya vendieron: gancho
  con accion de manos, banner censurado con emoji, cortes cada 2-6 s a planos del producto,
  sello de oferta, caja de CTA con flechas). Releerla antes de editar un UGC nuevo.
- Despues de aprobar la V2 ("me encantaron y los voy a subir asi"): el producto en el video
  MUCHO mas parecido al original y bien presentado en el detalle; acelerar x1,2-1,3; avatares
  mas sensuales e hipnoticos (pero reales y vestidos); variar la toma (selfie con el celular en
  la mano, con la pareja, restaurante, podcast; no siempre en la mesa).

## Detalle: como se hace
Skill `ugc-dopamina`; codigo en ~/herramientas/metodo-6c/proyectos/_ugc-dopamina/.
1. Guion de 5 clips (16-20 palabras); el 1 es el gancho dicho con el producto en la mano.
   Contenido REAL del producto (consignas, paginas, piezas que existen); sin escasez ni
   testimonios inventados; sin aclarar el formato (digital o fisico) ni dar precio.
2. Persona sensual pero real (poros, dientes marfil), vestida, con la cabeza DERECHA en el
   prompt de la foto ("head perfectly upright and level"; si no, sale inclinada 10-23 grados) y
   el producto con su diseno real.
3. Clips con Omni por ApiMart (~0,35 USD c/u), la toma limpia del metodo 6C y encima la edicion
   en Remotion: replica exacta del producto (tipografia, iconos, numeracion), piezas animadas,
   timer, sello de oferta, banner, subtitulo, recordatorio y CTA rojo con flechas, sonidos.
4. Acelerar x1,25, comprimir a menos de 10 MB y subir a Drive por Chrome (POR SUBIR de la
   oferta, carpeta con fecha); tarjeta en Trello con el link.
- Costo de referencia (ApiMart, 2026-10-17): 4 talking heads sin edicion ~13 USD; una tanda
  de 12 UGC de 25-29 s ~38-40 USD (110 tareas). Gasta saldo: cotizar y pedir OK.
- Maquina: UNA generacion y UN montaje o render a la vez, con el freno de la skill
  (v3_seguro.sh). Errores que ya costaron plata:
  [[2026-10-17-metodo-6c-guion-sin-palabras-ambiguas-y-render-de-a-uno]].
- En ofertas para adultos rigen los limites de creativos de [[reglas-operacion-de-lautaro]]
  (sin nalgas, nadie desnudo): mirar cada clip y la miniatura antes de entregar.

## Aplicacion
Todo UGC nuevo de cualquier oferta pasa por la skill `ugc-dopamina` y por este criterio. Cada
tanda se mide a los 3-5 dias en [[registro-pruebas-meta-ads]]. Relacionadas:
[[metodo-6c-persona-ia-habla-a-camara]].
