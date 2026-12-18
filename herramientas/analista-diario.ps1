# Analista de anuncios, 1 vez por dia (Franco, 2026-11-10). Solo lectura de Meta.
#  1) Recolector Python (analista_anuncios.py): baja las metricas por anuncio. Sin LLM, barato.
#  2) Compuerta: si no hay anuncios con gasto en los ultimos 3 dias, no se gasta cuota en el agente.
#  3) Agente analista-anuncios (claude -p): juzga, escribe reporte + memoria compartida. No commitea (regla 1).
#  4) Verificacion por artefacto (regla 9): el reporte de hoy existe; si no, queda anotado en el log.
$env:CEREBRO_FICHAS = 'anuncios-meta bot-escala videos-creativos'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-analista-diario'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'
$base  = '~'
$h     = Join-Path $base 'herramientas'
$vault = Join-Path $base 'cerebro'
$log   = Join-Path $h 'logs\analista-diario.log'
$lock  = Join-Path $h '.analista-diario.lock'
New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null
function L($m) { "$(Get-Date -Format 'yyyy-MM-dd HH:mm') $m" | Out-File $log -Append -Encoding utf8 }

if (Test-Path $lock) {
  if (((Get-Date) - (Get-Item $lock).LastWriteTime).TotalHours -lt 3) { L '[skip] lock presente: ya hay una corrida'; exit 0 }
  Remove-Item $lock -Force -ErrorAction SilentlyContinue   # lock viejo (corrida muerta)
}
New-Item -ItemType File $lock | Out-Null
try {
  $hoy = (py -3 (Join-Path $h 'hoy.py')).Trim()
  # 1) recolector
  # Auditoria 2026-12-13: si el candado de meta_ads esta ocupado (vigias cada 15 min), esperar y reintentar (hasta 12 x 90 s)
  for ($i = 1; $i -le 12; $i++) {
    $salida = & py -3 (Join-Path $h 'analista_anuncios.py') --plan (Join-Path $h 'analista-plan.json') 2>&1
    if (($salida | Out-String) -notmatch 'OTRA corrida de meta_ads') { break }
    L "[candado] recolector intento $i ocupado: espero 90 s"; Start-Sleep -Seconds 90
  }
  $salida | Select-Object -Last 8 | ForEach-Object { L "[recolector] $_" }
  $linea = @($salida | Where-Object { "$_" -match '^HAY_DATOS=' }) | Select-Object -Last 1
  $resumen = Join-Path $h "logs\analista\$hoy-resumen.txt"
  if (-not $linea -or -not (Test-Path $resumen)) { L '[ERROR] el recolector no dejo resumen de hoy (token vencido, Meta enfriando o lock del bot). Sin agente.'; exit 1 }
  $n = [int](("$linea" -split '=')[1])
  # 2) compuerta
  if ($n -lt 1 -and ((@($salida) -join "`n") -match "rechazados|temporarily unavailable|Enfriando|enfriamiento|unexpected error")) { L "[ERROR] Meta fallo al leer (error intermitente o enfriamiento): 0 anuncios no es real. Sin agente; reintentar."; exit 1 }
  if ($n -lt 1) { L "[ok] sin anuncios con gasto en los ultimos 3 dias: no se corre el agente"; exit 0 }

  # 3) agente
  Set-Location $vault
  $prompt = @"
Corre tu ciclo diario completo de hoy ($hoy). Entrada: $resumen (ya generado por el recolector).
Ejecucion desatendida (Franco, 2026-11-10): no hay nadie para confirmar. Solo lectura de Meta. No commitees, no uses git add/commit/reset/clean/stash. No borres ni muevas nada. Escribe solo dentro de ~\cerebro: _staging/analista-anuncios/, 02-notas/aprendizajes-creativos-*, 02-notas/registro-pruebas-meta-ads.md y una linea al final de 01-diario/$hoy.md.
Hay $n anuncios con gasto en los ultimos 3 dias.
REVISIONES VENCIDAS (2026-12-03, antes se acumulaban porque ningun proceso las cerraba): en 02-notas/registro-pruebas-meta-ads.md, cada linea "- [ ] revisar <fecha>" con fecha <= $hoy se cierra HOY segun 02-notas/protocolo-aprendizaje-meta-ads.md (donde se cayo el embudo, por que, que regla cambia) con ventas de Impultienda; la linea pasa a "- [x] revisada $hoy" + veredicto en 1 linea. Campanas de la cuenta vieja "francia" (Meta la dio de baja el 2026-12-01): se cierran con los datos que hubo hasta la baja o "sin datos: cuenta dada de baja 2026-12-01"; nunca quedan abiertas.
La corrida arranca a las 23:50 y puede cruzar la medianoche: usa SIEMPRE la fecha $hoy (no hoy.py) para el reporte, el diario y los registros.
"@
  L "[run] agente analista-anuncios ($n anuncios con gasto reciente)"
  $prompt | & (Join-Path $base '.local\bin\claude.exe') -p --agent analista-anuncios --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8

  # 4) verificacion por artefacto
  $reg = Join-Path $vault '02-notas\registro-pruebas-meta-ads.md'
  & py -3 (Join-Path $PSScriptRoot 'cerrar-revisiones.py') 2>&1 | % { L "$_" }  # red de seguridad: lo que el agente no cerro, lo cierra el script con numeros
  $venc = @(Select-String -Path $reg -Pattern '^- \[ \] revisar (\d{4}-\d{2}-\d{2})' | ? { $_.Matches[0].Groups[1].Value -le $hoy }).Count
  if ($venc -gt 0) { L "[ERROR] quedaron $venc revisiones de Meta vencidas sin cerrar" } else { L '[ok] 0 revisiones de Meta vencidas' }
  $rep = Join-Path $vault "_staging\analista-anuncios\$hoy-reporte.md"
  if ((Test-Path $rep) -and (Get-Item $rep).Length -gt 500) { L "[ok] reporte $rep ($((Get-Item $rep).Length) bytes)" }
  else { L "[ERROR] el agente no dejo el reporte de hoy en $rep" }
  $apr = Join-Path $vault '02-notas\aprendizajes-creativos-meta-ads.md'
  if ((Test-Path $apr) -and (Get-Item $apr).LastWriteTime.Date -eq (Get-Date).Date) { L '[ok] memoria compartida actualizada hoy' }
  else { L '[info] memoria compartida sin cambios hoy (NOOP o fallo: revisar el reporte)' }
} finally {
  Remove-Item $lock -Force -ErrorAction SilentlyContinue
}

