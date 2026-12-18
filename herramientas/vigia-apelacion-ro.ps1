# DESACTIVADO (tarea apagada en el Programador; auditoria 2026-12-02). Si se reactiva: pasar el texto por archivo, ver reglas-descartadas.py prompt-por-argumento.
# Cerebro-Vigia-Apelacion-RO (Franco, 2026-11-28): cada 3 h hasta que se resuelva la apelacion de PS - ads 5 RO.
$env:CEREBRO_FICHAS = 'anuncios-meta'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-vigia-apelacion-ro'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'
$base='~'; $h=Join-Path $base 'herramientas'; $log=Join-Path $h 'logs\vigia-apelacion-ro.log'
$claude=Join-Path $base '.local\bin\claude.exe'
$r=(py -3 (Join-Path $h 'vigia_apelacion_ro.py') | Select-Object -Last 1).Trim()
"$(Get-Date -Format 'yyyy-MM-dd HH:mm') $r" | Out-File $log -Append -Encoding utf8
if ($r -eq 'APROBADO') {
  py -3 (Join-Path $h 'telegram.py') "Rumania S/O: Meta APROBO la apelacion de 'PS - ads 5 RO'. Vuelve a correr. Vigia apagado."
  $p="Tarea automatica. Meta aprobo la apelacion del anuncio 'PS - ads 5 RO' (id <ID>, camp Romania S/O, cuenta francia; rechazo por 'figura publica o marca', apelado 2026-11-28). Verificalo con ads_get_ad_entities. Agrega UNA linea al diario de hoy (fecha con py -3 ~/herramientas/hoy.py) y una fila en 02-notas/registro-pruebas-meta-ads.md: apelacion aprobada sin tocar el video. No toques nada en Meta."
  Set-Location (Join-Path $base 'cerebro')
  & $claude -p $p --model claude-sonnet-5-5 --allowedTools 'mcp__claude_ai_Facebook_Ads__ads_get_ad_entities,Read,Grep,Edit,Write,Bash(py -3:*)' --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8
  schtasks /Change /TN 'Cerebro-Vigia-Apelacion-RO' /DISABLE | Out-Null; exit 0 }
if ($r -eq 'RECHAZADO') {
  py -3 (Join-Path $h 'telegram.py') "Rumania S/O: Meta RECHAZO otra vez 'PS - ads 5 RO'. Arranco solo: difumino el nombre del autor en video y portada y subo el anuncio nuevo."
  $p=Get-Content (Join-Path $h 'vigia-apelacion-ro.prompt.md') -Raw -Encoding UTF8
  Set-Location (Join-Path $base 'cerebro')
  & $claude -p $p --model claude-sonnet-5-5 --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8
  schtasks /Change /TN 'Cerebro-Vigia-Apelacion-RO' /DISABLE | Out-Null; exit 0 }
