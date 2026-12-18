# Guardian del barrido de precios minimos (Franco 2026-12-11): corre cada dia 01:30 hasta VEREDICTO-FINAL.
$env:CEREBRO_FICHAS = 'oferta-precios'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-precios-minimos-guardian'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$env:CEREBRO_DUENO = '9971e9e5-34df-4553-8ac5-fdfca98b82e0'
Set-Location ~\cerebro
$c = '_staging/precios-minimos-2026-12-11'
$log = '~\herramientas\logs\precios-minimos-guardian.log'
if (Select-String -Path "$c/estado.md" -Pattern 'VEREDICTO-FINAL' -Quiet) {
  Add-Content $log "$(Get-Date -f s) TERMINADO: deshabilito la tarea"
  Disable-ScheduledTask -TaskName 'Cerebro-Precios-Minimos-1212' | Out-Null; exit 0 }
py -3 ~\herramientas\candado-oferta.py verificar $c | Out-Null
if ($LASTEXITCODE -ne 0) { py -3 ~\herramientas\candado-oferta.py tomar $c --link "barrido precios minimos 11/12" | Out-Null }
if (Test-Path "$c/trabajador.txt") {
  & ~\herramientas\lanzar-trabajador.ps1 -Carpeta $c -Retomar -Mensaje "Nuevo dia: cupo de Impultienda renovado. Segui desde estado.md hasta VEREDICTO-FINAL." *>> $log
} else {
  & ~\herramientas\lanzar-trabajador.ps1 -Carpeta $c -Pedido "$c/pedido-trabajador.md" *>> $log }
Add-Content $log "$(Get-Date -f s) lanzado; vigilante 14 h"
py -3 ~\herramientas\vigilar-trabajador.py $c *>> $log
Add-Content $log "$(Get-Date -f s) vigilante salio con $LASTEXITCODE"
if (Select-String -Path "$c/estado.md" -Pattern 'VEREDICTO-FINAL' -Quiet) { Disable-ScheduledTask -TaskName 'Cerebro-Precios-Minimos-1212' | Out-Null }
