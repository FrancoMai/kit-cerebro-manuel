# Bot de Luca (D32-D34, D38, regla 29): 1 vez por dia de madrugada (01:00 AR), EJECUTA (--vivo). Orden de Franco 2026-11-21 (reemplaza el "solo reporte" de D19/regla 45).
# Antes corria escala_madrugada.py y guardia_anuncios.py (franjas y ROAS por anuncio): ya no, ver escala-vuelta.ps1.bak-2026-11-21. Token: variable de usuario META_TOKEN.
$h = '~\herramientas'
New-Item -ItemType Directory -Force "$h\logs" | Out-Null
$o = "$h\logs\escala-madrugada.out"
# Auditoria 2026-12-13: el candado de meta_ads.py (vigias cada 15 min) mato el bot a las 01:00 y la tarea dio 0.
# 2026-12-14: tambien "enfriamiento activo" (code 17) espera y reintenta en vez de fallar.
# Ahora: si sale "OTRA corrida", espera 90 s y reintenta (hasta 12 veces); si igual falla, la tarea termina con exit 1.
$script:fallo = @()
function Correr-Meta([string]$nombre, [string[]]$argumentos) {
  for ($i = 1; $i -le 12; $i++) {
    $sal = & py -3 @argumentos 2>&1
    $sal | Out-File $o -Append -Encoding utf8
    $cod = $LASTEXITCODE
    if (($sal | Out-String) -match 'OTRA corrida de meta_ads|enfriamiento activo') { "[candado] $nombre intento $i ocupado o Meta en enfriamiento (code 17): espero 90 s" | Out-File $o -Append -Encoding utf8; Start-Sleep -Seconds 90; continue }
    if ($cod -ne 0) { $script:fallo += "$nombre(exit $cod)" }
    return
  }
  $script:fallo += "$nombre(candado 18 min)"
}
"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') bot-luca VIVO" | Out-File $o -Append -Encoding utf8
# Franco 2026-11-23: primero las ventas REALES de Impultienda (sin ellas el bot no apaga ni escala)
# Franco 2026-12-02: version v2 (verificada: suma por dia == total, convierte moneda, reintenta lo que falta). Si v2 falla o trae
# fallas, se usa la v1 de respaldo (respaldo del script: escala-vuelta.ps1.bak-2026-12-02-impul-v1).
$nuevo = "$h\logs\impul-ventas.nuevo.json"
Remove-Item $nuevo -ErrorAction SilentlyContinue
py -3 "$h\impul_ventas_v2.py" --salida $nuevo 2>&1 | Out-File $o -Append -Encoding utf8
$okv2 = $false
if ((Test-Path $nuevo) -and $LASTEXITCODE -eq 0) {
  $j = Get-Content $nuevo -Raw -Encoding utf8 | ConvertFrom-Json
  if ($j.fallas.Count -eq 0 -and $j.verificacion.cuadran -eq $j.verificacion.con_ventas) { $okv2 = $true }
}
if ($okv2) {
  Move-Item $nuevo "$h\logs\impul-ventas.json" -Force
  "impul v2 OK -> impul-ventas.json" | Out-File $o -Append -Encoding utf8
} else {
  "impul v2 con fallas o caida: uso v1 de respaldo" | Out-File $o -Append -Encoding utf8
  py -3 "$h\impul_ventas.py" 2>&1 | Out-File $o -Append -Encoding utf8
}
# Franco 2026-11-26: tabla de rendimiento por mercado (el bot la lee para sugerir mercados)
py -3 "$h\mercados_tabla.py" 2>&1 | Out-File $o -Append -Encoding utf8
# Auditoria 2026-12-02: si /actualizar piso meta_ads.py, se re-engancha el blindaje de mejoras IA ANTES de cualquier llamada.
py -3 "$h\reponer-blindaje.py" 2>&1 | Out-File $o -Append -Encoding utf8
# Franco 2026-12-18: CP CEREBRO y CP CEREBRO 2 deshabilitadas por Meta. El bot corre en las 3 cuentas nuevas
# (historial de las viejas se lee solo, por nombre, en luca_bot.py; nunca se escriben). Fuente: cuentas_meta.py
Correr-Meta "luca_bot TESTEOS" @("$h\luca_bot.py","--vivo")
Correr-Meta "luca_bot WINNERS" @("$h\luca_bot.py","--vivo","--cuenta","act_<CUENTA_META>")
Correr-Meta "luca_bot ESCALA S/O" @("$h\luca_bot.py","--vivo","--cuenta","act_<CUENTA_META>")
# Franco 2026-12-14: REPLICA AUTOMATICA. Oferta no escalada (<5 mercados) con 8+ ventas Impultienda y ROAS real >=1,8 = encola 5 clones (cola-ofertas, 00:00 AR del dia siguiente)
py -3 "$h\replica_auto.py" vivo 2>&1 | Out-File $o -Append -Encoding utf8
# Auditoria 2026-12-02 (Franco: "nunca mas" mejoras IA que no pidio): vigia de mejoras IA en anuncios creados en las ultimas 48 h.
# Solo LEE y avisa por Telegram con los ids exactos; no toca lo publicado (cambio masivo = avisar antes). Arreglo: arreglar-mejoras-ia.py.
$ia = py -3 "$h\payload-meta.py" vivo --cuenta --dias 2 2>&1
$ia | Out-File $o -Append -Encoding utf8
if ($LASTEXITCODE -ne 0) {
  $txt = "MEJORAS IA PROHIBIDAS en anuncios nuevos (ultimas 48 h):`n" + (($ia | Select-String 'anuncio ' | Select-Object -First 12) -join "`n") + "`nArreglo: py -3 herramientas\arreglar-mejoras-ia.py --anuncio <ids> --confirmar (solo si no arrancaron o con OK de Franco)."
  $txt | py -3 "$h\telegram.py" - 2>&1 | Out-File $o -Append -Encoding utf8
}
# Franco 2026-12-12 (P6): aviso URGENTE por Telegram si Firecrawl baja de 300 creditos sumando las 9 cuentas (no crea cuentas ni paga).
py -3 "$h\firecrawl-rotar.py" --alerta 300 2>&1 | Out-File $o -Append -Encoding utf8
# Auditoria 2026-12-13: propagar el error (antes terminaba siempre en 0 aunque el bot muriera)
if ($script:fallo.Count -gt 0) { "[ERROR] fallo: $($script:fallo -join ', ')" | Out-File $o -Append -Encoding utf8; exit 1 }
"[ok] bot-luca termino" | Out-File $o -Append -Encoding utf8
exit 0
