# Propuesta aprendiz 2026-11-29: trabajador claude -p sin Headroom

Accion: ADD (grep headroom/claude.exe: sin match en INDEX, CLAUDE.md ni skills; INDEX L96 es otra causa: prompt por argumento). Recurrencia: 1ra vez.
UPDATE 2026-11-29 (correccion de Franco): "Yo lo que te dije es lo de headroom, no lo de PowerShell... si usas PowerShell no quiero que lo quites." Se saco la restriccion extra sobre PowerShell.

Senal 1: trabajador `claude -p` muere con "headroom no se reconoce" (o cualquier wrapper) al lanzarlo.
Senal 2: al aplicar una correccion de Franco, la regla nueva prohibe o restringe algo que el no nombro.
Causa raiz 1: el trabajador se lanzo por el nombre `claude`, redefinido como funcion de Headroom, wrapper no elegido por Franco.
Causa raiz 2: el orquestador amplio la correccion de Franco con una restriccion propia sobre una herramienta que si se usa.

## Leccion propuesta: 04-lecciones/2026-11-29-trabajador-claude-p-por-ruta-absoluta-sin-headroom.md
---
type: leccion
created: 2026-11-29
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-29"
---
# Trabajador claude -p: ruta absoluta, sin Headroom; corregir solo lo que Franco nombra
## Punto clave
Un trabajador `claude -p` se lanza con `~\.local\bin\claude.exe` por ruta absoluta. Headroom no se usa nunca. PowerShell se usa normal. Al aplicar una correccion de Franco se arregla EXACTO lo que nombro, sin sumar restricciones.
## Caso
El perfil de PowerShell tenia `function claude { headroom wrap claude @args }` y el trabajador fallo. Franco pidio sacar Headroom; el orquestador agrego ademas otra restriccion sobre PowerShell y Franco lo corrigio.
## Accion
Antes de lanzar: `Get-Command claude` debe dar claude.exe. Si hay wrapper Headroom, sacarlo del perfil (con copia). Al corregir: releer la frase de Franco y limitar el cambio a eso.

## Linea de INDEX (area cerebro-ia)
- [[2026-11-29-trabajador-claude-p-por-ruta-absoluta-sin-headroom]] — trabajador claude -p falla por wrapper Headroom: claude.exe por ruta absoluta, Headroom nunca, PowerShell normal; corregir solo lo nombrado.

## Lineas de checklist (<=220)
- 2026-11-29 | lanzar/modelar/clonar-oferta | Lanza todo trabajador con claude.exe por ruta absoluta; nunca Headroom; PowerShell se usa normal | [[2026-11-29-trabajador-claude-p-por-ruta-absoluta-sin-headroom]]
- 2026-11-29 | todo agente/orquestador | Al aplicar una correccion de Franco arregla exacto lo que nombro; no sumes restricciones sobre herramientas que si se usan | [[2026-11-29-trabajador-claude-p-por-ruta-absoluta-sin-headroom]]

## Parches a skills (ya aplicados por el orquestador; solo verificar)
- clonar-oferta, modelar-oferta, lanzar-oferta (parrafo CANDADO): "claude.exe por ruta absoluta; Headroom nunca; PowerShell si se usa normal".
- clonar-oferta L120 y L142: `~\.local\bin\claude.exe -p`.
