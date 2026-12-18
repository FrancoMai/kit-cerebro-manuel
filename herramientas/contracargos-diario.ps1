# Tarea diaria de contracargos: corre Claude sin pantalla con el prompt de contracargos-diario.prompt.md
$env:CEREBRO_FICHAS = 'atencion-clientes pasarelas-cobro'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-contracargos-diario'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'
$base = '~'
$log  = Join-Path $base 'herramientas\logs\contracargos-diario.log'
New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null
$prompt = Get-Content (Join-Path $base 'herramientas\contracargos-diario.prompt.md') -Raw -Encoding UTF8
Set-Location (Join-Path $base 'cerebro')
"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') inicio" | Out-File $log -Append -Encoding utf8
$tmpP = '~/herramientas/logs/prompt-contracargos-diario.md'; [IO.File]::WriteAllText($tmpP, $prompt, (New-Object Text.UTF8Encoding $false))
$corto = "Ejecucion desatendida de una tarea programada. Lee el archivo $tmpP y cumpli TODAS sus instrucciones al pie de la letra. Nadie va a responder preguntas: no preguntes, decide y actua segun ese archivo."
& (Join-Path $base '.local\bin\claude.exe') -p $corto --model claude-sonnet-5-5 --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8
"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') fin" | Out-File $log -Append -Encoding utf8
