---
type: nota
created: 2026-12-14
tags: [meta-ads, ofertas, cerebro-ia]
status: activa
moc: pendiente
source: "yo, sesion 2026-12-14 (chat ampliacion S/O)"
---
# Ingenieria inversa: ampliacion de Sabiduria Oculta a 30 paises (12-15/12)

## Punto clave
30 paises nuevos de S/O lanzados en 2 tandas (15 el 13-14/12, 15 el 15/12), 30/30 campanas ACTIVE con 3/3 anuncios ACTIVE verificado por Graph el 14/12 23:10. Lo que mas costo: listar paises por opinion, pedidos que permitian dejar paises afuera y conectores que no cargaron en un trabajador. Receta abajo.

## Razonamiento que funciono
1. Ranking por DATO, no opinion: gasto/ventas/ROAS por pais de las 3 cuentas (so_out.txt) -> restar lanzados -> ordenar por ROAS de vecinos/idioma -> marcar tienda reusable (mismo idioma = solo Markets + campana). Eso ahorro crear ~25 tiendas.
2. Agrupar trabajadores por TIENDA compartida (no por pais): 1 trabajador por tienda evita pisarse en Markets; 6 trabajadores la 1a tanda, 2 la 2a.
3. Reusar tienda: mercado nuevo en Markets con moneda local; si Impultienda no tiene la moneda, USD (RE MQ GP GF YT, KW OM BH JO TN LB IQ).
(historico, regla de cuentas reemplazada el 2026-12-18) 4. Tope 10 por cuenta via cuenta-del-dia.py: lo que pasa de 10 va a CP CEREBRO 2 (AO MZ CV AU).
5. Verificacion final propia por Graph (1 script, todas las campanas "Sabiduria" de las 2 cuentas): 1 llamada en vez de leer 8 estado.md.

## Errores y su arreglo
| Error | Costo | Arreglo ya puesto |
|---|---|---|
| Lista de paises de memoria, descartando por "pagan poco" | 1 vuelta extra con Franco | regla SUGERIR ESCALA (solo nunca usados) + dato de 3 cuentas |
| Pedido decia "si no cobra, NO lanzarlo y seguir" + yo prometi "te paso cuales quedaron afuera" | reproche de Franco, edicion de 2 pedidos | compuerta en lanzar-trabajador.ps1 (frena el pedido) + leccion nunca-a-medias punto 5 |
| Trabajador arabe arranco sin conectores y quedo en ESPERA | ~1 h perdida | retomar con mensaje: ToolSearch; si no, manos.py + meta_ads.py Graph |
| Meta code 17 (enfriamiento) en la 1a tanda | demoras | los trabajadores esperan y reintentan solos (regla 75) |
| Chat gerente a 210k tokens | costo | monitoreo por estado.md con grep, no leyendo archivos enteros |

## Para la proxima (velocidad y tokens)
- El pedido de trabajador se escribe con una plantilla unica (la de ingles-mas/arabe-golfo) que ya trae: inicio 00:00 AR, cuenta-del-dia, Markets en moneda local o USD, cobro-por-mercado, ningun pais afuera, auditores, vigia, VEREDICTO-FINAL.
- Al pedir "como vas": 1 grep de VEREDICTO/ESPERA en estado.md de todas las carpetas + 1 script Graph. Nada mas.
- Gerente no lee resultados de herramientas largos: tail/grep siempre.

## Pendiente real (no bloquea, con dueno)
- Precio con IP real de cada pais: Firecrawl sale por EE.UU.; queda a la revision diaria (checkout real en Chrome de trabajo, regla 70).
- Borradores en el Administrador: Graph no los ve; conteo de dia.
- Revisar resultados: bot Luca 01:00 decide por regla 45; tanda 15/12 se mira desde el 17/12.
