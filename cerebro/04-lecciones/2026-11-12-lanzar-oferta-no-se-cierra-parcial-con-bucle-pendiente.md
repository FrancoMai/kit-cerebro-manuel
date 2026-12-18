---
type: leccion
created: 2026-11-12
tags: [ofertas, meta-ads]
status: activa
recurrencias: 1
validada: 2026-11-12
moc: moc-meta-ads
source: "yo, sesion 2026-11-12 (Franco: 'no lanzaste la oferta, hace ingenieria inversa'; oferta higado graso PL)"
---

# "lanza X" no se cierra en PARCIAL mientras haya un bucle de correccion posible

## Punto clave
Franco dio la orden "lanza X de punta a punta, solo, nada a medias". Se cerro el turno en PARCIAL con 5 videos
rechazados por los auditores y la campana sin armar. Los auditores devolvieron fallas concretas y arreglables
(clips, frase, duracion); el bucle trabajador -> auditor -> arreglo (max 3 vueltas) no se corrio. Reportar fue mas facil que arreglar.

## Causas raiz (de la mas a la menos pesada)
1. CIERRE PREMATURO: el skill permite "LANZADA/PARCIAL" pero no dice que PARCIAL con fallas arreglables esta prohibido
   cuando Franco ordeno lanzar. Resultado: se escribio estado.md en vez de arreglar V4/V5/V1.
2. ORDEN INVERTIDO EN VIDEOS: se renderizaron 5 videos (23:11-23:20) ANTES del video-auditor PREVIO (guion + tabla frase-clip)
   y del jurado. Los auditores llegaron al final y encontraron lo que habria atrapado el previo: clips de fritura/pizza/bacon en una
   oferta para el higado, ganchos sin dolor, 50 s de duracion, "Musisz" por "Nie musisz".
3. LIMITES DE LA PLATAFORMA DESCUBIERTOS AL FINAL: landing de HTML propio (reemplazar_texto_landing no sirve; se edita con guardar_html),
   modal de downsell en espanol sin textos editables, aviso del checkout. Faltaba un pre-vuelo "que puede y que no puede esta tienda".
4. SCHEMAS POR ERROR: 5+ llamadas al conector se gastaron adivinando parametros (configurar_checkout vacio, bloques_checkout, reemplazar_texto).
5. COSTO DE CONTEXTO/CUOTA: agentes caidos por el limite de 5 h (hasta las 3), conector dado por caido (404) cuando estaba vivo,
   chat llegado a ~124k sin dejar el trabajo repartido en agentes angostos paralelos.

## Que hacer distinto (accionable)
- Con orden "lanza X": prohibido cerrar en PARCIAL si queda una vuelta de correccion disponible. Se cierra solo con LANZADA o
  BLOQUEADO real (conector caido, limite de cuota, permiso negado) con el paso exacto en estado.md.
- Videos: guion + tabla frase-clip + clips elegidos -> video-auditor PREVIO -> jurado sobre el guion -> RECIEN ahi render.
  Clips de la tabla se filtran por el tema (higado/salud: nada frito, pizza, bacon, embutido); duracion 30-40 s se mide en el guion.
- Pre-vuelo de plataforma ANTES de la etapa B: tipo de landing (plantilla o HTML propio), textos fijos de la plataforma
  (modal downsell, avisos de checkout) y que herramienta los edita. Lo no editable se decide al inicio (desactivar), no al final.
- Antes de llamar una herramienta del conector por primera vez: ToolSearch select:<nombre> para traer el schema.
- Lo que depende de cuota (agentes) se lanza angosto y en una tanda; si cae por limite, se sigue lo que no gasta cuota (ffmpeg, scripts, conector).

## Verificacion
Proxima oferta: estado.md debe mostrar video-auditor PREVIO con fecha anterior al render, y el turno final solo dice LANZADA o BLOQUEADO.
