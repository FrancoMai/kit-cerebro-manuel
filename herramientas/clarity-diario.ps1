# Clarity diario (Franco, 2026-11-24): 03:40 AR. 1) recolector Python (sin LLM)  2) agente clarity-analista  3) verificacion por artefacto.
$env:CEREBRO_FICHAS = 'landing-tienda'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-clarity-diario'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'
$base='~'; $h=Join-Path $base 'herramientas'; $vault=Join-Path $base 'cerebro'
$log=Join-Path $h 'logs\clarity-diario.log'; $lock=Join-Path $h '.clarity-diario.lock'
New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null
function L($m){ "$(Get-Date -Format 'yyyy-MM-dd HH:mm') $m" | Out-File $log -Append -Encoding utf8 }
if (Test-Path $lock) { if (((Get-Date)-(Get-Item $lock).LastWriteTime).TotalHours -lt 3) { L '[skip] lock'; exit 0 }; Remove-Item $lock -Force -EA SilentlyContinue }
New-Item -ItemType File $lock | Out-Null
try {
  $hoy=(py -3 (Join-Path $h 'hoy.py')).Trim()
  # Ahorro de tokens (Franco 2026-12-16): con analisis de hoy no se repite (ni se pisa el reporte); tope 1 corrida fallida con IA por dia
  $hecho = Join-Path $vault "_staging\clarity\analisis-$hoy.md"
  if ((Test-Path $hecho) -and (Get-Item $hecho).Length -gt 200) { L "[skip] ya esta el analisis de hoy"; exit 0 }
  if ((Test-Path $log) -and (Select-String -Path $log -Pattern "^$hoy .*sin analisis tras 2 vueltas" -Quiet)) { L '[skip] hoy ya fallo con sus 2 vueltas; no se gasta mas IA hasta manana'; exit 0 }
  $out = & py -3 (Join-Path $h 'clarity\clarity_diario.py') 2>&1; $out | Select-Object -Last 5 | % { L "[recolector] $_" }
  $rep = Join-Path $vault "_staging\clarity\reporte-$hoy.md"
  if (-not (Test-Path $rep)) { L '[ERROR] sin reporte del recolector'; exit 0 }
  Set-Location $vault
  $prompt = "Corre tu ciclo diario de hoy ($hoy). Entrada: $rep. Ejecucion desatendida: nadie confirma. Sin commits ni git add/reset/clean. No borres ni muevas archivos. Escribe solo en ~\cerebro\_staging\clarity\ y una linea al final de 01-diario\$hoy.md. Aplica los cambios en Impultienda solo segun tus compuertas y limites."
  L '[run] agente clarity-analista'
  $prompt | & (Join-Path $base '.local\bin\claude.exe') -p --agent clarity-analista --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8
  $an = Join-Path $vault "_staging\clarity\analisis-$hoy.md"
  if ((Test-Path $an) -and (Get-Item $an).Length -gt 200) { L "[ok] analisis $an" } else {
    # Regla 75 (2026-12-03): se arregla solo: segunda vuelta con pedido mas angosto
    L "[reintento] el agente no dejo $an"
    ("Ciclo de hoy ($hoy), segunda vuelta porque la primera no dejo el analisis. Entrada: $rep. Escribi PRIMERO $an (aunque sea NOOP con el motivo) y despues lo demas. " + $prompt) | & (Join-Path $base '.local\bin\claude.exe') -p --agent clarity-analista --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8
    if ((Test-Path $an) -and (Get-Item $an).Length -gt 200) { L "[ok] analisis (2da vuelta)" } else { L "[ERROR] sin analisis tras 2 vueltas"; py -3 (Join-Path $h 'telegram.py') "Clarity $($hoy): el analisis no salio ni en 2 vueltas; mañana se vuelve a correr y lo reviso en el chat." --silencioso | Out-Null }
  }
  # Franco 2026-12-03: cada cambio de Clarity se le avisa por Telegram con palabras simples y link de la tienda
  $tg = Join-Path $vault "_staging\clarity\telegram-$hoy.txt"
  if (Test-Path $tg) { ("CAMBIOS DE CLARITY HOY ($hoy)`n" + (Get-Content $tg -Raw -Encoding utf8)) | py -3 (Join-Path $h 'telegram.py') - ; L "[telegram] cambios enviados" } else { L "[telegram] sin cambios criticos hoy" }
} finally { Remove-Item $lock -Force -EA SilentlyContinue }
