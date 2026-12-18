# Checklist: lanzar un producto digital en un pais nuevo
Marcar [x] solo con evidencia (ID, URL, captura, salida de herramienta). (DURA) = sin esto NO se prende nada.

## 1. Decision
- [ ] Oferta, pais, idioma, moneda y prioridad confirmados por el dueno
- [ ] Precio local redondo (no conversion) y medio de pago local activo (ver cobro-por-mercado) (DURA)
- [ ] Presupuesto diario de arranque y tope de perdida confirmados por el dueno (DURA)

## 2. Producto entregable (lo que compra el cliente)
- [ ] Todos los archivos del producto traducidos, incluidos bonos, guias y upsells (DURA)
- [ ] Revision de polaco/idioma con las 6 pasadas de transcreacion + barrido de restos del idioma original
- [ ] PDFs finales abren bien, sin texto cortado ni tipografia rota
- [ ] Archivos subidos al lugar de entrega de la tienda y compra de prueba que los descarga (DURA)

## 3. Tienda
- [ ] Tienda creada en la plataforma correcta (Impultienda) con moneda local (DURA)
- [ ] Landing traducida: textos, imagenes con texto, titulo de pestana, meta descripcion, checkout, mails
- [ ] AUDITORIA (DURA): partir de la version mas nueva del dueno; comparar-landing.py (lado a lado) + auditar-landing.py <url> <idioma> <original> con veredicto ENTREGABLE
- [ ] Testimonios con nombres del pais; sin "sirve en cualquier pais"
- [ ] Legales: politica de devolucion (14 dias UE), privacidad, terminos, contacto; banner de cookies antes del pixel
- [ ] revisar-landing.py / evaluar-landing sin [ROJO] (DURA)
- [ ] EXACTAMENTE 5 order bump pre-compra + 4 upsells + 4 downsells cargados en el idioma (regla 58, D52) (DURA; clones copian el original)
- [ ] Upsells post-compra cargados en el idioma (Selleasy / Aftersell / equivalente)
- [ ] Compra de prueba completa: pago local -> entrega -> mail (DURA)

## 4. Meta
- [ ] Portfolio y cuenta publicitaria nuevos, pais de pago Argentina/EEUU en USD, NUNCA Colombia (regla 20) (DURA)
- [ ] (un intento por accion, con calma; si sale cartel de restriccion avisar a Franco ya) Pagina de Facebook: nombre, foto de perfil, portada, bio, categoria, contacto, 1+ publicacion
- [ ] Pagina asignada a la cuenta publicitaria (verificar con ads_get_ad_account_pages) (DURA)
- [ ] Pixel/dataset asignado a la cuenta (verificar con ads_get_datasets) (DURA)
- [ ] Pixel con token de API de conversiones cargado en Impultienda; sin eventos duplicados (DURA)
- [ ] "Comprar - Ultima recepcion" del pixel posterior a la compra de prueba (DURA)
- [ ] Dominio verificado / eventos priorizados segun el estado de Meta

## 5. Creativos
- [ ] Videos/imagenes en el idioma, texto verificado a ojo en pantalla (cuadro por cuadro)
- [ ] Copy del anuncio en el idioma; compliance-checker sin banderas rojas
- [ ] Archivos con URL publica (CDN de la tienda) para que el conector los lea
- [ ] Carpeta de Drive con fecha: POR SUBIR / SUBIDOS / WINNERS

## 6. Campana (reglas-armado-campanas-meta)
- [ ] Maximizar conversiones, evento Compras, sin costo por resultado, sin catalogo
- [ ] Destino pagina de producto; UTM fijos en url_tags; sale en Instagram (effective_instagram_media_id)
- [ ] Una oferta activa por cuenta; nombre ABO TEST 1-1-1 | pais | pagina; fecha en el nombre
- [ ] Entregada con campana PAUSADA, conjunto y anuncios ACTIVOS; borrador limpio
- [ ] El dueno prende la campana (DURA)

## 7. Despues de prender
- [ ] Primera revision a las 24 h: gasto, clics, ATC, compras reales vs pixel
- [ ] Reglas de corte aplicadas; resultado guardado con /orden
