---
type: nota
created: 2026-11-29
tags: [meta-ads, productos-digitales]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-29 (clon S/O Japon a espanol sin AR; correcciones de Franco)"
aliases: ["Ingenieria inversa: clon S/O espanol sin Argentina 2026-11-29"]
---
# Ingenieria inversa: clon S/O en espanol, todos menos Argentina (2026-11-29)

## Punto clave
El clon salio con 4 fallas que vio Franco y no los auditores: geo solo Europa, idioma ingles, "Optimizar destino del sitio web" prendido y precio en USD en Argentina. La causa fue una sola: el prompt del trabajador lo escribi yo con valores de Meta inventados ("latam", "northamerica", locale 6), y nadie comparo el conjunto VIVO contra lo pedido. Arreglo: tabla de valores validos + releer en vivo + meta-auditor que compara la intencion contra lo vivo.

## Lo que salio bien (repetir)
- Analizar Stripe vs Impul Pay antes de elegir (correccion de Franco al plan).
- Guardar en el momento la regla "tienda Argentina = solo Argentina".
- Correccion en la MISMA campana, sin rehacerla; se re-aprobaron los 4 anuncios y quedaron 0 borradores.
- Las mejoras esenciales (comentarios relevantes, mejorar CTA) se respetaron.

## Errores propios (no repetir)
1. **Valores de Meta de memoria.** "latam" y "northamerica" no existen: Meta los descarta SIN error y deja solo el grupo valido (europe). Validos: south_america, central_america, north_america, caribbean, europe (+ asia, africa, oceania).
2. **Locale equivocado.** Puse "ej. 6 y 23": el 6 es ingles. Espanol = 7 (Espana) + 23 (todos). Ingles = 6 y 24.
3. **El primer arreglo repitio el error** ("latam" otra vez): corregi sin consultar la tabla, por apuro. Tras un arreglo, releer en vivo SIEMPRE.
4. **"Optimizar destino del sitio web"** no lo maneja el conector y queda prendido por defecto en destinos personalizados: se apaga en el Administrador al publicar. Vale para toda campana, no solo clones.
5. **Markets:** con mercados propios, un pais sin mercado paga en la moneda Default (USD). Argentina necesitaba su mercado ARS (32000, tachado 128000 = precio/0,25), aunque la campana excluye AR (alguien de AR igual entra).
6. **Auditor por proxy:** meta-auditor aprobo porque revisa estructura, UTM y pixel, pero NO compara geo/idioma contra el pedido. Es la regla 9 (verificar por artefacto) aplicada al pedido, no solo al formato.

## Razonamiento que llevo al resultado
- Franco vio Europa sola -> sospecha: el campo se escribio y Meta lo cambio. Releer targeting vivo confirmo que country_groups quedo ["europe"]: Meta borra sin avisar lo que no reconoce.
- Si Meta descarta en silencio, el exito de la llamada no prueba nada: solo prueba el valor releido. De ahi la regla "re-leer en vivo y comparar campo por campo".
- USD en AR: la pregunta fue "¿que ve un visitante sin mercado?" -> el Default. Respuesta: crear el mercado, no tocar el precio base.

## Para la proxima (orden eficiente, menos tokens)
1. Antes de escribir el prompt del trabajador: copiar los valores de la tabla de la leccion [[2026-11-29-meta-segmentacion-idioma-y-grupos-de-paises-verificar-en-vivo]], nunca de memoria.
2. Despues de crear el conjunto: 1 lectura de targeting (geo, exclusiones, locales) y comparar con el pedido de Franco escrito en estado.md.
3. Al publicar: apagar "Optimizar destino" y ver Markets de cada pais hispano + AR.
4. meta-auditor recibe el pedido literal y compara intencion vs vivo (agregado a su checklist).
5. Chat: llego a 218k por relayar informes; avisos de agentes <=5 lineas.

APRENDIZAJE: un valor de API que se acepta sin error no esta aplicado hasta releerlo en vivo; los valores de enumeraciones (paises, idiomas) salen de una tabla verificada, nunca de memoria.
