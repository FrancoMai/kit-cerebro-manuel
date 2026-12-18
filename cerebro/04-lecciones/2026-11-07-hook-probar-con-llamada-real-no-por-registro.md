---
type: leccion
created: 2026-11-07
tags: [cerebro-ia, meta-ads]
status: activa
recurrencias: 1
validada: 2026-11-07
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-07 (hook-armado-meta.py revisado)"
---

# Un hook no esta activo por estar registrado: probarlo con una llamada real

## Punto clave
hook-armado-meta.py filtraba el prefijo viejo Meta_ADS_MCP y nunca actuaba con el conector actual Meta_Ads_MCP. Probar un hook con una llamada falsa; no darlo por activo porque este registrado.

## Reflexion
- **Que paso:** el hook que frenaba anuncios sin la cadena UTM estaba registrado, pero no se disparaba con el conector vigente.
- **Por que paso:** el filtro usaba el nombre de un conector anterior y nadie lo probo.
- **Como evitar:** disparar el hook con la herramienta real (nombre actual del conector) y verificar que bloquea.
- **Senal de deteccion:** estas por dar un hook o bot por "activo" solo porque esta en settings o registrado → detente y prueba una llamada real.
