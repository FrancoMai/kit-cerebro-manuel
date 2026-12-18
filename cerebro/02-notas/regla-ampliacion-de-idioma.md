---
type: nota
created: 2026-11-27
tags: [meta-ads, productos-digitales]
source: "yo, sesion 2026-11-27"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Ampliacion de idioma", "Campana por idioma"]
---

# Regla: ampliacion de idioma (Franco, 2026-11-27, regla dura)

## Punto clave
PRIMERO PAISES (Franco, 2026-12-10, manda sobre lo de abajo): una oferta que gana se escala a MERCADOS concretos (ej. Chequia, Corea), con clonar-oferta. La campana "Idioma <X>" es lo ULTIMO: recien despues de escalar a mercados (referencia 15-20 paises nuevos, no numero fijo), y con los idiomas que mejor funcionan. Caso: el bot armo "Idioma Rumano Biblia Etiope" (ex CP CEREBRO 2, <ID>) con la oferta en 3 paises; Franco lo marco como error y se pauso con gasto 0. ampliacion_idioma.py exige MIN_MERCADOS=16 (original + 15, referencia 15-20).
Se testea y se lanza en 1-2 paises que tengan sentido total. Si la campana de un pais tiene 3 dias cerrados con ROAS real de Impultienda >= 2 y 3+ ventas, Claude crea SOLA la campana "Idioma <X>": misma tienda, pixel y anuncios, 15 USD, programada para el dia siguiente, segmentada solo por el idioma de la oferta, sin el pais original. Sin preguntar. ALCANCE (Franco, torre, 2026-12-10, segun 2026-11-29): idioma de pocos paises (ej. rumano, checo) = pocos paises con inmigrantes reales; idioma de muchos paises (espanol, portugues) = todos los continentes excluyendo solo el pais original, porque la lista corta dejaba afuera paises clave.

## Lanzar ("lanza X en <pais>")
- 1 pais, o 2 si el segundo comparte idioma y tiene mucho potencial (seria tonto no ponerlo). Ej.: NL + BE, FR + LU + CH + Quebec.
- Excepcion: oferta atada a un pais puntual = solo ese pais, nunca ampliacion.

## Ampliacion de idioma
0. Compuerta previa (2026-12-10): la oferta corre o corrio (10+ USD) en el original + ~15-20 mercados nuevos (referencia; piso 15) (logs/mercados-tabla.json). Sin eso no hay idioma.
1. Disparo: 72 h (3 dias cerrados), ROAS real Impultienda >= 2 y minimo 3 ventas, campana de pais (sin locale puesto). El umbral NO se baja a 1,8 aunque el criterio de GANADORA sea 1,8: Franco lo decidio asi (chat cerebro-04, 2026-12-09, "no, la dejes en 2 como esta"). No volver a proponerlo.
2. Idioma = el de la tienda, landing y anuncios (100 % igual). Codigo de Meta por `/search?type=adlocale` (verificados: japones 11 + 70, hungaro 30, portugues PT 31, rumano 32, griego 39).
3. Paises: pocos y relevantes, con comunidad real que usa el celular en ese idioma. Se mide con delivery_estimate + filtro de idioma (piso 20.000 personas). Se descarta la cifra que viene de gente que estudia el idioma (ej. japones en Corea, Taiwan, Indonesia). Se mide UNA vez por idioma y queda guardado en herramientas/ampliacion-idioma-paises.json.
4. Se saca SOLO el pais que se amplia. Otro idioma en el mismo pais no se pisa (ingles y frances en US conviven).
5. Una sola ampliacion por oferta e idioma (herramientas/ampliacion-idioma-hechas.json).
6. Tienda: la misma, con Markets para que cada pais vea su moneda; el precio original no se toca.
7. 15 USD/dia, cuenta ESCALA Winners act_<CUENTA_META> (S/O: ESCALA GLOBAL S/O; Franco 2026-12-18), programada para el dia siguiente; despues sigue las mismas reglas de apagar y escalar que cualquier campana (luca_bot).
8. Las campanas "Idioma ..." no se vuelven a ampliar.

## Quien lo hace
- luca_bot.py (01:00) detecta con ampliacion_idioma.py y deja la orden en logs/ampliacion-idioma-pendiente.json (aviso "AMPLIAR IDIOMA" en su reporte y Telegram).
- Tarea Cerebro-Ampliacion-Idioma (01:45, ampliacion-idioma.ps1) corre el agente que arma, publica, verifica, arregla Markets y anota en el diario.

## Primeras ampliaciones (2026-11-27, Sabiduria Oculta)
- Rumano <ID> (14 paises, del 27/11).
- Japones <ID>: US CA AU GB SG TH DE FR. Hungaro <ID>: RO SK RS UA DE AT GB US CH NL. Griego <ID>: CY DE US GB AU CA AL NL BE SE. Las 3 con 15 USD y arranque 28/11.
- Portugal no se amplio: ya iba segmentada por idioma (portugues PT en 5 continentes).
- Ver tambien [[ingenieria-inversa-ampliacion-de-idioma-2026-11-27]] (razonamiento y errores de la primera vez).

- 2026-11-29: Idioma Portugues BR (S/O) creada por orden directa de Franco junto con el clon BR, sin esperar los 3 dias; locale 16 = pt-BR (31 = PT-PT); country_groups de todos los continentes excluyendo BR, y TW+SG (Meta pide declaracion regional si quedan).
