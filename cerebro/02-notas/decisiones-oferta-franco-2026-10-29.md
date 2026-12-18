---
type: nota
created: 2026-10-29
tags: [ofertas, meta-ads, cerebro-ia]
status: activa
source: "yo, sesion 2026-10-29 (Franco decidio fila por fila el cruce con el metodo de un mentor; ver [[metodo-mentor-luca-resumen]])"
moc: "[[moc-meta-ads]]"
aliases: ["Decisiones D1-D29", "Metodo vigente de ofertas"]
---

# Decisiones vigentes de oferta, anuncios y escala (Franco, 2026-10-29)

## Punto clave
Una fila = una decision = un dueno (Franco). Gana esta tabla sobre cualquier skill, nota o regla vieja que diga otra cosa. Vale para OFERTAS NUEVAS desde 2026-10-29; lo que ya esta activo no se toca (Franco lo maneja a mano). El bot de presupuesto quedo en SOLO REPORTE.

## Etapa A: elegir la oferta
- D1 Fuente: no se replica una oferta. Se busca un nicho madre general y de ahi salen ideas de subnichos (patrones, no copia).
- D2 Variantes: matriz de variables que se cruzan, valida para CUALQUIER nicho (quien es x etapa o edad x problema o deseo x contexto). Ejemplo del mentor (perros: raza x edad x problema) es solo ejemplo. Se arman ~10 ofertas por matriz.
- D3 Filtro: `investigar-mercado` califica 0-10 con semaforo por mercado; NO excluye. El test decide.

## Etapas B, C, D: referencia, precio, landing
- D4 Desarme completo pero OPTIMIZADO: liviano en tokens, sin extremismo ni exclusion.
- D5 Precio del front: los del mentor tal cual. Oeste de Europa 19,90 EUR; EE.UU. 27 USD; Este (Polonia, Rumania, Croacia) ~17 USD hoy y subiendo; siempre moneda local. Claude decide bump, upsells y downsells (front base 15-20 USD).
- D6 Bump y upsell: sin cambio (ticket alto con upsell y post-compra).
- D7 La misma promesa en anuncio = portada = landing. Regla agregada a `evaluar-landing`.
- D8 Producto: PDF corto palpable + EXACTAMENTE 3 bonos (Franco 2026-12-10, metodo Luca; antes "de 2 a 4 como maximo").
- D9 Landing: version rapida y baja en tokens. Solo subnichos por ahora, no ofertas grandes.
- D10 Cero testimonios en toda oferta nueva. Contador de 15 minutos (no 9) en toda oferta nueva. Lo ya activo queda como esta.

## Etapa E: anunciar
- D11 Video primero; imagen secundaria.
- D12 Anuncios: 3 de oferta (estructura SIEMPRE problema / solucion) + 2 de prospeccion. Estructuras escritas en [[estructuras-de-anuncio-problema-solucion-y-prospeccion]] (2026-10-29); las demas estructuras guardadas no se usan por ahora.
- D13 Siempre 5 anuncios en UN solo conjunto. Los creativos NUNCA se renuevan solos, solo si Franco lo pide.
- D14 (reemplazada por D32, 2026-11-14) Presupuesto de test: la matematica del mentor aplicada a la capacidad financiera del momento.
- D15 (DEROGADA por D33 final, Franco 2026-11-14: se apaga a las 48 h sin ganancia, sin corte de 15 USD) Apagado: regla general 48 h desde el lanzamiento. Si en las primeras 24 h se gasto el 70% del precio del front, las metricas son malas y no hay ventas, se apaga. Con metricas muy buenas se deja hasta completar 48 h aunque no haya ventas. Con ventas, se deja activa.
- D16 Advantage+ prendido en campana y conjunto. A nivel anuncio solo "CTA Advantage" y "comentario relevante". El catalogo NUNCA va (ni campana, ni conjunto, ni anuncio).
- D17 Estructura a rajatabla: 1 campana, 1 conjunto, 5 anuncios. Una campana por pais e idioma. (Lo de las "3 semanas" fue error de lectura: se ignora.)
- D18 Identidad: 1 pagina de Facebook + 1 Instagram con nombre generico en ingles (ej. "Robert the dog trainer") POR NICHO GENERAL (salud, dinero, etc.), no por oferta.

## Etapa F: escalar
- D19 (REEMPLAZADA por D34, 2026-11-14: +20% y x2 con ROAS>=7) Escala = la del mentor al 100%: UN solo salto segun el ROAS del test (2 -> 50 USD, 3 -> 100, 4 -> 150, ~6 -> 250, 8+ -> 500) y no se toca mas. El bot mira 1 vez por dia y solo reporta. Lo activo hoy lo maneja Franco a mano.
- D20 Fin de vida: cuando la campana baja a ROAS ~1,7, se crea una campana BidCap con el mejor anuncio (mas ventas, mejores metricas), puja de referencia 10 USD (varia con la matematica del precio del front).
- D21 No se renuevan creativos. 5 por oferta: 3 problema/solucion + 2 prospeccion.
- D22 Reinversion (~50% del profit en testeo): solo aviso y guia, no regla dura.
- D23 Medicion por promedio semanal / ventanas: igual que antes.
- D24 Umbral de ROAS: objetivo 2, minimo 1,5, equilibrio 1,12. Igual que antes.

## Etapa G: mercados y sistema
- D25 `espia-ofertas` suma al semaforo: Rumania, Polonia, Chequia, Golfo Arabe, India, Dinamarca.
- D26 PIXEL: REGLA DE LAS 3 PATAS (Franco con el mensaje de Meta, 2026-11-11; REEMPLAZA "1 pixel por nicho", que cruzo una venta PAN->NUGGETS). Causa: Meta atribuye por PERSONA (ventana 7d click / 1d view), no por dominio ni UTM; dos ofertas en el mismo pais solapan audiencia. En paises distintos no hay solapamiento.
  1. Oferta distinta + mismo pais = 1 pixel por oferta, SI O SI, llamado "Pixel <producto>" (navegador + API de Conversiones con el mismo event_id).
  2. Misma oferta + mismo dominio + pais distinto = mismo pixel; se separa por campana/conjunto de cada pais (acumula aprendizaje).
  3. Misma oferta + dominio distinto + pais distinto = Opcion A (1 pixel por dominio/pais, atribucion limpia) u Opcion B (1 pixel compartido, mas volumen; la que usamos). En la B: SIN conversion personalizada por dominio (retirada por Franco 2026-11-23, repetido 2026-12-02); se optimiza a Purchase del pixel compartido.
  Caso PAN vs NUGGETS (Polonia): Nuggets queda prendida con su pixel actual (Pixel Comida); se pausa la campana vieja de PAN y se relanza con "Pixel Pan"; solo PAN vuelve a aprendizaje.
- D27 Una sola tienda de Impultienda con codigo madre multi-idioma: DESCARTADO 2026-10-31, ver [[decisiones-landings-franco-2026-10-31]] (una tienda por oferta y pais).
- D28 Sistema con Claude: las skills engranan en un flujo coherente y 100% automatico, sin necesidad de Franco.
- D29 Todo en Impultienda por MCP (`https://<tienda>.impultienda.ar/mcp`, verificado en vivo 2026-10-29: pide token Bearer). Hasta conectarlo se sigue por Chrome de trabajo.

## Alcance y dueno
Dueno de cada fila: Franco. Reemplaza para ofertas nuevas: regla 18 (identidad), regla 30 (un pixel por tienda), regla 40 (contador de 9 min). Upsells: Franco compro cupos aparte en Impultienda y autorizo a Claude a elegir los que crea convenientes.
