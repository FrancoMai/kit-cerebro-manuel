# Ejecutor BIDCAP (Franco, 2026-11-28). Corre dentro de Cerebro-Ampliacion-Idioma 01:45 AR, despues del bot Luca (01:00),

# que deja la orden en logs\bidcap-pendiente.json. Un agente claude -p la arma por el conector de Meta.

$env:CEREBRO_FICHAS = 'bot-escala anuncios-meta'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-bidcap-ejecutor'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'

$base = '~'; $h = Join-Path $base 'herramientas'

$log = Join-Path $h 'logs\bidcap-ejecutor.log'

$pend = Join-Path $h 'logs\bidcap-pendiente.json'

$claude = Join-Path $base '.local\bin\claude.exe'

$hoy = (py -3 (Join-Path $h 'hoy.py')).Trim()

"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') inicio ($hoy)" | Out-File $log -Append -Encoding utf8

if (-not (Test-Path $pend)) { "sin pendientes" | Out-File $log -Append -Encoding utf8; exit 0 }

$txt = (Get-Content $pend -Raw -Encoding UTF8).Trim()

if ($txt -eq '[]' -or $txt -eq '') { "sin pendientes" | Out-File $log -Append -Encoding utf8; exit 0 }

$p = (Get-Content (Join-Path $h 'bidcap-ejecutor.prompt.md') -Raw -Encoding UTF8).Replace('{{HOY}}', $hoy)

$tools = @(

 'mcp__claude_ai_Facebook_Ads__ads_get_ad_entities','mcp__claude_ai_Facebook_Ads__ads_get_ad_accounts','mcp__claude_ai_Facebook_Ads__ads_get_field_context',

 'mcp__claude_ai_Facebook_Ads__ads_duplicate_entity','mcp__claude_ai_Facebook_Ads__ads_update_entity','mcp__claude_ai_Facebook_Ads__ads_activate_entity',

 'Read','Grep','Write','Edit','Bash(py -3:*)'

) -join ','

Set-Location (Join-Path $base 'cerebro')

$tmpP = '~/herramientas/logs/prompt-bidcap-ejecutor.md'; [IO.File]::WriteAllText($tmpP, $p, (New-Object Text.UTF8Encoding $false))

$corto = "Ejecucion desatendida de una tarea programada. Lee el archivo $tmpP y cumpli TODAS sus instrucciones al pie de la letra. Nadie va a responder preguntas: no preguntes, decide y actua segun ese archivo."

& $claude -p $corto --model claude-sonnet-5-5 --allowedTools $tools --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8

"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') fin" | Out-File $log -Append -Encoding utf8

