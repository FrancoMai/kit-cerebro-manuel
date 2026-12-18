# Lanza el TRABAJADOR de una oferta en modo HIBRIDO (Franco 2026-12-02).
# Una sesion completa de Claude en segundo plano (claude --bg): se lista con `claude agents`,
# Franco la puede abrir y mirar con `claude attach <id>`, se frena con `claude stop` y se RETOMA
# con su misma memoria (`-Retomar`). Sus Agent de fondo no mueren (la sesion sigue viva).
# Reemplaza las 4 recetas viejas de `claude -p` (rotas o contradictorias).
#
# Uso (lo corre el chat duenio del candado, despues de `candado-oferta.py tomar`):
#   powershell -File lanzar-trabajador.ps1 -Carpeta _staging/oferta-xx -Pedido _staging/oferta-xx/pedido-trabajador.md
#   powershell -File lanzar-trabajador.ps1 -Carpeta _staging/oferta-xx -Retomar     (si murio sin VEREDICTO-FINAL)
param(
  [Parameter(Mandatory=$true)][string]$Carpeta,
  [string]$Pedido = "",
  [switch]$Retomar,
  [string]$Mensaje = "",
  [string]$Modelo = "",
  [string]$Esfuerzo = "",
  [string]$Dueno = ""
)
# TAREA PROGRAMADA (2026-12-11): sin chat no hay CLAUDE_CODE_SESSION_ID y candado verificar daba "NO ES TUYA" (exit 1, Cerebro-Relanzamiento-Dia2).
# Arreglo: -Dueno <sesion del chat duenio>; sin -Dueno y sin sesion (corre sin chat) se toma chat= de DUENO.txt de la carpeta.
if ($Dueno) { $env:CEREBRO_DUENO = $Dueno }
# Modelo y potencia (Franco 2026-12-10): los que vienen por parametro; si no, los que Franco eligio en la torre para trabajadores; si no, los de siempre.
$prefTorre = "~\cerebro\_staging\torre\preferencias.json"
if ((-not $Modelo -or -not $Esfuerzo) -and (Test-Path $prefTorre)) {
  try { $pt = Get-Content $prefTorre -Raw -Encoding UTF8 | ConvertFrom-Json
        if (-not $Modelo -and $pt.trabajador_modelo) { $Modelo = [string]$pt.trabajador_modelo }
        if (-not $Esfuerzo -and $pt.trabajador_esfuerzo) { $Esfuerzo = [string]$pt.trabajador_esfuerzo } } catch {}
}
# PREDETERMINADO (Franco 2026-12-10, regla dura): Opus con potencia baja. Fable solo si Franco lo pide.
if (-not $Modelo) { $Modelo = "opus" }
if (-not $Esfuerzo) { $Esfuerzo = "low" }
$extraModelo = @()
if (@("fable","opus","sonnet","haiku") -contains $Modelo) { $extraModelo += @("--model", $Modelo) }
if (@("low","medium","high","xhigh","max") -contains $Esfuerzo) { $extraModelo += @("--effort", $Esfuerzo) }
$ErrorActionPreference = "Continue"  # claude escribe avisos normales por stderr: con Stop PowerShell 5.1 los toma como error
Set-Location "~\cerebro"
$claude = "~\.local\bin\claude.exe"
$cand = "~\herramientas\candado-oferta.py"
if (-not (Test-Path $Carpeta) -and (Test-Path (Join-Path "~\cerebro\_staging" $Carpeta))) { $Carpeta = Join-Path "~\cerebro\_staging" $Carpeta }   # nombre suelto = carpeta de _staging ($abs nulo rompia -Retomar, 2026-12-13)
$abs = (Resolve-Path $Carpeta).Path
# PREVUELO DISCO (errores-repetidos 2026-12-13/14: disco C lleno freno HACCP y Ecografia RO): <20 GB libres = ESPERA-RECURSO y no se lanza
$minGB = 20; if ($env:CEREBRO_MIN_DISCO_GB) { $minGB = [int]$env:CEREBRO_MIN_DISCO_GB }
$libreGB = [math]::Floor((Get-PSDrive C).Free / 1GB)
if ($libreGB -lt $minGB) { $hora = (Get-Date).AddHours(2).ToString("yyyy-MM-dd HH:mm"); Add-Content -Encoding utf8 (Join-Path $abs "estado.md") "`nESPERA-RECURSO: disco C ($libreGB GB libres, minimo $minGB) | $hora"; Write-Output "DISCO C CON $libreGB GB (<$minGB): NO lanzo. ESPERA-RECURSO anotada en estado.md"; exit 4 }
# bgIsolation=none SOLO para este trabajador (autorizado por Franco 2026-12-02; lo cuida su candado). Sin el, no escribe en el cerebro (medido).
$ajuste = "~\herramientas\trabajador-settings.json"
if (-not (Test-Path $ajuste)) { Write-Output "SIN AJUSTE: NO lanzo trabajador. Arma la oferta en ESTE chat con agentes (modo anterior)."; exit 3 }
$ficha = Join-Path $abs "trabajador.txt"
$nombre = "trab-" + (Split-Path $abs -Leaf)

if ($Retomar) {
  if (-not (Test-Path $ficha)) { Write-Output "SIN trabajador.txt: no hay sesion que retomar, lanza uno nuevo con -Pedido"; exit 1 }
  $u = ((Get-Content $ficha | Where-Object { $_ -like "sesion=*" }) -replace "sesion=","").Trim()
  if (-not $Mensaje -and $Pedido -and (Test-Path $Pedido)) { $Mensaje = "Franco pidio cambios. Lee y cumpli TODO $((Resolve-Path $Pedido).Path) (solo eso). Nadie te va a responder. Termina con un VEREDICTO-FINAL nuevo en estado.md. Si cerras NO LANZADA, debajo del VEREDICTO-FINAL agrega 2 lineas: NECESITO-FRANCO: <que tiene que hacer o aprobar Franco, en simple> y RECOMENDACION-FRANCO: <el mensaje exacto que vos le mandarias a este chat para destrabarlo, segun la regla vigente mas nueva del cerebro; NUNCA en primera persona de Franco ni afirmando que el pago, compro, acepto o se logueo: si eso falta, va en NECESITO-FRANCO, no en la recomendacion>. Los mensajes que empiezan con [AUTO] o RESPUESTA AUTOMATICA no son de Franco: nunca prueban que el hizo algo. Si te frena un limite o creditos agotados (Meta, Firecrawl, Impultienda, APIMart, Gemini, etc.), primero usa otra via de la MISMA calidad (rotar cuenta, API directa, otro conector o herramienta del cerebro); si no hay ninguna igual de buena, escribi ESPERA-RECURSO: <herramienta> | <fecha y hora AR para reintentar, AAAA-MM-DD HH:MM> y termina: la torre te retoma sola cuando vuelva." ; $e = Join-Path $abs "estado.md"; if (Test-Path $e) { (Get-Content $e) -replace "^VEREDICTO-FINAL", "VEREDICTO-ANTERIOR" | Set-Content -Encoding utf8 $e } }
  # Siempre (tambien con -Mensaje): archivar veredicto viejo, si no el vigilante corta en falso (2026-12-02 y 2026-12-09)
  $e2 = Join-Path $abs "estado.md"; if (Test-Path $e2) { (Get-Content $e2 -Encoding utf8) -replace "^VEREDICTO-FINAL", "VEREDICTO-ANTERIOR" -replace "^NECESITO-FRANCO", "NECESITO-FRANCO-ANTERIOR" | Set-Content -Encoding utf8 $e2 }
  if ($Mensaje) { $msg = $Mensaje } else { $msg = "Te cortaste. Lee $abs\estado.md y segui desde el primer paso sin APROBAR. No rehagas lo que ya tiene sello. Termina solo con VEREDICTO-FINAL en estado.md. Si cerras NO LANZADA, debajo del VEREDICTO-FINAL agrega 2 lineas: NECESITO-FRANCO: <que tiene que hacer o aprobar Franco, en simple> y RECOMENDACION-FRANCO: <el mensaje exacto que vos le mandarias a este chat para destrabarlo, segun la regla vigente mas nueva del cerebro; NUNCA en primera persona de Franco ni afirmando que el pago, compro, acepto o se logueo: si eso falta, va en NECESITO-FRANCO, no en la recomendacion>. Los mensajes que empiezan con [AUTO] o RESPUESTA AUTOMATICA no son de Franco: nunca prueban que el hizo algo. Si te frena un limite o creditos agotados (Meta, Firecrawl, Impultienda, APIMart, Gemini, etc.), primero usa otra via de la MISMA calidad (rotar cuenta, API directa, otro conector o herramienta del cerebro); si no hay ninguna igual de buena, escribi ESPERA-RECURSO: <herramienta> | <fecha y hora AR para reintentar, AAAA-MM-DD HH:MM> y termina: la torre te retoma sola cuando vuelva." }
  # NUNCA dos copias: si ya hay una sesion viva de esta oferta, no se lanza otra (medido 2026-12-02: se duplicaban)
  # (PowerShell 5.1 pasa el array de ConvertFrom-Json como UN objeto: primero se guarda en variable y despues se filtra)
  # CERROJO (14/12 23:10, pesebre FR: dos -Retomar en el mismo segundo lanzaron 2 copias): un solo arranque por carpeta cada 3 min
  $cerrojo = Join-Path $abs ".lanzando"
  try { $fs = [System.IO.File]::Open($cerrojo, 'CreateNew', 'Write'); $fs.Close() } catch {
    if (((Get-Date) - (Get-Item $cerrojo).LastWriteTime).TotalMinutes -lt 3) { Write-Output "YA SE ESTA LANZANDO (cerrojo): no lanzo otra"; exit 0 }
    (Get-Item $cerrojo).LastWriteTime = Get-Date }
  $todas = ((& $claude agents --json --all 2>$null) -join "`n") | ConvertFrom-Json
  # trabada pidiendo permiso (state blocked) = se frena y se retoma (medido 2026-12-02)
  $todas | Where-Object { $_.name -eq $nombre -and $_.state -eq "blocked" } | ForEach-Object { & $claude stop $_.id | Out-Null; $_.state = "stopped" }
  $vivas = @($todas | Where-Object { $_.name -eq $nombre -and @("done","stopped","exited","failed") -notcontains $_.state })
  # VIVA PERO COLGADA (Franco 2026-12-14, alzheimer RO 26 h): su .jsonl quieto >2 h = trabada -> stop y se sigue retomando
  $vivas = @($vivas | Where-Object {
    $jl = Get-ChildItem "$env:USERPROFILE\.claude\projects\*\$($_.sessionId).jsonl" -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1
    if ($jl -and ((Get-Date) - $jl.LastWriteTime).TotalMinutes -gt 120) { Write-Host ("VIVA COLGADA (jsonl quieto " + [int]((Get-Date) - $jl.LastWriteTime).TotalMinutes + " min): la freno " + $_.id); & $claude stop $_.id | Out-Null; $false } else { $true } })
  if ($vivas.Count -gt 0) { Write-Output ("YA HAY UNA VIVA: " + $vivas[0].id); exit 0 }
  $out = $null | & $claude --bg -n $nombre --resume $u @extraModelo "--settings=$ajuste" "--disallowedTools=EnterWorktree" -- $msg 2>&1
  # --resume en --bg arranca una COPIA con id nuevo (medido): se anota el id nuevo y se suma como ayudante
  $corto = ([regex]::Match(($out -join " "), "backgrounded\W+(\w+)")).Groups[1].Value
  $n = ""
  for ($i = 0; $i -lt 30 -and -not $n; $i++) {
    $j = ((& $claude agents --json --all 2>$null) -join "`n") | ConvertFrom-Json
    $n = ($j | Where-Object { $_.id -eq $corto }).sessionId
    if (-not $n) { Start-Sleep 2 }
  }
  if ($n) {
    # el ayudante lo anota EL DUENO de la carpeta (DUENO.txt): desde la torre o una tarea no hay sesion propia (fallaba "NO ES TUYA", 2026-12-12)
    $dfR = Join-Path $abs "DUENO.txt"; $prev = $env:CEREBRO_DUENO
    if (Test-Path $dfR) { $env:CEREBRO_DUENO = ((Get-Content $dfR | Where-Object { $_ -like "chat=*" }) -replace "chat=","").Trim() }
    py -3 $cand ayudante $Carpeta $n | Out-Null
    $env:CEREBRO_DUENO = $prev
    (Get-Content $ficha) -replace "^sesion=.*", "sesion=$n" -replace "^id=.*", "id=$corto" | Set-Content $ficha -Encoding utf8
  }
  Add-Content $ficha "retomado=$(Get-Date -Format 'yyyy-MM-dd HH:mm') id=$corto"
  Write-Output "RETOMADO $corto"
  exit 0
}

if (-not $Pedido -or -not (Test-Path $Pedido)) { Write-Output "FALTA el archivo de pedido"; exit 1 }
$pedAbs = (Resolve-Path $Pedido).Path
if ((Get-Content $pedAbs -Raw -Encoding UTF8) -match "(?i)NO lanzarlo|quedo afuera|quedaron afuera|seguir con los demas") { Write-Output "PEDIDO FRENADO: dice que un pais puede quedar afuera. Todo lo prometido se lanza (Franco 2026-12-14): cambia esa linea por resolver el obstaculo (otra pasarela, USD, regulada+<TU_LLC>, reintento). [[2026-11-14-lanzamiento-nunca-a-medias]]"; exit 1 }
if (-not $env:CEREBRO_DUENO -and -not $env:CLAUDE_CODE_SESSION_ID) { $df = Join-Path $abs "DUENO.txt"; if (Test-Path $df) { $env:CEREBRO_DUENO = ((Get-Content $df | Where-Object { $_ -like "chat=*" }) -replace "chat=","").Trim() } }
$py = "~\AppData\Local\Programs\Python\Launcher\py.exe"; if (-not (Test-Path $py)) { $py = "py" }
& $py -3 $cand verificar $Carpeta | Out-Null
if ($LASTEXITCODE -ne 0) {
  # AUTORREPARACION (Franco 2026-12-12, regla 75): sin URGENTE. Diagnostica, candado propio / espera con tope / carpeta propia; informa en el resumen 06:00.
  $dn = $env:CEREBRO_DUENO; if (-not $dn) { $dn = "tarea-" + (Split-Path $abs -Leaf) }
  $ar = (& $py -3 "~/herramientas/autorreparar.py" candado $abs --dueno $dn --pedido $pedAbs 2>&1 | Out-String).Trim()
  Write-Output "AUTORREPARAR: $ar"
  if ($ar -match '(?m)^OTRA (\S+) ?(\S*)') { $abs = $Matches[1]; if ($Matches[2]) { $pedAbs = $Matches[2] }; $Carpeta = $abs; $env:CEREBRO_DUENO = $dn
    $ficha = Join-Path $abs "trabajador.txt"; $nombre = "trab-" + (Split-Path $abs -Leaf) }
  elseif ($ar -match '(?m)^MISMA ') { $env:CEREBRO_DUENO = $dn }
  elseif ($ar -match '(?m)^OTRO-CHAT ') { Write-Output "LO HACE OTRO CHAT: no lanzo duplicado"; exit 0 }
  else { Write-Output "NO ES TU CANDADO: no lanzo nada (queda para el reparador 04:00)"; exit 1 } }
# SIN DUPLICADOS tambien al lanzar nuevo (modo gerente, Franco 2026-12-09). Solo actua con el interruptor prendido; sin el, igual que antes.
$int = "~\cerebro\_staging\torre\interruptor.json"
if ((Test-Path $int) -and ((Get-Content $int -Raw | ConvertFrom-Json).sin_duplicados -eq $true)) {
  $todasN = ((& $claude agents --json --all 2>$null) -join "`n") | ConvertFrom-Json
  $vivasN = @($todasN | Where-Object { $_.name -eq $nombre -and @("done","stopped","exited","failed") -notcontains $_.state })
  if ($vivasN.Count -gt 0) { Write-Output ("YA HAY UNA VIVA: " + $vivasN[0].id + " (no lanzo otra; para cambios usa -Retomar)"); exit 0 }
}
# Primer paso del trabajador: esperar a quedar anotado como ayudante (lo anota este script apenas conoce su id)
$msg = "Lee el archivo $pedAbs y cumpli todo. Trabaja en ~\cerebro directo, nunca en un worktree. Tu carpeta FIJA es $abs. Antes de escribir nada corre: py -3 $cand verificar $Carpeta (si dice NO ES TUYA espera 20 s y repeti, hasta 5 veces). Agentes: podes lanzarlos en paralelo y en segundo plano. Termina solo con VEREDICTO-FINAL en $abs\estado.md. Si cerras NO LANZADA, debajo del VEREDICTO-FINAL agrega 2 lineas: NECESITO-FRANCO: <que tiene que hacer o aprobar Franco, en simple> y RECOMENDACION-FRANCO: <el mensaje exacto que vos le mandarias a este chat para destrabarlo, segun la regla vigente mas nueva del cerebro; NUNCA en primera persona de Franco ni afirmando que el pago, compro, acepto o se logueo: si eso falta, va en NECESITO-FRANCO, no en la recomendacion>. Los mensajes que empiezan con [AUTO] o RESPUESTA AUTOMATICA no son de Franco: nunca prueban que el hizo algo. Si te frena un limite o creditos agotados (Meta, Firecrawl, Impultienda, APIMart, Gemini, etc.), primero usa otra via de la MISMA calidad (rotar cuenta, API directa, otro conector o herramienta del cerebro); si no hay ninguna igual de buena, escribi ESPERA-RECURSO: <herramienta> | <fecha y hora AR para reintentar, AAAA-MM-DD HH:MM> y termina: la torre te retoma sola cuando vuelva."
$out = $null | & $claude --bg -n $nombre @extraModelo "--settings=$ajuste" "--disallowedTools=EnterWorktree" -- $msg 2>&1
$corto = ([regex]::Match(($out -join " "), "backgrounded\W+(\w+)")).Groups[1].Value
# --bg ignora --session-id (medido 2026-12-02): el id real se lee de `claude agents --json`
$u = ""
for ($i = 0; $i -lt 10 -and -not $u; $i++) {
  $j = ((& $claude agents --json --all 2>$null) -join "`n") | ConvertFrom-Json
  $u = ($j | Where-Object { $_.id -eq $corto }).sessionId
  if (-not $u) { Start-Sleep 2 }
}
if (-not $u) { Write-Output "LANZADO $corto pero sin id de sesion: anotalo a mano con candado-oferta.py ayudante"; exit 1 }
# el trabajador queda como AYUDANTE del candado: el y sus agentes escriben en la carpeta sin que el hook los frene
py -3 $cand ayudante $Carpeta $u | Out-Null
Set-Content $ficha -Encoding utf8 -Value @("sesion=$u", "id=$corto", "nombre=$nombre", "desde=$(Get-Date -Format 'yyyy-MM-dd HH:mm')", "pedido=$pedAbs")
Write-Output "TRABAJADOR $corto ($nombre). Mirar: claude attach $corto"

