# Cerebro-Congruencia-Diaria (Franco, 2026-12-11: CONGRUENCIA TOTAL AL GUARDAR). 03:45 AR.
# Paso 1 SIN IA: detector de reglas viejas vivas. Si da VERDE y no hay memoria nueva en 48 h, termina (costo 0).
# Si da ROJO o hay memoria nueva, lanza UN trabajador (modo hibrido, nunca claude -p) con el agente congruencia-cerebro.
$env:CEREBRO_FICHAS = 'cerebro-guardado forma-trabajo'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-congruencia-nocturna'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'
$h = '~\herramientas'; Set-Location '~\cerebro'
$log = Join-Path $h 'logs\congruencia-nocturna.log'
$hoy = (py -3 (Join-Path $h 'hoy.py')).Trim()
$det = py -3 (Join-Path $h 'reglas-descartadas.py') 2>&1 | Out-String
$vivas = ([regex]::Matches($det, '(?m)^VIVA')).Count
$mem = '~\.claude\projects\c--Users-franc-cerebro\memory'
$nuevas = @(Get-ChildItem $mem -Filter *.md -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -gt (Get-Date).AddHours(-48) }).Count
"$hoy $(Get-Date -Format HH:mm) vivas=$vivas memoria_48h=$nuevas" | Out-File $log -Append -Encoding utf8
if ($vivas -eq 0 -and $nuevas -eq 0) { exit 0 }
$c = "_staging/congruencia-$hoy"
New-Item -ItemType Directory -Force $c | Out-Null
$env:CEREBRO_DUENO = 'tarea-congruencia-nocturna'
py -3 (Join-Path $h 'candado-oferta.py') tomar $c | Out-Null
$ped = @"
# Congruencia nocturna ($hoy) - Franco 2026-12-11, CONGRUENCIA TOTAL AL GUARDAR
Usa el agente congruencia-cerebro (.claude/agents/congruencia-cerebro.md) y cumpli sus pasos.
Detector: $vivas reglas viejas vivas. Memoria modificada en 48 h: $nuevas archivos.
Al terminar escribi VEREDICTO-FINAL en $c/estado.md (VERDE/ROJO + archivos corregidos).
"@
[IO.File]::WriteAllText((Resolve-Path $c).Path + '\pedido-trabajador.md', $ped, (New-Object Text.UTF8Encoding $false))
& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $h 'lanzar-trabajador.ps1') -Carpeta $c -Pedido "$c/pedido-trabajador.md" -Esfuerzo low 2>&1 | Out-File $log -Append -Encoding utf8
