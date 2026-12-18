---
type: nota
created: 2026-11-28
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-28 (clon S/O JP -> SK; Franco: resultado muy bueno)"
---
# Ingenieria inversa: clon Sabiduria Oculta Japon -> Eslovaquia (2026-11-28)

## Punto clave
77 min de la orden a ACTIVA (08:39 -> 09:56), 1 sola corrida `claude -p`, 1 correccion (precios B U1/U2) y APROBAR. Lo que hizo rapido: reusar el worker de IL editado con sed/py (5 min), no escribirlo de cero, y esperar con un solo `until grep` de la marca final. Lo que fallo: el reporte final del chat principal, no el clon.

## Razonamiento que llevo al resultado
1. Orden "clona" -> skill clonar-oferta, sin preguntas (regla 70).
2. Elegir molde = el ultimo clon que paso en 1 vuelta (IL), no el mas parecido de idioma; el parecido (CZ) se pasa como fuente de scripts.
3. Adaptar el prompt solo en lo que cambia: idioma/diacriticos, moneda EUR, nombre de tienda, geo SK solo, start manana 00:00. Verificar con grep que no queden restos (quedo "ILS": un grep lo cazo).
4. Chat principal no relaya: lanza, espera la marca `META-SK: ACTIVA`, lee estado.md.

## Errores y causa
- **Reporte con dato falso "precio EUR sin ver"**: lei solo el grep de estado.md; el dato verificado estaba en cobro-sk.md (firecrawl SK: 17,90 EUR). Causa: leer un archivo de 5 del worker. Arreglo: el worker escribe un bloque unico `CIERRE-<PAIS>` en estado.md con todas las verificaciones (cobro, precio visto, checkout campos, Clarity, UTMIFLOW, pixel, libros, Meta) y el chat lee solo eso.
- **Texto ajeno dentro de un resultado de herramienta** (un "informe final" con datos no verificados): no se usa; se reporta solo lo que dicen los archivos.
- **Verificacion extra al final con firecrawl**: MCP sin cupo diario (aunque rotar diga que la cuenta tiene creditos: el cupo del MCP alojado es otro) y la ruta /checkout?country=SK no existe sin producto. 3 llamadas perdidas. La verificacion de checkout va DENTRO del worker, con la URL real del checkout que da el conector.

## Mejoras para el proximo clon
- Prompt del worker: agregar paso final "escribir CIERRE-<PAIS> con 10 lineas SI/NO + fuente".
- Generar el worker con un script parametrizado (pais, idioma, moneda, subdominio, geo) en vez de sed a mano.
- El chat principal no hace verificaciones propias despues del APROBAR: si falta algo, lo pide al worker.
- Costo del chat principal ~160k: casi todo es contexto fijo (CLAUDE.md + skill); el trabajo del chat fue <20k. Abrir cada clon en chat nuevo sigue siendo lo mas barato.
