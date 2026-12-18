# Propuesta aprendiz 2026-12-01: pixel entre portfolios sin verificar = crear "<nombre> 2.0"

Accion: ADD (grep "error_user_msg", "share pixel", "2.0" en INDEX y reglas-de-franco: sin match).
Recurrencia: 1ra vez (3 vueltas en el mismo caso).

Senal de deteccion: error Meta "Business is not allowed to share pixel" al compartir pixel entre portfolios, o cualquier error de Meta antes de pedirle algo a Franco.
Causa raiz: se propusieron pasos manuales y tokens a Franco sin leer error_user_title/error_user_msg completos.

## Leccion propuesta: 04-lecciones/2026-12-01-meta-pixel-entre-portfolios-crear-2-0.md
---
type: leccion
created: 2026-12-01
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-12-01"
---
# Pixel que no se puede compartir entre portfolios: se crea "<nombre> 2.0"

## Punto clave
Meta bloquea compartir un pixel a otro portfolio si el business no esta verificado ("New businesses can share a pixel... after several weeks"), por API y a mano. No hay token ni paso de Franco que lo destrabe. Se crea el pixel de nuevo en el portfolio destino.

## Accion
1. Ante TODO error de Meta, leer error_user_title y error_user_msg completos antes de proponer pasos o pedir tokens.
2. Pixel no compartible: POST /{business}/adspixels con el nombre viejo + " 2.0", luego POST /{pixel}/shared_accounts a la cuenta publicitaria.
3. Cargarlo en la tienda con su token CAPI (regla 23) y quitar el viejo en el mismo paso (regla 68: 1 pixel por tienda).
Caso: migracion de cuenta dada de baja a un portfolio nuevo, 2026-12-01 (3 vueltas perdidas pidiendo tokens).

## Linea de INDEX (meta-ads)
- Error Meta "not allowed to share pixel" -> leer error_user_msg completo; pixel no compartible = crear "<nombre> 2.0" en el portfolio nuevo + CAPI + quitar viejo [[2026-12-01-meta-pixel-entre-portfolios-crear-2-0]]

## Linea de checklist (reglas-de-franco-para-agentes)
- 2026-12-01 meta-armador: Lee error_user_msg antes de pedir algo; pixel que Meta no deja compartir entre portfolios = crear "<nombre> 2.0", CAPI, quitar viejo. [[2026-12-01-meta-pixel-entre-portfolios-crear-2-0]]

## Parche sugerido (no aplicado)
Agente meta-armador, seccion de pixel/errores: agregar la linea de checklist de arriba.
