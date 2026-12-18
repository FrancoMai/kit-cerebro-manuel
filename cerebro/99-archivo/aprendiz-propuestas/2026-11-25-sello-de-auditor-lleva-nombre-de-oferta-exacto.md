PROPUESTA 2026-11-25. Accion: ADD (match parcial con 2026-11-21-sello-por-archivo-no-por-carpeta y 2026-11-17-lo-que-no-puede-depender-de-la-memoria; esta es 2da vez, SE + FI = recurrencia 2; a la 3ra, parche al hook).

Senal: chequeo-lanzamiento.py da NO LISTO con muchas fallas aunque el auditor dio APROBAR; en _staging/_gates existe aprobado-<agente>--auditor.json en vez de ...--oferta-<nombre>.json.
Causa raiz: el hook deduce la oferta del texto del prompt; "auditoria-clon.md" o la palabra "auditor/auditoria" se lee como nombre de oferta.

---
type: leccion
created: 2026-11-25
tags: [cerebro-ia, meta-ads]
status: activa
moc: moc-cerebro-ia
---
# El sello de un auditor sale con la oferta equivocada si el prompt es ambiguo

## Punto clave
El hook toma el nombre de la oferta del prompt del auditor. Si el prompt dice "auditoria" o nombra un archivo auditoria-*.md, sella como oferta="auditor" y el chequeo de lanzamiento falla pese a APROBAR.

## Accion
1. Al lanzar cualquier auditor (clon-auditor, meta-auditor, otros) nombrar la oferta como `oferta-<nombre>` exacta, una vez, al inicio del prompt; evitar "auditoria/auditor" pegado a rutas.
2. Al volver el agente: verificar que exista `_staging/_gates/aprobado-<agente>--oferta-<nombre>.json`. Si no, no escribir el sello a mano: relanzar con el prompt corregido (o, solo si el veredicto real es APROBAR, copiarlo con el nombre correcto y anotarlo en el diario).
3. meta-auditor post-activacion: correrlo despues del primer ciclo de meta-vigia (anuncios IN_PROCESS justo tras publicar dan CORREGIR falso).

## INDEX (linea)
- [cerebro-ia] Estas por lanzar un auditor y luego chequeo-lanzamiento -> prompt con `oferta-<nombre>` exacta, sin "auditoria" cerca; verifica el archivo en _gates; meta-auditor post-activacion tras meta-vigia. [[2026-11-25-sello-de-auditor-lleva-nombre-de-oferta-exacto]]

## Checklist (<=220)
2026-11-25 orquestador/auditores: nombrar la oferta como oferta-<nombre> exacta en el prompt, verificar el sello en _gates tras el agente y correr meta-auditor post-activacion despues del primer ciclo de meta-vigia.

## Parche
skill clonar-oferta, paso de auditoria: agregar "prompt del clon-auditor y meta-auditor empieza con 'oferta-<nombre>'; tras APROBAR verificar _gates/aprobado-*--oferta-<nombre>.json". Y paso meta-vigia: "meta-auditor post-activacion recien tras el primer ciclo de 15 min".
