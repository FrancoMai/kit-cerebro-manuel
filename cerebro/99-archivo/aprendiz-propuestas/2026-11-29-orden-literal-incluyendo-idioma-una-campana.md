# Propuesta aprendiz 2026-11-29: "incluyendo idioma" = UNA campana con el pais dentro
Accion: ADD (grep "incluyendo|literal|ampliacion" en INDEX y clonar-oferta: sin match sobre esta causa). Recurrencia: 1ra vez.

## Senal de deteccion
Franco pide lanzar/clonar/modelar "incluyendo idioma/paises/ampliacion" y el plan arma 2 campanas (pais solo + "Idioma X" sin el pais).

## Causa raiz
Se aplico la estructura de una regla automatica (ampliacion a 3 dias, sin el pais) sobre una orden directa de Franco que decia otra cosa.

## Leccion propuesta: 04-lecciones/2026-11-29-orden-incluyendo-idioma-es-una-sola-campana.md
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

## Linea de INDEX (meta-ads)
- [meta-ads] **Orden "incluyendo idioma/paises"** -> UNA campana por idioma con el pais dentro; "Idioma X" sin el pais solo por regla automatica. [[2026-11-29-orden-incluyendo-idioma-es-una-sola-campana]]

## Linea de checklist (agentes: orquestador lanzar-oferta, clonar-oferta, modelar-oferta)
- 2026-11-29 | orquestador | Si la orden dice "incluyendo idioma/paises", UNA campana por idioma con el pais original dentro; nunca "Idioma X" sin el pais. [[2026-11-29-orden-incluyendo-idioma-es-una-sola-campana]]

## Parches exactos (no aplicados)
- skill clonar-oferta SKILL.md, seccion de reglas (tras linea 17 "Clon literal"): agregar "- **Orden 'incluyendo idioma/paises' = UNA campana por idioma con el pais original DENTRO** (sin excluirlo). La campana 'Idioma X' sin el pais solo la crea la regla automatica de ampliacion. Antes de escribir worker-clon.txt, copiar la orden literal de Franco al prompt y declarar N campanas."
- skill lanzar-oferta y modelar-oferta SKILL.md, seccion de campana: misma linea.
- 02-notas/regla-ampliacion-de-idioma.md, al final: "Excepcion: orden directa de Franco 'incluyendo idioma' en el lanzamiento = una sola campana con el pais incluido (manda el texto literal)."
