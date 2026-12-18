# Cerebro-Cazador-Ofertas (Franco 2026-12-14). 01:20 AR diaria, despues del bot Luca (01:00).
# 1) sin IA: cazador_ofertas.py aprender (acierto real de lo lanzado -> 02-notas/aprendizaje-cazador-ofertas.md)
# 2) lanza UN trabajador (lanzar-trabajador.ps1, nunca claude -p; Opus potencia baja) que investiga y escribe
#    _staging/torre/cazador/candidatos-<hoy>.json y al terminar corre `cazador_ofertas.py fusionar` -> _staging/torre/ideas.json + banco.
# Solo lectura de Meta e Impultienda. Nunca lanza ni gasta.
$env:CEREBRO_FICHAS = 'investigacion'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-cazador-ofertas'
$ErrorActionPreference = 'Continue'
$h = '~\herramientas'; Set-Location '~\cerebro'
$py = "$env:LOCALAPPDATA\Programs\Python\Launcher\py.exe"
$log = Join-Path $h 'logs\cazador-ofertas.log'
$hoy = (& $py -3 (Join-Path $h 'hoy.py')).Trim()
"$(Get-Date -Format s) inicio $hoy" | Out-File $log -Append -Encoding utf8
if ($args -contains '--simulacro') { & $py -3 (Join-Path $h 'cazador_ofertas.py') aprender 2>&1 | Out-File $log -Append -Encoding utf8; "simulacro ok" | Out-File $log -Append -Encoding utf8; exit 0 }
& $py -3 (Join-Path $h 'gerente\ofertas_datos.py') 2>&1 | Out-Null   # foto fresca de ventas (si falla, usa la ultima)
& $py -3 (Join-Path $h 'cazador_ofertas.py') aprender 2>&1 | Out-File $log -Append -Encoding utf8
New-Item -ItemType Directory -Force '_staging\torre\cazador' | Out-Null
$c = "_staging/oferta-cazador-$hoy"
New-Item -ItemType Directory -Force $c | Out-Null
$env:CEREBRO_DUENO = 'tarea-cazador-ofertas'
& $py -3 (Join-Path $h 'candado-oferta.py') tomar $c | Out-Null
$ped = Get-Content (Join-Path $h 'cazador-pedido.md') -Raw -Encoding UTF8
$ped = $ped.Replace('{HOY}', $hoy)
[IO.File]::WriteAllText((Resolve-Path $c).Path + '\pedido-trabajador.md', $ped, (New-Object Text.UTF8Encoding $false))
& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $h 'lanzar-trabajador.ps1') -Carpeta $c -Pedido "$c/pedido-trabajador.md" -Modelo opus -Esfuerzo low -Dueno 'tarea-cazador-ofertas' 2>&1 | Out-File $log -Append -Encoding utf8
"$(Get-Date -Format s) trabajador lanzado ($c)" | Out-File $log -Append -Encoding utf8
# VERIFICAR (Franco 2026-12-14): esperar el VEREDICTO-FINAL (tope espera_trabajador_min), correr verificar; incompleta = 1 relanzamiento (-Retomar).
function Esperar-Final([int]$min) { $fin = (Get-Date).AddMinutes($min); while ((Get-Date) -lt $fin) { $e = Join-Path $c 'estado.md'; if ((Test-Path $e) -and (Select-String -Path $e -Pattern '^VEREDICTO-FINAL' -Quiet)) { return $true }; Start-Sleep 120 }; return $false }
$espera = 240; try { $espera = [int]((Get-Content '_staging\torre\cazador-config.json' -Raw | ConvertFrom-Json).espera_trabajador_min) } catch {}
for ($intento = 1; $intento -le 2; $intento++) {
  $listo = Esperar-Final $espera
  & $py -3 (Join-Path $h 'cazador_ofertas.py') verificar $hoy 2>&1 | Out-File $log -Append -Encoding utf8
  $ok = ($LASTEXITCODE -eq 0)
  & $py -3 (Join-Path $h 'cazador_ofertas.py') medir $hoy (Resolve-Path $c).Path 2>&1 | Out-File $log -Append -Encoding utf8
  if ($ok) { "$(Get-Date -Format s) VERIFICADA (intento $intento)" | Out-File $log -Append -Encoding utf8; break }
  if ($intento -eq 1) {
    "$(Get-Date -Format s) INCOMPLETA: 1 relanzamiento" | Out-File $log -Append -Encoding utf8
    & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $h 'lanzar-trabajador.ps1') -Carpeta $c -Retomar -Mensaje "La corrida del cazador quedo INCOMPLETA segun cazador_ofertas.py verificar (ver logs/cazador-ofertas.log y ideas.json ultima_corrida). Completa TODO $((Resolve-Path "$c/pedido-trabajador.md").Path) y cerra con VEREDICTO-FINAL nuevo." -Dueno 'tarea-cazador-ofertas' 2>&1 | Out-File $log -Append -Encoding utf8
  } else { "$(Get-Date -Format s) INCOMPLETA tras relanzamiento: queda para autorreparar/torre" | Out-File $log -Append -Encoding utf8 }
}
