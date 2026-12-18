PROPUESTA 2026-11-17 | accion: ADD (grep INDEX y checklist: sin leccion de verificacion de identidad/KYB de pasarela; la 2026-10-23 "no decir publicado sin verificar" es afin pero no cubre esto)

Senal: verificacion de una pasarela/plataforma (Whop, Stripe, Meta, etc.) rechazada y reenviada; estado "En revision" declarado como resuelto.

Causa raiz (1 frase): se reenvio el formulario sin comparar los campos del perfil contra los documentos ni leer el mail de rechazo; el error real era lugar de constitucion (FL en vez de New Mexico) y propiedad (25% en vez de 100%).

## Leccion (archivo: 04-lecciones/2026-11-17-verificacion-rechazada-comparar-todos-los-campos.md)
---
type: leccion
created: 2026-11-17
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "Franco, correccion 2026-11-17"
---
# Verificacion rechazada: comparar todos los campos antes de reenviar
## Punto clave
Reenviar un formulario no resuelve nada; "En revision" no es "verificado". Ante un rechazo, el mail dice cual campo no coincide: hay que leerlo y cotejar TODOS los campos del perfil (estado de constitucion, % de propiedad, direccion, nombre) contra los documentos legales.
Caso (ejemplo): Whop de la LLC tenia estado FL en lugar de New Mexico y propiedad 25% en lugar de 100%; mail: "nombre no coincide con registro". El chat de soporte de Whop (whop.com/support) es una IA que puede editar el perfil; pedirle ahi la correccion. Resultado verificado por artefacto: panel Verificaciones "No se requiere ninguna accion / En revision".
Accion: 1) leer el mail de rechazo; 2) cotejar cada campo con los documentos; 3) corregir via soporte si no se puede en el panel; 4) decir "reenviado, en revision" (no "resuelto") hasta ver estado Verificado; 5) nunca cerrar como "bloqueado": seguir por otra via.

## Linea de INDEX (area productos-digitales)
- **Estas por reenviar o dar por resuelta una verificacion de pasarela/plataforma (KYC/KYB)** -> lee el mail de rechazo y compara TODOS los campos del perfil (estado, %, direccion, nombre) con los documentos; el soporte con IA puede editar el perfil; "En revision" no es resuelto. [[2026-11-17-verificacion-rechazada-comparar-todos-los-campos]]

## Linea de checklist (<=220 car.)
2026-11-17 | cobros / quien-cobra | Verificacion rechazada: leer mail de rechazo y cotejar TODOS los campos del perfil con los documentos; "En revision" no es resuelto. [[2026-11-17-verificacion-rechazada-comparar-todos-los-campos]]

## Registro de recurrencia
Causa afin a "verificar por artefacto" (2026-10-23, 2026-11-12): 3er caso de dar por hecho sin ver el estado final. Segun 3 strikes: no agente nuevo; el checklist de arriba va dentro de skill quien-cobra / cobro-por-mercado. Parche sugerido: skill cobro-por-mercado, al final de la seccion de verificacion, agregar la linea de checklist.

## Registro de pruebas Meta
No aplica.
