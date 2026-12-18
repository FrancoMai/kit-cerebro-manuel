---
type: procedimiento
created: 2026-11-27
tags: [meta-ads, productos-digitales]
status: activa
moc: "moc-meta-ads"
source: "yo, sesion 2026-11-27 (Franco: estrategia de campanas por idioma a muchos paises)"
---

# Campana por idioma a muchos paises (reusar una oferta que ya vende)

## Punto clave
Se duplica la campana ganadora del pais base y se apunta al IDIOMA (locale) en los paises con hablantes e inmigrantes, sin el pais base. La tienda es la misma: Markets prendido, landing con marcadores y el bot Cerebro-Markets-Auto suma las monedas de los paises que compran. Unas 12 llamadas y ~15 minutos.

## Pasos (en este orden, sin desvios)
- OBLIGATORIO (Franco 2026-11-28): elegir ANUNCIANTE y PAGADOR en todos los sectores del conjunto (dsa_beneficiary/dsa_payor); sin eso no publica. [[2026-11-28-meta-conjunto-sin-anunciante-y-pagador-no-publica]]
1. **Ver que ya vende:** leer la campana base en vivo (gasto y compras; Impultienda es la verdad).
2. **Codigo del idioma:** Graph `search?type=adlocale&q=<idioma>` con el token de meta_ads.py. Rumano = 32.
3. **Paises:** los que hablan el idioma + diaspora grande, SIN el pais base, para no pisarlo. Se le muestran a Franco y el elige (lista / solo Europa / mundo).
4. **Duplicar** la campana con `ads_duplicate_entity`. Despues, en el borrador:
   - nombre "Idioma <X> S/O - dd/mm/aa";
   - presupuesto de la campana 15 USD y `daily_budget:null` en el conjunto ([[2026-11-27-duplicar-campana-meta-presupuesto-y-publicar-hijos]]);
   - `start_time` al dia siguiente a las 00:00 +0100 (Paris);
   - targeting con countries + `locales` [codigo] + `advantage_audience` 1. Doc oficial: con Advantage+ el idioma es un limite fijo.
5. **Publicar** campana + conjunto + anuncios en un solo `ads_activate_entity` con `object_ids`, y despues lanzar el agente meta-vigia.
6. **Tienda:** con impultienda_ver_markets, crear de a uno los mercados de las monedas principales de esos paises. Pasar los precios de la landing a marcadores y los bonos a bv(). Comprobar como visitante en 3 paises y en el pais base, que tiene que verse igual que antes.
7. Anotar una linea en el diario. El bot (02:15 y 14:00) suma despues las monedas de los paises que compren ([[procedimiento-bot-markets-automatico]]).

## Ahorro de tokens
- No leer el HTML entero: con firecrawl query "every price with currency" se ve que falta en 1 llamada.
- Salidas grandes de Meta (borradores, creativos) a archivo + grep.
- Un chat por oferta; pasando 150k, /orden y chat nuevo.
