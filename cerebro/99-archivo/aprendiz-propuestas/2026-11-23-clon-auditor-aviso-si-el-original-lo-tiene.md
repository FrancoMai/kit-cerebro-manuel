---
type: propuesta-aprendiz
created: 2026-11-23
tags:
  - productos-digitales
  - cerebro-ia
status: propuesta
moc: moc-productos-digitales
source: "sesion 2026-11-23, correccion de Franco (evidencia: _staging/oferta-sabiduria-oculta-cz/auditoria-clon.md, VUELTA 3)"
---

# Clon: si el original ya tiene la pieza, es AVISO y no CORREGIR

Senal: clon-auditor marca CORREGIR a clon-tienda por una pieza (texto, aviso, frase bajo el boton de pagar) y el original vivo tambien la muestra.

Causa raiz: se audito el clon sin verificar el original en vivo con la misma pieza, mismo pais de vista y mismo proxy.

## Punto clave
- Antes de marcar CORREGIR por una pieza del clon, verificar en vivo el original con la misma pieza (mismo pais y proxy).
- Si el original la tiene, es AVISO a Franco en una linea, no falla del clon.
- El original manda: el clon es identico salvo idioma, precio local y dominio.

## Accion
- ADD en .claude/agents/clon-auditor.md, linea 27 (item 9, Compliance): "Antes de CORREGIR una pieza, verifica en vivo el original con la misma pieza, mismo pais y proxy. Si el original la tiene: AVISO a Franco, no CORREGIR."
- Caso de referencia: texto legal de Whop bajo el boton de pagar, presente en el checkout vivo del original; se dejo como aviso.

## Linea de INDEX (propuesta)
- [productos-digitales] Vas a marcar CORREGIR un clon por una pieza -> verifica el original en vivo (mismo pais y proxy); si lo tiene, es AVISO, no falla. [[2026-11-23-clon-auditor-aviso-si-el-original-lo-tiene]]

## Checklist aprendido (linea propuesta)
- [2026-11-23] [clon-auditor] Antes de CORREGIR una pieza del clon, verificar el original en vivo (mismo pais y proxy); si lo tiene, es AVISO a Franco. [[2026-11-23-clon-auditor-aviso-si-el-original-lo-tiene]]

## Accion y recurrencia
- Accion: ADD (la regla mas cercana, "el original manda", no cubre la verificacion en vivo).
- Recurrencia: primera vez. Sin 3 strikes.
- Regla general: no nombra oferta; vale para todas.
