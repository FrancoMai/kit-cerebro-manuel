# Rutinas de analisis del cerebro (Franco 2026-12-11, puntos 6, 7, 9, 13 de DECISIONES-FRANCO).
# Patron de congruencia-nocturna.ps1: candado + pedido + lanzar-trabajador (modo hibrido, nunca claude -p).
# Modelo: sonnet (analizan, no construyen). Uso: powershell -File rutina-analisis.ps1 -Tipo cuello|historico|skill-con-vs-sin|aprendiz
param([Parameter(Mandatory=$true)][ValidateSet('cuello','historico','skill-con-vs-sin','aprendiz')][string]$Tipo)
$env:CEREBRO_FICHAS = 'anuncios-meta bot-escala'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-rutina-analisis'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'
$h = '~\herramientas'; Set-Location '~\cerebro'
$log = Join-Path $h "logs\rutina-$Tipo.log"
$hoy = (py -3 (Join-Path $h 'hoy.py')).Trim()
$c = "_staging/rutina-$Tipo-$hoy"
New-Item -ItemType Directory -Force $c | Out-Null
$env:CEREBRO_DUENO = "tarea-rutina-$Tipo"
py -3 (Join-Path $h 'candado-oferta.py') tomar $c | Out-Null
$ped = Get-Content (Join-Path $h "rutinas\$Tipo.md") -Raw -Encoding UTF8
$ped = $ped.Replace('{HOY}', $hoy).Replace('{MES}', $hoy.Substring(0,7)).Replace('{CARPETA}', $c)
[IO.File]::WriteAllText((Resolve-Path $c).Path + '\pedido-trabajador.md', $ped, (New-Object Text.UTF8Encoding $false))
"$hoy $(Get-Date -Format HH:mm) lanza $Tipo en $c" | Out-File $log -Append -Encoding utf8
& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $h 'lanzar-trabajador.ps1') -Carpeta $c -Pedido "$c/pedido-trabajador.md" -Modelo sonnet -Esfuerzo medium 2>&1 | Out-File $log -Append -Encoding utf8
