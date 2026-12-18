# Cerebro-Renovacion-Diaria (Franco, 2026-12-08). 01:50 AR, despues del bot Luca y la ampliacion.
# Lanza un TRABAJADOR (modo hibrido, nunca claude -p) que detecta y arma las renovaciones del dia
# segun 02-notas/regla-renovacion-creativos-ofertas-escaladas.md.
$env:CEREBRO_FICHAS = 'bot-escala anuncios-meta videos-creativos'; $env:CEREBRO_FICHAS_PIEZA = 'tarea-renovacion-diaria'  # fichas forzadas por hook SessionStart (Franco 2026-12-12)
$ErrorActionPreference = 'Continue'
$h = '~\herramientas'; Set-Location '~\cerebro'
$hoy = (py -3 (Join-Path $h 'hoy.py')).Trim()
$c = "_staging/oferta-renovacion-auto-$hoy"
New-Item -ItemType Directory -Force $c | Out-Null
# Dueno fijo del candado (regla 75, 2026-12-10): la tarea no tiene sesion de Claude; sin esto verificar fallaba "NO ES TU CANDADO".
$env:CEREBRO_DUENO = 'tarea-renovacion-diaria'
py -3 (Join-Path $h 'candado-oferta.py') tomar $c | Out-Null
if ($LASTEXITCODE -ne 0) { $c = "$c-auto$(Get-Date -Format HHmm)"; New-Item -ItemType Directory -Force $c | Out-Null; py -3 (Join-Path $h 'candado-oferta.py') tomar $c | Out-Null }
$ped = @"
# Renovacion diaria automatica ($hoy) - orden permanente de Franco 2026-12-08
Lee y cumpli 02-notas/regla-renovacion-creativos-ofertas-escaladas.md (manda), incluido APRENDER DE CADA RENOVACION (angulos ganadores/perdedores de todos los mercados) y SIN DESENFOQUE EN EL LIBRO.
1. Ofertas escaladas = misma oferta activa en 5+ mercados (cuentas nuevas TESTEOS GLOBAL act_<CUENTA_META>, ESCALA Winners act_<CUENTA_META> y ESCALA GLOBAL S/O act_<CUENTA_META>; historial de solo lectura: CP CEREBRO <ID>, CP CEREBRO 2 <ID> y francia, deshabilitadas).
2. Por cada mercado de esas ofertas (ACTIVOS Y PAUSADOS, tambien los apagados por el bot; 15+ ventas historicas = entra siempre): dias desde lanzamiento, ventas y ROAS real Impultienda DESDE EL LANZAMIENTO (monedas convertidas a USD). Entra si 6+ dias y (ROAS > 1,12 o 15+ ventas) y no tiene renovacion propia en los ultimos 6 dias; un mercado ya renovado entra si el ROAS acumulado de su ultima renovacion viene bajando hacia break even. Lista entra/no entra con numeros en decision.md.
3. Para cada uno que entra (preparar en paralelo; crear/activar en Meta DE A UNO por cuenta): campana NUEVA "<Pais> <Oferta> - RENOVACIONES - dd/mm/aa" (dia siguiente), SIEMPRE en ESCALA Winners act_<CUENTA_META>, pagina <ID> (S/O: ESCALA GLOBAL S/O act_<CUENTA_META>, pagina <ID>), sin instagram_user_id (Franco 2026-12-18), misma tienda, pixel y segmentacion, 25 USD CBO, 1-1-5, inicio 00:00 AR del dia siguiente. 5 mejores anuncios de todas las campanas de la oferta nunca subidos en ese mercado, traducidos; faltan = nuevos del mismo angulo. Copy con emojis, UTM regla 20, sin catalogo, meta-auditor APRUEBA, activar, meta-vigia. Plata autorizada: 25 USD/dia por mercado (orden permanente de Franco).
4. No tocar campanas viejas. Diario, registro-pruebas-meta-ads, Telegram a Franco (telegram-<fecha>.txt -> telegram.py) con lo armado. Cero borradores. VEREDICTO-FINAL en estado.md. NO armar renovacion de un mercado que figure en 02-notas/campanas-gasto-cero-relanzamiento-2026-12-10.md (secciones A y B) mientras ese relanzamiento no termine: ya se rearma ahi (Franco 2026-12-10, evitar doble). Renovacion SIEMPRE campana nueva, nunca conjunto en la original.
"@
[IO.File]::WriteAllText((Resolve-Path $c).Path + '\pedido-trabajador.md', $ped, (New-Object Text.UTF8Encoding $false))
& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $h 'lanzar-trabajador.ps1') -Carpeta $c -Pedido "$c/pedido-trabajador.md" 2>&1 | Out-File (Join-Path $h 'logs\renovacion-diaria.log') -Append -Encoding utf8

# REEMPLAZOS VISIBLES Y CONTROLADOS (Franco 2026-12-11): ver regla-renovacion-creativos-ofertas-escaladas.md
