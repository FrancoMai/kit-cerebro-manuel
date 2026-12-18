# Bot Cerebro-Markets-Auto (Franco, 2026-11-27). 02:15 y 14:00 AR (14:00 = excepcion pedida por Franco a la regla 72).
# Crea/suma mercados de moneda local en Impultienda para paises con senal en tiendas activas. Meta solo lectura.
# Lazo (Franco 2026-11-27): bot -> auditor -> si CORREGIR, bot corrige con la lista -> auditor. Maximo 3 vueltas.
# Pedidos: markets-auto.prompt.md y markets-auditor.prompt.md. Log: logs\markets-auto.log.
# Reportes: logs\markets-auto-ultimo.md (bot) y logs\markets-auditor-ultimo.md (auditor).
param([switch]$SoloAuditor)
$env:CEREBRO_FICHAS = 'pasarelas-cobro landing-tienda'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-markets-auto'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'
$base = '~'; $h = Join-Path $base 'herramientas'
$log = Join-Path $h 'logs\markets-auto.log'
$repAud = Join-Path $h 'logs\markets-auditor-ultimo.md'
$claude = Join-Path $base '.local\bin\claude.exe'
New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null
$hoy = (py -3 (Join-Path $h 'hoy.py')).Trim()
$promptBot = (Get-Content (Join-Path $h 'markets-auto.prompt.md') -Raw -Encoding UTF8).Replace('{{HOY}}', $hoy)
$promptAud = (Get-Content (Join-Path $h 'markets-auditor.prompt.md') -Raw -Encoding UTF8).Replace('{{HOY}}', $hoy)

$lectura = @(
 'mcp__claude_ai_Facebook_Ads__ads_get_ad_entities','mcp__claude_ai_Facebook_Ads__ads_get_ad_accounts','mcp__claude_ai_Facebook_Ads__ads_get_field_context',
 'mcp__claude_ai_Impultienda__impultienda_listar_tiendas','mcp__claude_ai_Impultienda__impultienda_listar_ventas',
 'mcp__claude_ai_Impultienda__impultienda_carritos_abandonados','mcp__claude_ai_Impultienda__impultienda_estadisticas',
 'mcp__claude_ai_Impultienda__impultienda_ver_pago','mcp__claude_ai_Impultienda__impultienda_ver_markets',
 'mcp__claude_ai_Impultienda__impultienda_listar_productos','mcp__claude_ai_Impultienda__impultienda_ver_postcompra',
 'mcp__claude_ai_Impultienda__impultienda_ver_landing','mcp__claude_ai_Impultienda__impultienda_leer_html',
 'mcp__claude_ai_Impultienda__impultienda_estado_pasarela','mcp__claude_ai_Impultienda__impultienda_faq',
 'mcp__firecrawl__firecrawl_scrape','Read','Grep','Bash(py -3:*)'
)
$escritura = @(
 'mcp__claude_ai_Impultienda__impultienda_asignar_paises','mcp__claude_ai_Impultienda__impultienda_configurar_mercado',
 'mcp__claude_ai_Impultienda__impultienda_precio_por_pais','mcp__claude_ai_Impultienda__impultienda_guardar_html',
 'Write','Edit'
)
$toolsBot = ($lectura + $escritura) -join ','
# Auditor: solo lectura + Write (solo para su reporte y la foto, lo dice su pedido)
$toolsAud = ($lectura + @('Write')) -join ','

Set-Location (Join-Path $base 'cerebro')
"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') inicio markets-auto ($hoy)" | Out-File $log -Append -Encoding utf8

$fallas = ''
$veredicto = 'CORREGIR'
for ($v = 1; $v -le 2; $v++) {
  # Vuelta 1 con -SoloAuditor: no corre el bot (el bot ya corrio hoy), arranca auditando.
  if (-not ($SoloAuditor -and $v -eq 1)) {
    if ($v -eq 1) { $p = $promptBot }
    else { $p = $promptBot + "`n`nCORRECCIONES PEDIDAS POR EL AUDITOR (vuelta $v):`n" + $fallas }
    "--- vuelta $v bot $(Get-Date -Format 'HH:mm')" | Out-File $log -Append -Encoding utf8
    $tmpP = '~/herramientas/logs/prompt-markets-bot.md'; [IO.File]::WriteAllText($tmpP, $p, (New-Object Text.UTF8Encoding $false))
    $corto = "Ejecucion desatendida de una tarea programada. Lee el archivo $tmpP y cumpli TODAS sus instrucciones al pie de la letra. Nadie va a responder preguntas: no preguntes, decide y actua segun ese archivo."
    & $claude -p $corto --model claude-sonnet-5-5 --allowedTools $toolsBot --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8
  }

  "--- vuelta $v auditor $(Get-Date -Format 'HH:mm')" | Out-File $log -Append -Encoding utf8
  $pa = $promptAud.Replace('{{VUELTA}}', "$v")
  $tmpP = '~/herramientas/logs/prompt-markets-auditor.md'; [IO.File]::WriteAllText($tmpP, $pa, (New-Object Text.UTF8Encoding $false))
  $corto = "Ejecucion desatendida de una tarea programada. Lee el archivo $tmpP y cumpli TODAS sus instrucciones al pie de la letra. Nadie va a responder preguntas: no preguntes, decide y actua segun ese archivo."
  & $claude -p $corto --model claude-sonnet-5-5 --allowedTools $toolsAud --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8

  $rep = ''
  if (Test-Path $repAud) { $rep = Get-Content $repAud -Raw -Encoding UTF8 }
  if ($rep -match 'VEREDICTO:\s*APROBAR') { $veredicto = 'APROBAR'; "--- vuelta ${v}: APROBAR" | Out-File $log -Append -Encoding utf8; break }
  $veredicto = 'CORREGIR'
  $i = $rep.IndexOf('LISTA PARA EL BOT')
  if ($i -ge 0) { $fallas = $rep.Substring($i) } else { $fallas = $rep }
  "--- vuelta ${v}: CORREGIR" | Out-File $log -Append -Encoding utf8
}

if ($veredicto -ne 'APROBAR') {
  $hhmm = ((py -3 (Join-Path $h 'hoy.py') --hora).Trim() -split ' ')[-1]
  $resumen = (($fallas -split "`r?`n") | Where-Object { $_ -match '\S' } | Where-Object { $_ -match '^\s*-' } | Select-Object -First 5) -join ' / '
  $diario = Join-Path $base "cerebro\01-diario\$hoy.md"
  "- $hhmm Markets-Auditor: sigue en CORREGIR tras 3 vueltas. Falta: $resumen (detalle en herramientas\logs\markets-auditor-ultimo.md)" | Out-File $diario -Append -Encoding utf8
}
"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') fin lazo: $veredicto" | Out-File $log -Append -Encoding utf8
