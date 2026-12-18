# Propuesta aprendiz 2026-11-23: subagentes sin conector -> claude -p con allowedTools

Accion: UPDATE (skill clonar-oferta, seccion "Trampas medidas") + ADD leccion. Recurrencia: 3+ strikes (clon IN: traductor sin Impultienda; clon HU: sin Stripe; clon CZ: meta-armador/general-purpose sin Facebook Ads y clon-auditor sin Impultienda) -> checklist en la skill, no agente nuevo.

Senal: subagente devuelve 0 anuncios creados, "SIN VERIFICAR", o meta_ads.py da error 100/1885183 al crear anuncios.
Causa raiz: los subagentes (Task) no heredan los conectores MCP del chat, y se les delega trabajo que solo se hace por conector.

## Leccion propuesta: 04-lecciones/2026-11-23-subagente-sin-conector-usar-claude-p.md
---
type: leccion
created: 2026-11-23
tags: [cerebro-ia, meta-ads]
status: activa
moc: moc-cerebro-ia
---
# Subagente sin conector: lanzar con claude -p y allowedTools
## Punto clave
Los subagentes no traen los conectores (Facebook Ads, Impultienda, Stripe). Todo paso que necesita conector se corre desde Bash con `claude -p "<prompt>" --allowedTools "mcp__claude_ai_Facebook_Ads,ToolSearch"` (o el conector que toque), con rutas ABSOLUTAS de entrada y salida (cd en background cambia el cwd). La app propia meta_ads.py en modo desarrollo NO crea anuncios (error 100/1885183): no es via.
## Accion
Antes de delegar: listar que conector necesita el paso; si lo necesita, claude -p con allowedTools, nunca Task. Ejemplo: clon CZ 2026-11-23, 0 anuncios creados por meta-armador.
Correccion de Franco en el mismo clon: un clon se lanza aunque falte el libro principal traducido; el entregable queda vacio y se carga despues.

## Linea INDEX (area cerebro-ia)
- **Subagente devuelve 0 creados / "SIN VERIFICAR" / meta_ads.py error 1885183** → [[2026-11-23-subagente-sin-conector-usar-claude-p]]: paso con conector = claude -p --allowedTools y rutas absolutas, no Task.

## Linea checklist (<=220)
- 2026-11-23 | clonar-oferta, lanzar-oferta | Paso que usa conector (Meta, Impultienda, Stripe): claude -p --allowedTools + rutas absolutas, no Task. [[2026-11-23-subagente-sin-conector-usar-claude-p]]

## Parche exacto: .claude/skills/clonar-oferta/SKILL.md, nueva seccion antes de "## Criterio de terminado" (linea ~73)
## Trampas medidas (clon CZ 2026-11-23: 0 anuncios por subagentes sin conector)
- **Subagentes sin conector:** subagentes no traen Facebook Ads ni Impultienda; usar `claude -p ... --allowedTools "mcp__claude_ai_Facebook_Ads,ToolSearch"` desde Bash, rutas absolutas de salida.
- **meta_ads.py (app en desarrollo) no crea anuncios** (error 100/1885183): no reintentar por ahi.
- **Libro principal sin traducir no frena el clon (Franco):** se lanza con el entregable vacio y el libro se carga al dia siguiente.
- **Miniatura del video:** nunca el thumbnail de 160 px que da Meta; extraer el cuadro a 0.1 s (portada del libro) a ancho completo y subirlo como imagen, desde el primer armado (meta-auditor lo marco en el clon CZ).
- **start_time del conjunto:** fijarlo bien al crear; una vez pasado no se edita (error 1487057).
- Checklist (meta-armador): "Miniatura = cuadro 0.1 s a ancho completo subido como imagen, nunca thumbnail 160 px; start_time correcto al crear (pasado no se edita, 1487057)."
