---
type: propuesta-aprendiz
created: 2026-12-04
accion: UPDATE (la regla "Borradores y apelaciones = 100% API" de SEGURIDAD META) + ADD leccion
recurrencia: 2da vez (apelacion RO 2026-11-28 tambien quedo en tarea lenta); no 3 strikes
---

# Propuesta: apelar un anuncio rechazado se hace AL MOMENTO por Claude in Chrome (Chrome, no Edge)

## Senal de deteccion
Anuncio DISAPPROVED y un agente escribe "la apelacion no se puede por API / queda para de dia", o Claude in Chrome responde "Blocked".

## Causa raiz
El molde dice "apelaciones = 100% API" pero la API no apela; y Claude in Chrome apuntaba al Browser 1 (Edge) en vez de Chrome (Browser 2), asi que el "Blocked" se leyo como imposible.

## Leccion (2026-12-04-meta-apelar-rechazo-por-claude-in-chrome-en-chrome.md)
```
---
type: leccion
created: 2026-12-04
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "Franco, sesion 2026-12-04 (clon S/O Estonia)"
---
# Apelar un rechazo de Meta: Claude in Chrome, en Chrome, al momento
## Punto clave
La API no apela. Rechazo = apelar en el momento por Claude in Chrome, eligiendo Chrome (no Edge: da "Blocked"). El motivo real se lee en el panel de ayuda, no en la API.
## Accion
1. Claude in Chrome: si dice Blocked, cambiar de navegador a Chrome y reintentar.
2. Administrador > anuncio rechazado > flecha junto a "Editar anuncio" > "Ir a Inicio de ayuda para empresas" > marcar todos > "Solicitar revision" > Enviar.
3. Anotar el motivo del panel (ej. Estonia: "Practicas discriminatorias"; la API decia "servicios financieros").
4. Programar vigia de apelacion (molde ~/herramientas/vigia-apelacion-ee.py) que se reprograma cada 10 h hasta respuesta, aviso por Telegram; si rechazan, rehacer solo (ej. tapar el autor del libro abajo) sin preguntar.
Ejemplo: clon Estonia, ads 1 y 5.
```

## Linea de INDEX (meta-ads)
- Anuncio rechazado y "no se puede apelar"/Blocked -> apelar YA por Claude in Chrome en Chrome (no Edge), motivo del panel de ayuda; vigia cada 10 h [[2026-12-04-meta-apelar-rechazo-por-claude-in-chrome-en-chrome]]

## Linea de checklist (meta-vigia y clonar-oferta) (<=220)
- 2026-12-04 meta-vigia: rechazo = apelar en el acto por Claude in Chrome en Chrome (Blocked = cambiar de Edge), leer motivo en el panel, vigia c/10 h y si rechazan rehacer solo [[2026-12-04-meta-apelar-rechazo-por-claude-in-chrome-en-chrome]]

## Moldes a cambiar
(`propagar-regla.py buscar apelacion`: 11 moldes)
1. CLAUDE.md:31 (SEGURIDAD META) y 02-notas/claude-md-detalle-2026-12-03.md:50: "Borradores y apelaciones = 100% API" -> "Borradores = 100% API; APELAR un rechazo = Claude in Chrome en Chrome (no Edge), al momento, nunca 'de dia' (Franco 2026-12-04)".
2. .claude/agents/{meta-vigia,meta-armador,meta-auditor,clon-auditor,clon-extractor}.md:8 y analista-anuncios.md:7: mismo reemplazo en la cita SEGURIDAD META.
3. .claude/agents/meta-vigia.md:25 (DISAPPROVED): agregar "si la causa no se arregla sola o es error de Meta: apelar por Claude in Chrome (pasos de la leccion), leer el motivo del panel, crear vigia de apelacion c/10 h con Telegram; rechazo final = rehacer solo".
4. .claude/skills/clonar-oferta/SKILL.md:73: "leer el motivo exacto en el editor del anuncio (Chrome de turnos ...)" -> "leer el motivo en Inicio de ayuda para empresas por Claude in Chrome (Chrome, nunca el de turnos: SEGURIDAD META) y apelar ahi mismo".
5. herramientas/vigia-apelacion-ee.py: generalizar (ad_ids, fecha y tarea por argumento) -> vigia-apelacion.py; vigia_apelacion_ro.py/ps1 (cada 3 h) quedan como historicos.
Patron viejo: `propagar-regla.py viejo apelacion-api "apelaciones = 100% API" "Borradores = 100% API; APELAR = Claude in Chrome en Chrome, al momento"`.

APRENDIZAJE: "no se puede" de una herramienta del navegador se verifica cambiando de navegador antes de posponer; la API no apela.
