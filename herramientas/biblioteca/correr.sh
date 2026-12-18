#!/bin/zsh -l
# Biblioteca de anuncios (dueno 20/11): dia por medio 10:00 BA. launchd local.cerebro.biblioteca-anuncios (corre todos los dias 10:00; sale si el dia del ano es impar)
cd ~/cerebro
H=~/herramientas; LOG=$H/logs/biblioteca/corridas.log; mkdir -p $H/logs/biblioteca
[[ "$1" != "--forzar" && $(( $(date +%j) % 2 )) -eq 1 ]] && exit 0
FE=$(python3 $H/hoy.py); echo "=== $(python3 $H/hoy.py --hora)" >> $LOG
read DESDE HASTA <<< $(python3 -I -c "import sys;sys.path.insert(0,'$H');import biblioteca_anuncios as b;print(*b.ventana())")
python3 -I $H/biblioteca_anuncios.py leer >> $LOG 2>&1; RC=$?
if [[ $RC -eq 3 ]]; then
  echo "token caido: respaldo por conector" >> $LOG
  P=$(sed "s/DESDE/$DESDE/g;s/HASTA/$HASTA/g;s#SALIDA#$H/logs/biblioteca/meta-$FE.json#g" $H/biblioteca/prompt-meta.md)
  claude -p "$P" --allowedTools "Write,mcp__claude_ai_Meta_ADS_MCP__ads_get_ad_accounts,mcp__claude_ai_meta_mcp__ads_get_ad_accounts,mcp__claude_ai_Meta_ADS_MCP__ads_get_ad_entities,mcp__claude_ai_meta_mcp__ads_get_ad_entities,mcp__claude_ai_Meta_ADS_MCP__ads_get_creatives,mcp__claude_ai_meta_mcp__ads_get_creatives,mcp__claude_ai_Meta_ADS_MCP__ads_get_ad_preview,mcp__claude_ai_meta_mcp__ads_get_ad_preview" < /dev/null >> $LOG 2>&1
fi
[[ -f $H/logs/biblioteca/meta-$FE.json ]] || { python3 $H/telegram.py "Biblioteca de anuncios: FALLO la lectura de Meta (ver logs/biblioteca/corridas.log)"; exit 1; }
P=$(sed "s/DESDE/$DESDE/g;s/HASTA/$HASTA/g;s#SALIDA#$H/logs/biblioteca/ventas-$FE.json#g" $H/biblioteca/prompt-ventas.md)
claude -p "$P" --allowedTools "Write,mcp__claude_ai_impultienda__impultienda_listar_tiendas,mcp__claude_ai_impultienda__impultienda_campanas_utm" < /dev/null >> $LOG 2>&1
python3 -I $H/biblioteca_anuncios.py armar >> $LOG 2>&1 || { python3 $H/telegram.py "Biblioteca de anuncios: FALLO armar"; exit 1; }
URL=$(python3 -I $H/biblioteca_anuncios.py subir 2>>$LOG | tail -1)
echo "$URL" >> $LOG
[[ "$URL" == https* ]] || { python3 $H/telegram.py "Biblioteca de anuncios: FALLO subir al VPS"; exit 1; }
V=$([[ -s $H/logs/biblioteca/ventas-$FE.json ]] && echo "compras de tienda por UTM" || echo "compras segun Meta (tiendas sin leer)")
python3 $H/telegram.py "Biblioteca de anuncios ($DESDE al $HASTA): cada anuncio con foto, gasto, CPC, visitas, carritos y compras por pais. $V. Misma clave que el panel. $URL"
echo "biblioteca OK" >> $LOG
