# Tarea diaria de atencion a clientes (Gmail <mail-soporte>). Corre Claude sin pantalla con atencion-diaria.prompt.md
# Si ATENCION_DRY=1 no envia nada (solo redacta y audita). Log: herramientas\logs\atencion-diaria.log
$env:CEREBRO_FICHAS = 'atencion-clientes'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-atencion-diaria'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'
$base = '~'
$log  = Join-Path $base 'herramientas\logs\atencion-diaria.log'
New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null
$prompt = Get-Content (Join-Path $base 'herramientas\atencion-diaria.prompt.md') -Raw -Encoding UTF8
Set-Location (Join-Path $base 'cerebro')
"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') inicio (DRY=$env:ATENCION_DRY)" | Out-File $log -Append -Encoding utf8
$tmpP = '~/herramientas/logs/prompt-atencion-diaria.md'; [IO.File]::WriteAllText($tmpP, $prompt, (New-Object Text.UTF8Encoding $false))
$corto = "Ejecucion desatendida de una tarea programada. Lee el archivo $tmpP y cumpli TODAS sus instrucciones al pie de la letra. Nadie va a responder preguntas: no preguntes, decide y actua segun ese archivo."
& (Join-Path $base '.local\bin\claude.exe') -p $corto --model claude-sonnet-5-5 --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8
$rep = '~\cerebro\_staging\atencion-diaria\' + (Get-Date -Format 'yyyy-MM-dd') + '.md'
if (-not (Test-Path $rep) -or ((Get-Item $rep).LastWriteTime -lt (Get-Date).AddHours(-1))) {
  "=== reintento: no hubo reporte nuevo" | Out-File $log -Append -Encoding utf8
  & (Join-Path $base '.local\bin\claude.exe') -p $corto --model claude-sonnet-5-5 --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8
}
"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') fin (exit $LASTEXITCODE)" | Out-File $log -Append -Encoding utf8
