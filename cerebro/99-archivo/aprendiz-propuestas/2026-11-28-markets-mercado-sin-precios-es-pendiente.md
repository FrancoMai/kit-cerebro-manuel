# Propuesta aprendiz: mercado sin precios fijos = pendiente (ADD + parche)

Senal: Markets-Auto dice "0 cambios/sin cambios" y el auditor Markets da CORREGIR por mercado con 0 precios fijos (4 vueltas seguidas).
Causa raiz: el PASO 4 del prompt carga precios solo en mercados "CREADOS hoy" por el bot; un mercado creado por otro proceso (Ampliacion de idioma) cuenta como "ya existe" y se salta.

## Leccion propuesta (04-lecciones/2026-11-28-markets-mercado-sin-precios-fijos-es-pendiente.md)
---
type: leccion
created: 2026-11-28
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Mercado de Markets con 0 precios fijos es pendiente, lo haya creado quien sea
## Punto clave
Que el mercado exista no significa que este listo. Si tiene 0 precios fijos (o menos filas que productos), el bot lo trata como pendiente y carga los que faltan.
## Que paso
Ejemplo: 2 tiendas con mercados EUR/GBP/CHF creados por la Ampliacion de idioma a las 01:39; Markets-Auto los vio "existentes" y reporto 0 cambios; el auditor pidio corregir 4 veces.
## Accion
En cada tienda activa, por mercado: contar precios_fijos (impultienda_ver_markets) contra productos no-bono + bonos. Si falta alguno, cargarlo copiando el mercado principal con precio redondo local (precio_original = precio/0,25), sin pisar los que ya existen. "Sin cambios" solo con todos los mercados completos.

## Linea de INDEX (area productos-digitales)
- **Markets-Auto o cualquier chequeo de mercados dice "sin cambios" o "ya existe"** -> contá precios_fijos por mercado; 0 o incompleto = pendiente, cargá los faltantes con precio redondo local sin pisar los existentes. [[2026-11-28-markets-mercado-sin-precios-fijos-es-pendiente]]

## Linea de checklist (markets-auto / skill cobro-por-mercado)
- 2026-11-28 markets-auto: Trata como pendiente todo mercado con precios_fijos < productos; carga los faltantes redondos en moneda local sin pisar existentes. [[2026-11-28-markets-mercado-sin-precios-fijos-es-pendiente]]

## Parche exacto (herramientas/markets-auto.prompt.md, PASO 4, linea 23)
Reemplazar: "PASO 4. PRECIOS FIJOS (solo en mercados CREADOS hoy; en uno sumado ya existen precios: no se tocan)"
Por: "PASO 4. PRECIOS FIJOS (en TODO mercado de tienda activa con precios_fijos < productos no-bono + bonos, lo haya creado quien sea; solo se cargan los que faltan, nunca se pisa uno existente)"
Y en linea 37: "sin cambios" solo si todos los mercados tienen la cuenta completa.

Accion: ADD (leccion + checklist) + parche de prompt. Recurrencia: 1ra vez como causa (4 vueltas del auditor = mismo caso, no 3 strikes distintos).
