# Cerebro-Aprendizaje-Diario (Franco 2026-12-12). 02:45 AR. UN solo bucle nocturno de aprendizaje hacia las fichas.
# Paso 1 SIN IA: aprendizaje-diario.py juntar. Si NADA, termina (costo 0). Si HAY, lanza UN trabajador (modo hibrido)
# que pasa cada aprendizaje por auditor-aprendizajes y escribe lo que PASA en la ficha del tema (ficha-aplicar.py).
# Falla con AUTORREPARACION (regla 75): lanzar-trabajador repara el candado; si igual no lanza, reintento + informe 06:00, sin URGENTE.
$env:CEREBRO_FICHAS = 'cerebro-guardado forma-trabajo'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-aprendizaje-diario'
$ErrorActionPreference = 'Continue'
$h = '~\herramientas'; Set-Location '~\cerebro'
$log = Join-Path $h 'logs\aprendizaje-diario.log'
$hoy = (py -3 (Join-Path $h 'hoy.py')).Trim()
$j = (py -3 (Join-Path $h 'aprendizaje-diario.py') juntar 2>&1 | Out-String).Trim()
"$hoy $(Get-Date -Format HH:mm) juntar: $j" | Out-File $log -Append -Encoding utf8
if ($j -notmatch '^HAY') { exit 0 }
$c = "_staging/aprendizaje-diario-$hoy"
$ped = @"
# Aprendizaje diario ($hoy) - Franco 2026-12-12 (CAMBIOS INTERNOS ACORDADOS: ejecutar sin pedir OK, con respaldo y prueba)
Entrada: $c/cola.md. Respaldo de fichas: $c/respaldo/ (ficha-aplicar.py lo hace solo). Tope: 15 aprendizajes por noche.
Para CADA item de la cola:
1. Redacta el aprendizaje como UNA linea operativa completa y autosuficiente (que hacer, cuando, umbrales) + tema de ficha
   (anuncios-meta, atencion-clientes, bot-escala, cerebro-guardado, clonar, ebooks-portadas, forma-trabajo, investigacion,
   landing-tienda, oferta-precios, pasarelas-cobro, postcompra, videos-creativos). Propuestas del aprendiz: usa su linea checklist.
   Informes con ventas reales Impultienda (ganadora = un MERCADO con 8+ ventas Impultienda y ROAS real >=1,8, pesan mas las ventas (Franco 2026-12-14, ficha-regla-bot-escala); senal 1,12-1,8 con ventas) = PATRON a replicar (--patron).
2. Pasalo por el agente auditor-aprendizajes (Agent, subagent_type auditor-aprendizajes) con la linea, el tema y la fuente.
3. Solo si PASA: py -3 ~/herramientas/ficha-aplicar.py agregar <tema> "<linea>" --fuente <nota-o-propuesta> [--patron] --respaldo $c/respaldo
   + si es leccion: 04-lecciones/<fecha>-<slug>.md y UNA linea en 04-lecciones/INDEX.md (grep antes: ADD/UPDATE/NOOP).
   Si cambia una regla de CLAUDE.md: UPDATE en el mismo lugar (nucleo corto) + linea en 02-notas/claude-md-texto-movido-2026-11-19.md.
   Molde que contradiga la linea nueva (propagar-regla.py buscar <2-3 palabras>): corregirlo a lo de la ficha.
   Marcar la propuesta: status: aplicada (o descartada / preguntar) en su frontmatter. PREGUNTAR = encolar 1 linea al resumen 06:00.
4. Si algun aprendizaje cambia como se lanza, escala o arma (temas anuncios-meta, bot-escala, oferta-precios, landing-tienda, clonar, videos-creativos):
   py -3 ~/herramientas/correr-set-evaluacion.py --tarea <tNN relacionada> --modelo sonnet --esfuerzo low
   (t01-t02 oferta-precios, t03/t12 anuncios-meta, t04/t11 videos-creativos, t05/t14 bot-escala, t07 landing-tienda, t09 clonar, t10 anuncios-meta)
   y compara contra el criterio de 02-notas/set-evaluacion-10-tareas.md y el ultimo resultado en _staging/set-evaluacion/resultados/.
   Si empeora: py -3 ~/herramientas/ficha-aplicar.py revertir <tema> --respaldo $c/respaldo y marcar la propuesta status: revertida.
4b. ERRORES REPETIDOS: actualizar 02-notas/errores-repetidos.md con la seccion 6 de la cola + propuestas + diario (una fila por error: veces, fechas). Error con 2+ apariciones = arreglarlo con hook, script o compuerta de auditor (no con texto; respaldo y prueba real). Estado RESUELTO solo si no se repitio en 14 dias.
4c. SACAR COPIAS por area (Franco 2026-12-12, NO romper nada): si quedan areas, UNA por noche, la de menor riesgo: py -3 ~/herramientas/sacar-copias.py --aplicar --solo <ruta> ; medir las tareas del set de esa area antes y despues (correr-set-evaluacion.py --tarea tNN --etiqueta antes-/despues-<area> + juzgar-set.py); si baja calidad, restaurar desde _staging/medicion-cerebro/respaldo-moldes y no seguir.
5. py -3 ~/herramientas/propagar-regla.py cerrar "aprendizaje-diario $hoy" debe dar VERDE (si ROJO, corregir moldes y repetir).
6. Verificar por artefacto: py -3 ~/herramientas/ficha.py <tema> --pieza control-aprendizaje muestra la linea nueva.
Prohibido: borrar (mover a 99-archivo), commitear, tocar Meta/Impultienda/plata, secretos. Append en 01-diario/$hoy.md.
Al terminar: $c/estado.md con VEREDICTO-FINAL: VERDE/ROJO + lista aplicadas/descartadas/revertidas; y
py -3 -c "import sys;sys.path.insert(0,r'~/herramientas');import telegram;telegram.encolar('Aprendizaje diario: <n aplicadas> a fichas, <n revertidas>')"
"@
[IO.File]::WriteAllText((Resolve-Path $c).Path + '\pedido-trabajador.md', $ped, (New-Object Text.UTF8Encoding $false))
$env:CEREBRO_DUENO = 'tarea-aprendizaje-diario'
& py -3 (Join-Path $h 'candado-oferta.py') tomar $c --chat tarea-aprendizaje-diario --link "tarea Cerebro-Aprendizaje-Diario $hoy" 2>&1 | Out-File $log -Append -Encoding utf8
$sal = & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $h 'lanzar-trabajador.ps1') -Carpeta $c -Pedido "$c/pedido-trabajador.md" -Esfuerzo low -Dueno 'tarea-aprendizaje-diario' 2>&1 | Out-String
$sal | Out-File $log -Append -Encoding utf8
if ($sal -notmatch '(?m)^TRABAJADOR |YA HAY UNA VIVA|LO HACE OTRO CHAT') {
  Start-Sleep 60
  $sal2 = & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $h 'lanzar-trabajador.ps1') -Carpeta $c -Pedido "$c/pedido-trabajador.md" -Esfuerzo low -Dueno 'tarea-aprendizaje-diario' 2>&1 | Out-String
  $sal2 | Out-File $log -Append -Encoding utf8
  $a2 = @('informe','--tarea','Cerebro-Aprendizaje-Diario','--detalle','no lanzo el trabajador -> reintento a los 60 s')
  if ($sal2 -match '(?m)^TRABAJADOR |YA HAY UNA VIVA|LO HACE OTRO CHAT') { $a2 += '--resuelto' }
  & py -3 (Join-Path $h 'autorreparar.py') @a2 2>&1 | Out-File $log -Append -Encoding utf8
}
