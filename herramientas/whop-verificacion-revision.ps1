# DESACTIVADO (tarea apagada en el Programador; auditoria 2026-12-02). Si se reactiva: pasar el texto por archivo, ver reglas-descartadas.py prompt-por-argumento.

$env:CEREBRO_FICHAS = 'pasarelas-cobro'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-whop-verificacion-revision'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$base='~'; $log=Join-Path $base 'herramientas\logs\whop-verificacion-revision.log'

New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null

$prompt=Get-Content (Join-Path $base 'herramientas\whop-verificacion-revision.prompt.md') -Raw -Encoding UTF8

Set-Location (Join-Path $base 'cerebro')

"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') inicio" | Out-File $log -Append -Encoding utf8

& (Join-Path $base '.local\bin\claude.exe') -p $prompt --model sonnet --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8

"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') fin" | Out-File $log -Append -Encoding utf8

