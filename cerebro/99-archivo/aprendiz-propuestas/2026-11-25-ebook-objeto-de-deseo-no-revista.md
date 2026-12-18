# Propuesta aprendiz 2026-11-25: ebook = objeto de deseo, no revista

Senal: plan de ebook con 1 imagen por pagina + texto maquetado; Franco: "no quiero que se vea asi nomas, tipo revista".
Causa raiz: el plan optimizo orden y legibilidad, no el deseo; nadie definio como se ve un libro que la gente quiere.
Recurrencia: 1ra vez con esta causa (hermana de ebook extrema ilustracion). Accion: ADD.

## Leccion (<=1500 car)
---
type: leccion
created: 2026-11-25
tags: [productos-digitales, ofertas]
status: activa
moc: moc-productos-digitales
---
# El ebook tiene que verse como objeto de deseo, no como revista
## Punto clave
Un libro con 1 imagen + texto maquetado se ve a revista o documento y no da ganas de tenerlo. Cada ebook de toda oferta se ve como un libro de lujo (grimorio, tomo antiguo): cada pagina es una pieza de arte epica, llamativa y jugosa.
## Accion
- Cada pagina: marco completo y ornamentado (no solo una imagen con texto debajo), fondo con textura/ilustracion, jerarquia tipografica de libro. Cero fondo blanco liso.
- Apertura de cada capitulo: ilustracion a sangre (a pagina entera) con titulo integrado.
- Cero aspecto revista, folleto o documento; cero paginas planas.
- Se aplica el estilo collage vigente de Impultienda cuando use Impultienda; el marco/lujo va por encima.
- PRUEBA DE 3 PAGINAS antes del lote: apertura de capitulo, pagina de contenido, pagina de cierre. Mirar miniatura y preguntar: la querria alguien? Si parece revista, rehacer el enfoque (no reintentar igual) y recien despues generar el lote.
- Caso: Manifestazione nascosta IT, plan 1 imagen + texto (Franco, 2026-11-25).

## Linea INDEX
ebook plan de 1 imagen + texto, aspecto revista/plano/blanco -> objeto de deseo: marco completo, apertura a sangre, prueba de 3 paginas antes del lote [[2026-11-25-ebook-objeto-de-deseo-no-revista]]

## Checklist (<=220)
2026-11-25 | ebook-constructor/auditor: ebook = libro de lujo (marcos completos, capitulo a sangre, cero revista ni blanco); prueba de 3 paginas antes del lote [[2026-11-25-ebook-objeto-de-deseo-no-revista]]

## Parche
- ebook-constructor, seccion de plan/generacion: agregar paso "prueba de 3 paginas (apertura, contenido, cierre) aprobada antes del lote".
- ebook-auditor, lista de chequeos: "CORREGIR si una pagina se ve revista/folleto, fondo blanco liso o sin marco; apertura de capitulo sin ilustracion a sangre".
- skill ebook-apimart (ubicar su ruta; no esta en .claude/skills/ebook-apimart): agregar los mismos criterios al prompt de pagina.
