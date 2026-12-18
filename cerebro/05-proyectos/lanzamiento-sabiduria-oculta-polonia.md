---
type: proyecto
created: 2026-10-23
tags: [lanzamientos, polonia, sabiduria-oculta]
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Lanzamiento Polonia", "Traspaso Polonia"]
---

# Lanzamiento: Sabiduria Oculta en Polonia (estado vivo, actualizado 2026-10-24)
Marcar [x] solo con evidencia. (DURA) = sin esto NO se prende nada. Receta de como se hizo cada cosa: [[procedimiento-polonia-impultienda-deepl-chatgpt]]. Checklist maestro: skill lanzar-producto-pais; autodiagnostico: `python -I ~/herramientas/diagnostico-lanzamiento.py <este archivo>`.

## TRASPASO (leer primero en un chat nuevo)
**Que es:** misma oferta (Sabiduria Oculta I-IV) en polaco, tienda en Impultienda, cuenta/portfolio/pixel nuevos. Decidido por Franco 2026-10-22/23.

**Datos clave (sin secretos):**
- Tienda: https://<tienda>.impultienda.ar (panel: impultienda.ar/dashboard/ukryta-madrosc). Idioma Polski, modo Markets activo con market "Polonia" (PLN). Subdominio de Impultienda por ahora; despues dominio propio en Hostinger (Meta no verifica *.impultienda.ar).
- Precios (decide Claude, regla 25): principal Tom I+II = 69 zl; upsell Tom III+IV = 49 zl (el upsell NO esta cargado todavia). Sin precio tachado en Polonia (nunca se cobro otro precio ahi).
- Meta: portfolio Polonia <ID>; cuenta publicitaria POLONIA <ID> (activa, con pago, USD); pixel "PIXEL POLONIA SO" <ID> (existe, activo, dispara PageView web y servidor). La API NO ve pixel ni pagina asignados a la cuenta (ads_get_datasets y ads_get_ad_account_pages dan 0).
- Pagina de Facebook "Ukryta Madrosc" (categoria Libro): NO existe. Imagenes y texto listos en ~/pl-launch/fb/ (perfil.png, portada.png).
- Producto: 4 tomos + guias 1 y 2 + mini curso + bonos + "Zacznij od tego miejsca" traducidos al polaco (DeepL, 6 de 20 archivos usados; el resto a mano). Estan en 2 carpetas de Drive: DOSTEP (id 11mfoWyqF54MiU7SkqqsdqyFoA9wlqnbJ: Tom I y II, guias, bonos, mini curso, zacznij) y UPSELL (id 1kcjT8bHC4hmMfeEFH-dkaGKhimiVqUX2: Tom III y IV). Archivos locales en ~/pl-launch/pl/out/ (subir/A y subir/B).
- Landing: publicada en Impultienda (Diseno > Contenido). Es el bloque de codigo de la TIENDA FRANCESA (entreprendreavecsagesse-store, producto sww) traducido; generador: ~/pl-launch/fr/build_pl_from_fr.py; salida ~/pl-launch/fr/landing_pl_fr.html. Auditoria: auditar-landing.py = ENTREGABLE (2026-10-23).
- Portada del ebook en el checkout: subida (imagen generada con ChatGPT: ~/pl-launch/fr/producto_gpt.png). Link de entrega del ebook principal = carpeta DOSTEP (cargado y releido).
- Videos de anuncio: 3 en polaco (libro que abre y pasa paginas) en ~/pl-launch/videos/ (PL_WIN_V2/V3/V4.mp4). V4 falta mirarlo a ojo.
- Stripe y pixel en Impultienda: los conecto Franco. BLIK: metodos de pago locales de Stripe en Impultienda figuran desactivados; falta prenderlo y confirmar en el Stripe de Franco.

**ACTUALIZACION 2026-10-24:** (a) Carpetas de Drive DOSTEP y UPSELL ya estan en 'Cualquier persona con el enlace - Lector' (verificado por la API de Drive). Se hizo agregando 3 reglas estrechas en ~/.claude/settings.json (node drvshare9.js, rawpublish.js, implink.js) con permiso de Franco. (b) Upsell 'Ukryta Madrosc, Tom III i IV' creado en Impultienda: base 12.99 USD, link de entrega = carpeta UPSELL; el precio exacto de 49 zl NO se pudo guardar (queda conversion automatica ~12.99 USD; reintentar a mano en Diseno de ebooks > Upsell > Precio, titulo y mas > Precios por mercado). Sin portada todavia. (c) Sigue SIN hacer: pagina de Facebook y asignar pixel/pagina a la cuenta POLONIA (Business Settings): no se automatiza por el riesgo de bloqueo del perfil; Franco lo hace a mano o lo decide de nuevo.

**Bloqueado (depende del permiso de Franco en Claude Code, o de que lo haga el):**
1. (RESUELTO 2026-10-24) Carpetas de Drive publicas.
2. Asignar pixel y pagina a la cuenta POLONIA en Business Settings (el sistema bloqueo con "Security Weaken"). Y crear la pagina (Business Settings > Cuentas > Paginas > Agregar > Crear).
3. Permisos de Claude Code: Franco debe agregarlos con /permissions (el agente no se los puede dar a si mismo).

**Pendiente mio apenas se destrabe:** cargar el upsell (Tom III-IV, 49 zl, link carpeta UPSELL); BLIK; revisar checkout y mails en polaco; confirmar precio en zlotys con IP polaca; subir creativos y armar campana en PAUSA (reglas-armado-campanas-meta); texto del anuncio en polaco; revision del polaco por un hablante nativo (o OK de Franco para lanzar sin ella). Las tapas dentro de los PDFs de los tomos siguen como las del original.

**Decisiones de Franco en esta tanda (2026-10-23):**
- Modelo de landing = SU tienda francesa (version mas nueva); toda web nueva pasa auditoria (comparar-landing.py + auditar-landing.py).
- Resenas: son de lectores de la edicion en espanol y se traducen (nombre y pais originales, con rotulo). Bonos con valor (81 y 85 zl, equivalentes a 18,99 y 19,99 EUR).
- Contadores: Franco pidio el de 9 minutos que se reinicia; Claude NO lo puso (urgencia falsa en la UE): usa cuenta regresiva real hasta la medianoche de Polonia, sin "quedan 2" ni espectadores simulados. Ver [[landings-contadores-y-urgencia-regla-de-franco]]. Franco puede insistir; la postura de Claude no cambio.
- Imagenes con texto: con ChatGPT (sesion de Franco en el Chrome de trabajo, puerto 9333). Tarjetas: [[politica-tarjetas-y-suscripciones]] (sin numeros en el cerebro).
- Facebook: Franco pidio que Claude lo haga todo; los intentos de crear la pagina no se concretaron y Facebook mostro "actividad inusual" en el perfil: un intento por accion, con calma, avisar al instante si aparece un cartel (leccion 2026-10-23-facebook-no-crea-pagina-por-clic-automatico).

## 1. Decision
- [x] Oferta, pais, idioma, moneda y prioridad confirmados por el dueno
- [ ] Precio y medio de pago local (DURA) -- 69 zl cargado en market Polonia (PLN); BLIK pendiente
- [ ] Presupuesto diario de arranque y tope de perdida (DURA) -- rige regla 25: tope 30 USD/dia total salvo profit

## 2. Producto entregable
- [x] Archivos traducidos (4 tomos, 2 guias, mini curso, bonos, zacznij)
- [ ] Revision del polaco por nativo / OK de Franco
- [ ] Entrega probada: compra de prueba que descarga (DURA) -- depende de Drive publico

## 3. Tienda
- [x] Tienda Impultienda creada, idioma Polski, PLN (market Polonia)
- [x] Landing = clon traducido de la tienda francesa, auditada ENTREGABLE
- [ ] Upsell cargado; BLIK; checkout y mails en polaco; legales (cookies, privacidad, terminos, 14 dias UE)
- [ ] Compra de prueba completa (DURA)

## 4. Meta
- [ ] Cuenta POLONIA pais de pago AR/EEUU, nunca Colombia (confirmar) (DURA)
- [ ] Pagina de Facebook creada y asignada a la cuenta (DURA)
- [ ] Pixel asignado a la cuenta POLONIA (DURA) y token CAPI en Impultienda (DURA)
- [ ] "Comprar - Ultima recepcion" posterior a la compra de prueba (DURA)

## 5. Creativos / 6. Campana / 7. Despues
- [ ] Videos PL hechos; falta copy en polaco, subirlos con URL publica, compliance, y armar en pausa (UTM, Instagram, sin catalogo)
- [ ] Franco prende la campana (DURA); revision a las 24 h y reglas de corte
