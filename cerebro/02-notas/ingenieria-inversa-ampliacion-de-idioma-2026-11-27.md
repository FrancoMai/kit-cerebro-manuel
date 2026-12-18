---
type: nota
created: 2026-11-27
tags: [meta-ads, cerebro-ia]
source: "yo, sesion 2026-11-27 (chat de ampliacion de idioma)"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Ingenieria inversa ampliacion de idioma"]
---

# Ingenieria inversa: primera ampliacion de idioma (2026-11-27)

## Punto clave
Se lanzaron 3 campanas "Idioma X" (japones, hungaro, griego) y quedo automatizada la [[regla-ampliacion-de-idioma]]. Salio bien al final, pero hubo 4 tropiezos evitables: freno de Meta por medir de mas, una propuesta de exclusion de paises equivocada, bonos rotos en la landing y una tienda que no se pudo verificar. Abajo, lo que paso y el atajo para la proxima vez.

## El razonamiento que llevo a la regla (para reusar)
1. Franco pidio "todo por idioma desde el dia 1". Antes de aplicar, pidio criterio.
2. Argumento: 15 USD repartidos en 14 paises no ensenan nada, Meta gasta donde mostrar es barato (no donde compran), el bot decide por campana entera y los medios de pago se revisan pais por pais. Conclusion: testear chico y ampliar al ganar.
3. Se bajo a un caso real (Israel): la oferta esta validada pero el MERCADO no (traduccion, precio, pago). Ademas, afuera de Israel poca gente usa el celular en hebreo. Se testea primero.
4. Regla de oro que salio de ahi: ampliar el idioma suma mucho solo si hay mucha gente afuera con ese idioma (rumano, arabe, portugues). Se decide midiendo, no suponiendo.
5. Franco corrigio 3 cosas: 72 h con 3 ventas (no 48 h con 2), sacar SOLO el pais ampliado (otro idioma en el mismo pais no compite) y sumar un 2do pais al lanzar si comparte idioma.

## Errores y su atajo
| Error | Por que paso | Atajo para la proxima |
|---|---|---|
| Meta freno 30 min (code 17) | 75 mediciones de publico seguidas, con paises poco probables | Medir una vez por idioma y guardarlo (ampliacion-idioma-paises.json); elegir candidatos con cabeza antes de medir |
| Propuse excluir todos los paises donde corre la oferta | Generalice "no competir" sin pensar que la competencia es por idioma + pais | La competencia es misma audiencia: mismo idioma Y mismo pais |
| Bonos mostraban el tachado del principal | El agente puso {{original_price}} pelado en cada bono | Molde fijo: data-bmult con 6 decimales + bv(); escrito en el pedido del ejecutor |
| Ucrania sin verificar | firecrawl con location UA sale por US | Se anota SIN VERIFICAR, no se da por bueno |
| Errores de Meta al publicar | Tailandia pide edad 20; Singapur pide declaracion SINGAPORE_UNIVERSAL | Ya estan en el pedido del ejecutor |

## Lo que salio bien (repetir)
- Elegir con datos ya guardados: ventas de Impultienda (impul-ventas.json) + reporte de Luca, sin pedir nada nuevo.
- Revisar la segmentacion antes de duplicar: Portugal ya iba por idioma y se salvo de una campana repetida.
- Japon con 2 dias en los datos: se calculo el peor caso (dia 3 sin ventas) y seguia en ROAS ~4,9. Pensar el peor caso evita esperar sin necesidad.
- Datos dudosos se filtran con sentido: japones "en Corea, Taiwan e Indonesia" son estudiantes del idioma, no compradores.
- Duplicar campana, editar el conjunto y publicar campana + conjunto + anuncios en UNA llamada, sin leer borradores (leccion del rumano aplicada).
- Lo independiente en paralelo: monedas y vigia en segundo plano mientras se armaba la automatizacion.

## Ahorro de tokens
- El agente de monedas gasto ~275k tokens en 2 vueltas porque no tenia el molde de los bonos: dar el molde exacto en el pedido ahorra la segunda vuelta.
- Leer solo lo necesario: diario por grep, reporte de Luca y tabla de mercados; nunca borradores enteros.
- Chat de un solo tema muy largo (~270k): la proxima ampliacion la hace el ejecutor solo, sin chat.
