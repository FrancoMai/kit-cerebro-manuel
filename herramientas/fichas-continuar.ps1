# Cerebro-Fichas-Continuar (PLAN-FICHAS, Franco 2026-12-11). 02:20 AR. Termina lo que quedo de la fase C.
# Se borra sola del programador cuando estado.md dice VEREDICTO-FINAL: VERDE (no borra archivos).
$env:CEREBRO_FICHAS = 'cerebro-guardado forma-trabajo'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-fichas-continuar'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'
$h = '~\herramientas'; Set-Location '~\cerebro'
$log = Join-Path $h 'logs\fichas-continuar.log'
$hoy = (py -3 (Join-Path $h 'hoy.py')).Trim()
$c = "_staging/fichas-continuar-$hoy"
New-Item -ItemType Directory -Force $c | Out-Null
"$hoy $(Get-Date -Format HH:mm) arranca" | Out-File $log -Append -Encoding utf8
$ped = @"
# Fichas: continuar fase C ($hoy) - Franco 2026-12-11 (autorizado: cambios internos acordados, regla CAMBIOS INTERNOS ACORDADOS de ficha-regla-forma-trabajo)
Lee CLAUDE.md, _staging/videos-optimizar-cerebro-2026-12-11/PLAN-FICHAS.md y 01-diario/2026-12-11.md (bloque PLAN-FICHAS B2) para ver lo hecho.
Pendiente, en orden, cada paso con respaldo en $c/respaldo/ ANTES de tocar:
1. CLAUDE.md a ~20.000 caracteres: nucleo de cada regla + [[ficha-regla-x]]. Prueba de no-perdida: py -3 ~/herramientas/verificar-fichas.py en 0 faltantes Y ningun numero de regla ni wikilink de la copia literal 02-notas/claude-md-texto-completo-2026-12-11.md ausente en CLAUDE.md+fichas. Si no da 0, restaurar CLAUDE.md del respaldo.
2. Prompts de tareas con IA (~/herramientas/*.ps1 que arman pedido-trabajador, ~/herramientas/rutinas/*.md): anteponer la linea PRIMER PASO OBLIGATORIO con ficha.py y SUS temas solamente.
3. Set de evaluacion: py -3 ~/herramientas/correr-set-evaluacion.py --modelo sonnet --esfuerzo low; comparar cada tNN contra 02-notas/set-evaluacion-10-tareas.md y contra _staging/set-evaluacion/resultados/2026-12-11/. Si una tarea empeora por un cambio de hoy, revertir esa parte desde el respaldo.
4. py -3 ~/herramientas/propagar-regla.py cerrar "fichas fase C" en VERDE.
Prohibido: borrar (mover a 99-archivo), commitear, tocar Meta/Impultienda/plata, secretos, claude -p para ofertas. Anotar cada cambio en el diario del dia (append).
Al terminar escribi en $c/estado.md: VEREDICTO-FINAL: VERDE o ROJO + que cambio + que se revirtio, y encola una linea para el resumen Telegram 06:00 con: py -3 -c "import sys;sys.path.insert(0,r'~/herramientas');import telegram;telegram.encolar('Fichas fase C: <VERDE/ROJO + 1 linea>')"
"@
[IO.File]::WriteAllText((Resolve-Path $c).Path + '\pedido-trabajador.md', $ped, (New-Object Text.UTF8Encoding $false))
# Candado PROPIO (arreglo 2026-12-12): sin chat no hay sesion -> "NO ES TU CANDADO". La tarea toma su carpeta con dueno fijo.
$env:CEREBRO_DUENO = 'tarea-fichas-continuar'
& py -3 (Join-Path $h 'candado-oferta.py') tomar $c --chat fichas-continuar --link "tarea Cerebro-Fichas-Continuar $hoy" 2>&1 | Out-File $log -Append -Encoding utf8
$sal = & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $h 'lanzar-trabajador.ps1') -Carpeta $c -Pedido "$c/pedido-trabajador.md" -Esfuerzo low -Dueno 'tarea-fichas-continuar' 2>&1 | Out-String
$sal | Out-File $log -Append -Encoding utf8
# AUTORREPARACION (Franco 2026-12-12, regla 75): sin URGENTE. lanzar-trabajador ya repara el candado; si igual no lanzo: esperar 60 s y otra via (candado nuevo + relanzar) con tope 1; despues informe al 06:00 y pendiente para el reparador 04:00.
if ($sal -notmatch '(?m)^TRABAJADOR |YA HAY UNA VIVA|LO HACE OTRO CHAT') {
  Start-Sleep 60
  & py -3 (Join-Path $h 'candado-oferta.py') tomar $c --chat fichas-continuar 2>&1 | Out-File $log -Append -Encoding utf8
  $sal2 = & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $h 'lanzar-trabajador.ps1') -Carpeta $c -Pedido "$c/pedido-trabajador.md" -Esfuerzo low -Dueno 'tarea-fichas-continuar' 2>&1 | Out-String
  $sal2 | Out-File $log -Append -Encoding utf8
  $ok = $sal2 -match '(?m)^TRABAJADOR |YA HAY UNA VIVA|LO HACE OTRO CHAT'
  $ult = (($sal -split "`n" | Where-Object { $_.Trim() } | Select-Object -Last 1) -replace '"', '')
  $args2 = @('informe','--tarea','Cerebro-Fichas-Continuar','--detalle',"no lanzo ($ult) -> reintento 60 s con candado nuevo")
  if ($ok) { $args2 += '--resuelto' }
  & py -3 (Join-Path $h 'autorreparar.py') @args2 2>&1 | Out-File $log -Append -Encoding utf8
}
