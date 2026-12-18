# Propuesta: auditoria de tiendas/productos, primero filtrar las que venden

Accion: ADD (grep "auditoria", "sin archivo", "inactiv", "a/b" en INDEX: solo hay [[2026-11-23-ab-una-sola-variable]], no cubre esto). Recurrencia: 1ra vez, sin strike.

## Senal de deteccion
Estas por auditar o reportar faltantes/duplicados/errores en tiendas o productos de Impultienda (entregables, post-compra, bumps, landings).

## Causa raiz
Se reporto como urgente sin cruzar antes con ventas/campana activa, y se leyo como error lo que era intencional (A/B).

## Leccion propuesta (archivo 04-lecciones/2026-11-26-auditoria-tiendas-filtrar-activas-antes-de-reportar.md)
```
---
type: leccion
created: 2026-11-26
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Auditoria de tiendas: primero las que venden, despues el resto

## Punto clave
Una auditoria de tiendas/productos empieza filtrando por tiendas con ventas recientes o campana activa. Lo inactivo va aparte como "sin urgencia". Un hallazgo en una tienda que ya no vende no es urgente.

## Que paso
Se marcaron 40 productos "sin archivo" de 5 tiendas que ya no vendian. Franco aclaro que no importaban. Ademas se tomaron como error titulos repetidos con distinto precio en post-compra, que eran versiones A/B intencionales.

## Accion
1. Antes de listar hallazgos: impultienda_campanas_utm y luca_bot (o ventas recientes) para saber que tiendas venden o tienen campana activa. Reportar solo esas como urgentes; las inactivas, en un bloque aparte "sin urgencia".
2. Antes de reportar "duplicados" en post-compra: impultienda_ver_postcompra. Si dice "version B del test A/B", es intencional.
3. Limite del conector: estado_generacion solo da tiene_entregable (no abre el PDF) y "Descargar PDF" del panel no baja en el Chrome de trabajo. No prometer verificar el contenido del PDF por esa via; decir "no verificable" en una linea.
4. Reclamos de clientes nunca se escalan a Franco (ya en CLAUDE.md, regla de atencion).
```

## Linea de INDEX (<=220)
- [productos-digitales] Vas a auditar tiendas o productos de Impultienda -> primero filtrar tiendas con ventas/campana activa; inactivas aparte; duplicados de post-compra: mirar ver_postcompra (A/B). [[2026-11-26-auditoria-tiendas-filtrar-activas-antes-de-reportar]]

## Linea de checklist (<=220, sin oferta)
2026-11-26 | auditor | Audita primero tiendas con ventas o campana activa; inactivas aparte; repetidos en post-compra: ver_postcompra (A/B). [[2026-11-26-auditoria-tiendas-filtrar-activas-antes-de-reportar]]

## Parche a agente/skill
Sin agente definido para esta auditoria: si existe un agente o skill de auditoria de entregables, agregar en su paso 1 "filtrar por tiendas activas (campanas_utm/luca_bot)". No lo edito.
