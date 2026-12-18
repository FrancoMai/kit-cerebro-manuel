# Propuesta aprendiz 2026-11-27: bot de Markets aplica el CORREGIR del auditor

Accion: ADD (leccion) + parche al bot y a la nota procedimiento-bot-markets-automatico. Recurrencia: 3 vueltas seguidas del mismo CORREGIR el mismo dia (no 3 causas distintas): checklist en el bot, no agente nuevo.

Senal de deteccion: markets-auditor-ultimo.md repite el mismo CORREGIR (mercado con 0 precios fijos) en 2+ vueltas seguidas.

Causa raiz: el bot solo corrige los mercados que el mismo creo y nadie lee la lista CORREGIR del auditor; los mercados creados a mano quedan sin precios fijos.

## Leccion propuesta (04-lecciones/2026-11-27-bot-markets-aplica-corregir-del-auditor.md)
---
type: leccion
created: 2026-11-27
tags: [productos-digitales]
status: aplicada-2026-12-02
moc: moc-productos-digitales
---
# El bot de Markets aplica lo que el auditor manda corregir
## Punto clave
Un mercado sin precios fijos cobra un precio convertido feo. El bot tiene que leer el CORREGIR del auditor y arreglar TODO mercado con 0 precios en tiendas con campana gastando, lo haya creado el o un chat.
Caso (ejemplo): tienda RO con 5 mercados hechos a mano (EUR, GBP, CAD, ILS, MDL) sin precios; el auditor lo marco 3 vueltas y el bot no lo toco.
## Accion
1. Bot: al arrancar, leer logs/markets-auditor-ultimo.md, tomar la lista CORREGIR y cargar precio redondo fijo (impultienda_precio_por_pais) en cada mercado con 0 precios, sin filtrar por creador.
2. Quien cree un mercado a mano carga los precios redondos en el mismo paso y lo verifica con impultienda_ver_markets.
3. Si el mismo CORREGIR sale 2 vueltas seguidas, el bot lo reporta como falla propia.

## Linea de INDEX
- **Creas un mercado de Markets o tocas su bot** -> mercado con 0 precios fijos en tienda con gasto se arregla ya (bot lee CORREGIR). [[2026-11-27-bot-markets-aplica-corregir-del-auditor]]

## Linea de checklist (agente/bot afectado: Cerebro-Markets-Auto)
- 2026-11-27 | Markets: carga precios redondos fijos en todo mercado con 0 precios de tienda con gasto, sin importar quien lo creo; lee el CORREGIR del auditor. [[2026-11-27-bot-markets-aplica-corregir-del-auditor]]

## Parche exacto (no aplicado)
- Bot Cerebro-Markets-Auto (herramientas, script del bot de Markets), inicio del ciclo: agregar paso "leer CORREGIR de logs/markets-auditor-ultimo.md -> precio_por_pais redondo en cada mercado con 0 precios"; quitar el filtro "solo mercados creados por el bot".
- 02-notas/procedimiento-bot-markets-automatico.md, seccion de pasos: agregar la regla 2 de la Accion (mercado a mano = precios en el mismo paso).
