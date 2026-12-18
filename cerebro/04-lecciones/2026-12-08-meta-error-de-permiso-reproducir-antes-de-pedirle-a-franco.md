---
type: leccion
created: 2026-12-08
tags: [meta-ads]
source: "yo, sesion 2026-12-08 (Franco corrigio: Claude 2.0 ya tenia acceso total)"
status: activa
recurrencias: 1
moc: moc-meta-ads
---

# Error de permiso en Meta: reproducirlo en vivo antes de pedirle algo a Franco

## Punto clave
Un error de "permiso" de Graph (1487194, #10) no prueba que falte un permiso. Antes de pedirle a Franco que asigne algo, mirar en vivo las tareas del usuario del sistema (/me/accounts tasks) y repetir la llamada. Si sale, el error fue transitorio y se reintenta solo.

## Que paso
El 07/12 a las 02:50 arreglar-mejoras-ia.py dio [200/1487194] y #10 pages_read_engagement al leer el post. Se diagnostico "a Claude 2.0 le falta la pagina Good Living Today" y se le pidio a Franco por Telegram. Franco lo verifico: ya tenia control total. El 08/12 /me/accounts mostro MANAGE+ADVERTISE+CREATE_CONTENT y crear el creativo con el mismo payload funciono.

## Por que paso
Se tomo el texto del error como causa sin reproducirlo, y una sesion desatendida no reintento.

## Como evitar
1. `GET /me/accounts?fields=tasks` con META_TOKEN: si la pagina esta con ADVERTISE/CREATE_CONTENT, el permiso NO falta.
2. Repetir la llamada que fallo (crear un creativo de prueba y borrarlo).
3. Si sale, reintentar o programar el arreglo (en campana viva, 00:00 AR, regla 65). Solo si falla con las tareas faltantes, pedirle a Franco UN paso.

## Senal de deteccion
Estas por pedirle a Franco un permiso porque Meta dio "Permissions error" o #10 -> detente: lee las tasks de la pagina y reproduce la llamada.
