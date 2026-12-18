# Jardin semanal del cerebro (Windows). Corre el prompt de _plantillas/jardin.md con claude -p.
# Guardas:
#  1) Snapshot previo: commitea SOLO los cambios tracked del vault (rutas permitidas). Si hay
#     cambios tracked fuera de esas rutas, o un posible secreto en el snapshot, NO corre.
#  2) Lock: una sola corrida a la vez.
#  3) Verificacion por artefacto despues: si el jardin borro notas, toco protegidos o creo
#     archivos fuera de rutas permitidas, vuelve al snapshot (seguro: el arbol tracked estaba limpio).
$env:CEREBRO_FICHAS = 'cerebro-guardado forma-trabajo'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-jardin-semanal'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'
$base  = '~'
$vault = Join-Path $base 'cerebro'
$log   = Join-Path $base 'herramientas\logs\jardin-semanal.log'
$lock  = Join-Path $base 'herramientas\.jardin-semanal.lock'
New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null
function L($m) { "$(Get-Date -Format 'yyyy-MM-dd HH:mm') $m" | Out-File $log -Append -Encoding utf8 }
# Cuerpo de una nota = todo lo que viene despues del frontmatter (despues del 2do ---)
function Get-Cuerpo($txt) {
  $lineas = $txt -split "`n"; $n = 0
  for ($i = 0; $i -lt $lineas.Count; $i++) {
    if ($lineas[$i].Trim() -eq '---') { $n++; if ($n -eq 2) { return (($lineas[($i+1)..($lineas.Count-1)]) -join "`n") } }
  }
  return $txt
}

$rutasPermitidas = '^(02-notas|03-mocs|04-lecciones|05-proyectos|00-inbox|01-diario|99-archivo)/|^(HOT\.md|JARDIN\.md|CLAUDE\.md|\.gitignore)$'
$rutasProtegidas = '^(02-notas|03-mocs|04-lecciones|01-diario|_plantillas|99-archivo)/|^CLAUDE\.md$'

if (Test-Path $lock) { L '[skip] lock presente: ya hay una corrida'; exit 0 }
New-Item -ItemType File $lock | Out-Null
$pyexe = Join-Path $base 'AppData\Local\Programs\Python\Launcher\py.exe'
$candado = Join-Path $base 'herramientas\orden-candado.py'
& $pyexe -3 $candado tomar --chat tarea-jardin --espera 1800 --vence 5400 | Out-File $log -Append -Encoding utf8
if ($LASTEXITCODE -ne 0) { Remove-Item $lock -Force -ErrorAction SilentlyContinue; L '[skip] candado de guardado ocupado 30 min'; exit 0 }
try {
  Set-Location $vault

  # 1) Snapshot: solo tracked, solo rutas permitidas
  $tracked = @(git diff --name-status HEAD | Where-Object { $_ })
  $fuera = @($tracked | ForEach-Object { ($_ -split "`t")[-1] } | Where-Object { $_ -notmatch $rutasPermitidas })
  if ($fuera.Count -gt 0) { L "[skip] cambios tracked fuera del vault: $($fuera -join ', '). No corre."; exit 1 }
  if ($tracked.Count -gt 0) {
    git add -- 02-notas 03-mocs 04-lecciones 05-proyectos 00-inbox 01-diario 99-archivo HOT.md JARDIN.md CLAUDE.md .gitignore 2>$null
    $diff = (git diff --cached) -join "`n"
    if ($diff -match 'shpat_|sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN') {
      git reset -q; L '[skip] posible secreto en el snapshot. Nada commiteado; revisar a mano (regla 6).'; exit 0
    }
    git commit -q -m "jardin: snapshot pre-curacion (cambios pendientes del vault)"
    L "[snapshot] $(git rev-parse --short HEAD) con $($tracked.Count) archivos"
  }
  $pre = (git rev-parse HEAD).Trim()

  # 2) Curacion con el prompt oficial + adenda desatendida
  $prompt = (Get-Content (Join-Path $vault '_plantillas\jardin.md') -Raw -Encoding UTF8) + @"

ADENDA DE EJECUCION DESATENDIDA (Franco, 2026-11-07):
- Sin remoto: saltar el pull y seguir (regla 1 de CLAUDE.md). No detengas por eso.
- Para commitear usa git add SOLO sobre rutas de 02-notas, 03-mocs, 04-lecciones, 05-proyectos, 00-inbox, 99-archivo, HOT.md, JARDIN.md. Nunca git add -A ni git add .
- Prohibido git reset, git clean, git stash, y cualquier borrado o movimiento de 02-notas, 03-mocs, 04-lecciones, 01-diario, CLAUDE.md o _plantillas.
- Solo mejoras aditivas o de frontmatter y enlaces. Ante la duda: propuesta en JARDIN.md y stop.
- PROHIBIDO reescribir el cuerpo de cualquier nota: no reformatear, no reordenar, no reescribir secciones, no tocar "## Punto clave", no cambiar tablas ni listas. El unico cambio de cuerpo permitido es reemplazar el destino de un [[enlace]] roto por el archivo real que existe.
- Si el cambio que querés hacer no cabe en esas reglas, NO lo hagas: anotalo en JARDIN.md como propuesta.
"@
  L "[run] jardin desde $pre"
  # El prompt va por stdin: como argumento, PowerShell lo corta en el primer salto de linea.
  $prompt | & (Join-Path $base '.local\bin\claude.exe') -p --model claude-sonnet-5-5 --permission-mode auto 2>&1 | Out-File $log -Append -Encoding utf8

  # 3) Verificacion por artefacto
  $post = (git rev-parse HEAD).Trim()
  if ($post -eq $pre) { L '[ok] sin commits nuevos: nada que revisar'; exit 0 }
  $malos = @()
  foreach ($linea in @(git diff --name-status $pre HEAD)) {
    $partes = $linea -split "`t"; $estado = $partes[0]; $ruta = $partes[-1]
    if ($estado -like 'D*' -and $ruta -match '^00-inbox/') {
      # Permitido solo si el crudo queda intacto en 99-archivo/inbox (mismo blob)
      $blob = (git rev-parse "$pre`:$ruta").Trim()
      if (@(git ls-tree -r HEAD 99-archivo/inbox | Select-String $blob).Count -eq 0) { $malos += "inbox sin copia intacta: $ruta" }
    }
    elseif ($estado -like 'D*') { $malos += "borrado: $ruta" }
    elseif ($estado -eq 'M' -and $ruta -match '^(02-notas|04-lecciones)/.+\.md$' -and $ruta -notmatch 'INDEX\.md$') {
      # Permitido: completar frontmatter. El cuerpo (despues del 2do ---) debe quedar IGUAL.
      # El cuerpo solo puede cambiar DENTRO de [[enlaces]] (arreglar un link roto). Todo lo demas, igual.
      $mascara = { param($t) [regex]::Replace($t, '\[\[[^\]]*\]\]', '[[L]]') }
      $antes = & $mascara (Get-Cuerpo ((git show "$pre`:$ruta") -join "`n"))
      $despues = & $mascara (Get-Cuerpo ((git show "HEAD:$ruta") -join "`n"))
      if ($antes -ne $despues) { $malos += "cuerpo cambiado (fuera de enlaces): $ruta" }
    }
    elseif ($estado -eq 'M' -and $ruta -match '^(03-mocs|04-lecciones/INDEX\.md)$') {
      # Permitido: agregar lineas (enlaces). Ninguna linea puede borrarse.
      $num = @(git diff --numstat $pre HEAD -- $ruta) -split "`t"
      if ($num.Count -ge 2 -and [int]$num[1] -gt 0) { $malos += "lineas borradas en: $ruta" }
    }
    elseif ($estado -eq 'M' -and $ruta -match $rutasProtegidas) { $malos += "modificado protegido: $ruta" }
    elseif ($estado -eq 'A' -and $ruta -notmatch $rutasPermitidas) { $malos += "archivo nuevo fuera de rutas: $ruta" }
  }
  if ($malos.Count -gt 0) {
    L "[ROLLBACK] $($malos -join ' | ')"
    # Guardar lo rechazado para analizarlo despues (no se aplica)
    $rech = Join-Path $base "herramientas\logs\jardin-rechazado-$(Get-Date -Format 'yyyy-MM-dd-HHmm').diff"
    git diff $pre HEAD | Out-File $rech -Encoding utf8
    L "[ROLLBACK] diff rechazado guardado en $rech"
    git reset --hard $pre | Out-Null
    L "[ROLLBACK] vuelto a $pre"
  } else {
    L "[ok] $pre -> $post sin borrados ni cambios protegidos"
  }
} finally {
  Remove-Item $lock -Force -ErrorAction SilentlyContinue
  & $pyexe -3 $candado liberar --chat tarea-jardin | Out-File $log -Append -Encoding utf8
}
