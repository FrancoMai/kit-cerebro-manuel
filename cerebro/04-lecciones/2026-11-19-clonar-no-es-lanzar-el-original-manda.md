---
type: leccion
created: 2026-11-19
tags: [productos-digitales, meta-ads]
source: "yo, sesion 2026-11-19"
status: activa
moc: "moc-productos-digitales"
validada: 2026-11-19
aliases: ["Clonar no es lanzar"]
---

# Clonar no es lanzar: el original manda

## Punto clave
Clonar una oferta en otro mercado con los agentes y reglas de oferta nueva produce un clon distinto del original. Con "clona/duplica X" se usa `clonar-oferta` y se copia exacto, solo traducido.

## Error
Clon Portugal (desde Italia): salio con 5 bumps y 4 anuncios (reglas 58 y ficha 1-1-3 de oferta nueva), imagenes de landing equivocadas, limites de postcompra y portadas sin copiar.

## Senal
Franco dice clona, duplica o replica una oferta ya lanzada en otro pais.

## Accion
Skill `clonar-oferta` (regla 70): manifiesto del original, traduccion, tienda identica, videos con misma receta y voz local, clon-auditor pieza por pieza. Nunca lanzar-oferta.

## Aclaracion (2026-11-19)
Tomar siempre la ultima version viva del original y traducir todo; cero restos de otro idioma.

## Recurrencia: clon NL (2026-11-19)
- Que paso: el clon NL salio con portada y 4 imagenes con texto sin traducir; 3 vueltas de auditor, 21 llamadas fallidas (desactivar_producto/alternar_seccion en tienda de HTML propio, Chrome CDP con timeout, hook de imagenes sin CRITERIO_OK), minis de 100-470 KB leidas 3-4 veces.
- Por que: el manifiesto no inventariaba imagenes con texto; se probaron herramientas que no aplican a HTML propio.
- Como evitar: inventario de imagenes con texto en el manifiesto; trampas de la skill clonar-oferta; comparar con `miniatura.py --par`, una vez.
- Senal: estas por armar el manifiesto de un clon -> detente y lista cada imagen con texto (cualquier idioma).
