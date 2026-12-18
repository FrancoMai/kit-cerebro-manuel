# icloud-liberar.ps1 - Franco 2026-12-13 (v2 2026-12-14, rapida)
# Libera espacio SOLO dentro de iCloud Drive\PC Franco y iCloud Drive\Respaldos.
# NUNCA borra: un archivo borrado en iCloudDrive se borra tambien de la nube.
# Usa "Liberar espacio" oficial de Windows (attrib +U -P = desanclar). El
# proveedor (iCloud) solo saca de la PC los archivos YA sincronizados; lo que
# no termino de subir sigue en la PC hasta que suba. Cuenta por atributo
# RECALL_ON_DATA_ACCESS (0x400000) = archivo que vive solo en la nube.
$raiz = '~\iCloudDrive'
$zonas = @("$raiz\PC Franco", "$raiz\Respaldos")
$log = '~\herramientas\logs\icloud-liberar.log'
$antes = (Get-PSDrive C).Free
if (-not (Get-Process iCloudDrive -EA SilentlyContinue)) {
  Add-Content $log "$(Get-Date -f 'yyyy-MM-dd HH:mm') iCloudDrive NO corre: no se toca nada"; 'iCloudDrive NO corre'; exit 0 }
$res = @()
foreach ($z in $zonas) {
  if (-not (Test-Path -LiteralPath $z)) { continue }
  cmd /c "attrib +U -P `"$z\*`" /S /D" | Out-Null
  $f = Get-ChildItem -LiteralPath $z -Recurse -Force -File -EA SilentlyContinue
  $nube = @($f | Where-Object { [int]$_.Attributes -band 0x400000 })
  $loc = @($f | Where-Object { -not ([int]$_.Attributes -band 0x400000) })
  $res += "{0}: {1} archivos | solo nube {2} | todavia en PC {3} ({4} GB)" -f (Split-Path $z -Leaf), $f.Count, $nube.Count, $loc.Count, [math]::Round((($loc | Measure-Object Length -Sum).Sum)/1GB,1)
}
$linea = "$(Get-Date -f 'yyyy-MM-dd HH:mm') " + ($res -join ' || ') + " | libre ahora $([math]::Round((Get-PSDrive C).Free/1GB,1)) GB"
Add-Content $log $linea; $linea
