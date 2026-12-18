# Cerebro-Ampliacion-Idioma (Franco, 2026-11-27). 01:45 AR, despues del bot Luca (01:00), que deja la orden en

# logs\ampliacion-idioma-pendiente.json. Si hay pendientes, un agente claude -p arma la campana "Idioma X".

$env:CEREBRO_FICHAS = 'clonar anuncios-meta bot-escala'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-ampliacion-idioma'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'

$base = '~'; $h = Join-Path $base 'herramientas'

$log = Join-Path $h 'logs\ampliacion-idioma.log'

$pend = Join-Path $h 'logs\ampliacion-idioma-pendiente.json'

$claude = Join-Path $base '.local\bin\claude.exe'

$hoy = (py -3 (Join-Path $h 'hoy.py')).Trim()

"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') inicio ($hoy)" | Out-File $log -Append -Encoding utf8

# BIDCAP primero (Franco 2026-11-28): la arma el conector, nunca el bot por API.

& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $h 'bidcap-ejecutor.ps1')

if (-not (Test-Path $pend)) { py -3 (Join-Path $h 'ampliacion_idioma.py') detectar | Out-File $log -Append -Encoding utf8 }

$txt = (Get-Content $pend -Raw -Encoding UTF8).Trim()

if ($txt -eq '[]' -or $txt -eq '') { "sin pendientes" | Out-File $log -Append -Encoding utf8; exit 0 }

$p = (Get-Content (Join-Path $h 'ampliacion-idioma.prompt.md') -Raw -Encoding UTF8).Replace('{{HOY}}', $hoy)

$tools = @(

 'mcp__claude_ai_Facebook_Ads__ads_get_ad_entities','mcp__claude_ai_Facebook_Ads__ads_get_ad_accounts','mcp__claude_ai_Facebook_Ads__ads_get_field_context',

 'mcp__claude_ai_Facebook_Ads__ads_duplicate_entity','mcp__claude_ai_Facebook_Ads__ads_update_entity','mcp__claude_ai_Facebook_Ads__ads_activate_entity',

 'mcp__claude_ai_Impultienda__impultienda_listar_tiendas','mcp__claude_ai_Impultienda__impultienda_ver_markets','mcp__claude_ai_Impultienda__impultienda_activar_markets',

 'mcp__claude_ai_Impultienda__impultienda_configurar_mercado','mcp__claude_ai_Impultienda__impultienda_asignar_paises',

 'mcp__claude_ai_Impultienda__impultienda_ver_landing','mcp__claude_ai_Impultienda__impultienda_leer_html','mcp__claude_ai_Impultienda__impultienda_guardar_html',

 'mcp__firecrawl__firecrawl_scrape','Read','Grep','Write','Edit','Bash(py -3:*)'

) -join ','

Set-Location (Join-Path $base 'cerebro')

$tmpP = '~/herramientas/logs/prompt-ampliacion-idioma.md'; [IO.File]::WriteAllText($tmpP, $p, (New-Object Text.UTF8Encoding $false))

$corto = "Ejecucion desatendida de una tarea programada. Lee el archivo $tmpP y cumpli TODAS sus instrucciones al pie de la letra. Nadie va a responder preguntas: no preguntes, decide y actua segun ese archivo."

& $claude -p $corto --model claude-opus-5-5 --allowedTools $tools --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8

"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') fin" | Out-File $log -Append -Encoding utf8

