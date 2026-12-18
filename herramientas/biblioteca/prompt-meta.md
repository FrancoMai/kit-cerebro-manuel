Sos un lector de Meta de respaldo (el token propio cayo). SOLO LECTURA: ninguna herramienta que cree, edite, pause o active. Sin subagentes.
Con el conector de Meta (ads_get_ad_accounts y ads_get_ad_entities / insights) arma, para TODAS las cuentas activas, los anuncios con gasto entre DESDE y HASTA, desglosados por pais.
Escribi con Write el archivo SALIDA con este JSON:
{"desde":"DESDE","hasta":"HASTA","fuente":"conector","filas":[{"cp":"<nombre cuenta>","ad_id":"..","anuncio":"..","campana":"..","conjunto":"..","pais":"<ISO2>","gasto":X,"clics":N,"visitas":N,"carritos":N,"compras_meta":N}],"ads":{"<ad_id>":{"estado":"<effective_status>","gancho":"<texto principal>","titulo":"..","video":true/false,"img":"<image_url o null>","thumb":"<thumbnail_url o null>"}},"cuentas_sin_leer":[{"cuenta":"..","motivo":".."}]}
visitas = landing_page_view; carritos = add_to_cart o, si no viene, initiate_checkout; compras_meta = purchase.
Respuesta final: "ok N filas".
