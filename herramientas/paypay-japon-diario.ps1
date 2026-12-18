# DESACTIVADO (tarea apagada en el Programador; auditoria 2026-12-02). Si se reactiva: pasar el texto por archivo, ver reglas-descartadas.py prompt-por-argumento.
# Tarea diaria: vigilar PayPay en Japon y pasar la tienda a Impul Pay cuando el checkout lo muestre (claude -p)
$env:CEREBRO_FICHAS = 'pasarelas-cobro'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-paypay-japon-diario'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'
$base = '~'
$log  = Join-Path $base 'herramientas\logs\paypay-japon-diario.log'
New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null
$prompt = Get-Content (Join-Path $base 'herramientas\paypay-japon-diario.prompt.md') -Raw -Encoding UTF8
Set-Location (Join-Path $base 'cerebro')
"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') inicio" | Out-File $log -Append -Encoding utf8
& (Join-Path $base '.local\bin\claude.exe') -p $prompt --model claude-sonnet-5-5 --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8
"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') fin" | Out-File $log -Append -Encoding utf8
