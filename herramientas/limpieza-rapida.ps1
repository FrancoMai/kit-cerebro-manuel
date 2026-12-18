# limpieza-rapida.ps1 - Franco 2026-12-14. Solo lo SEGURO y regenerable (aprobado por Franco 05/12).
# Nunca toca: iCloudDrive (salvo "Liberar espacio" sin borrar), cerebro, _staging, herramientas,
# programas, Descargas, Videos, OneDrive, la carpeta Temp\claude ni lo usado en los ultimos 7 dias.
$antes = (Get-PSDrive C).Free; $r = @()
function Medir($b){ [math]::Round(((Get-PSDrive C).Free - $b)/1GB, 2) }
# 1 Temporales > 7 dias (sin Temp\claude)
$b=(Get-PSDrive C).Free; $lim=(Get-Date).AddDays(-7)
Get-ChildItem $env:TEMP -Force -EA SilentlyContinue | Where-Object Name -ne 'claude' | ForEach-Object {
  if ($_.PSIsContainer) { Get-ChildItem -LiteralPath $_.FullName -Recurse -Force -File -EA SilentlyContinue | Where-Object LastWriteTime -lt $lim | Remove-Item -Force -EA SilentlyContinue }
  elseif ($_.LastWriteTime -lt $lim) { Remove-Item -LiteralPath $_.FullName -Force -EA SilentlyContinue } }
$r += "temporales >7 dias: +$(Medir $b) GB"
# 2 Volcados de errores
$b=(Get-PSDrive C).Free; Get-ChildItem "$env:LOCALAPPDATA\CrashDumps" -Force -EA SilentlyContinue | Remove-Item -Force -Recurse -EA SilentlyContinue; $r += "volcados de errores: +$(Medir $b) GB"
# 3 Caches de paquetes con su propio comando (solo lo no usado / descargas)
$b=(Get-PSDrive C).Free; npm cache clean --force 2>$null | Out-Null; py -3 -m pip cache purge 2>$null | Out-Null; uv cache prune 2>$null | Out-Null; $r += "caches npm/pip/uv: +$(Medir $b) GB"
# 4 earshot: audios procesados sin uso > 21 dias (lo reciente lo usa musica_congruente.py)
$b=(Get-PSDrive C).Free; $l21=(Get-Date).AddDays(-21)
Get-ChildItem "$env:USERPROFILE\.cache\earshot\decoded" -Force -File -EA SilentlyContinue | Where-Object { $_.LastWriteTime -lt $l21 -and $_.LastAccessTime -lt $l21 } | Remove-Item -Force -EA SilentlyContinue
$r += "earshot >21 dias: +$(Medir $b) GB"
# 5 iCloud: liberar espacio de lo YA subido (nunca borra)
$ic = powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\herramientas\icloud-liberar.ps1"
$r += "iCloud: $ic"
$linea = "$(Get-Date -f 'yyyy-MM-dd HH:mm') LIMPIEZA RAPIDA total +$(Medir $antes) GB | libre $([math]::Round((Get-PSDrive C).Free/1GB,1)) GB`n  " + ($r -join "`n  ")
Add-Content "$env:USERPROFILE\herramientas\logs\limpieza-rapida.log" $linea; $linea
