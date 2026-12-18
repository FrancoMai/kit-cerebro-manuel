---
type: leccion
created: 2026-11-29
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-29"
---
# Orden "incluyendo idioma" = una sola campana con el pais dentro
## Punto clave
Si Franco pide lanzar o clonar "incluyendo idioma/paises", va UNA campana segmentada por idioma CON el pais original incluido. La campana "Idioma X" aparte y sin el pais solo existe cuando la dispara la regla automatica de ampliacion (3 dias, ROAS>=2, 3 ventas). Orden directa literal > estructura de regla automatica.
## Caso
Clon a Brasil: pidio "incluyendo la ampliacion de idiomas" (pt-BR). Se armaron 2 campanas (solo BR + pt-BR excluyendo BR). Arreglo: pausada la de BR, BR quitado de excluidos.
## Accion
Antes de escribir el prompt del trabajador, releer la orden de Franco y poner en la respuesta previa la estructura exacta (N campanas, paises, exclusiones); si contradice la orden, se corrige ahi.


## 2026-12-10: escalar = paises primero, idioma despues (Franco)
- Que paso: el bot armo "Idioma Rumano Biblia Etiope" (CP CEREBRO 2) con la oferta en solo 3 paises. Franco: una ganadora se escala a MERCADOS concretos (clonar-oferta); idioma recien despues, referencia 15-20 paises nuevos (no numero fijo), con los idiomas que mejor funcionan.
- Por que: la regla del 27/11 disparaba por ROAS/ventas de UN pais sin contar en cuantos mercados corria la oferta.
- Como evitar: ampliacion_idioma.py exige MIN_MERCADOS=16 (original + 15); antes de sugerir idioma, contar mercados en [[tabla-rendimiento-por-mercado]].
- Senal: estas por crear o sugerir una campana "Idioma X" -> detente si la oferta corre en menos de ~15 paises: clonar a paises.
- Un numero que Franco da como referencia ("15 a 20") se guarda como referencia; el piso de maquina = la punta baja, dicho.
- Caso: [[ingenieria-inversa-escala-3-ofertas-9-mercados-2026-12-10]]
