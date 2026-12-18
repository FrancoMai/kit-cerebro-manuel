# Ingenieria inversa: lanzamiento cortisol-28-dias-it (2026-11-20/21)

Fuentes: estado.md, chequeo-log.jsonl (4 corridas, 2 fallidas), transcript (25 MB; 88 llamadas a agentes, 138 Bash, 68 ScheduleWakeup; "CORREGIR" 218, "BLOQUEAR" 131, "denied" 149, "timeout" 49, "1487564" 7, "Sin creditos" 34 menciones). Tokens: estimados por llamadas, no medidos.

## 1) Etapas
| Etapa | Vueltas | Costo aprox | Causa raiz de vueltas extra |
|---|---|---|---|
| Modelo (modelo-espia) | 1 (2 llamadas) | bajo | Firecrawl sin creditos a mitad: rotar tarde |
| Oferta + congruencia | 1 (4+3 llamadas) | medio | ok |
| Portada | 1 (4 portada-auditor) | bajo | ok |
| Ebook | 6 (6 constructor, 14 auditor) | MAS CARO (~30% del total) | v1 con ilustraciones repetidas y paginas faltantes; el constructor no se autochequeaba (conteo de paginas, ilustracion unica por pagina) antes del auditor |
| Videos | 4 (3 creador, 2 video-auditor) | alto | arrancaron antes del ebook terminado (faltaban paginas para mostrar) -> espera + rehacer; sello por huella de CARPETA se rompio al guardar copys.md alli |
| Landing/checkout | 4 (5 constructor, 8 auditor) | alto | defaults de Impultienda no revisados al crear: widget "compradores" prendido, pastilla de texto, valores de bonos, 3 upsells pending, y se persiguio la direccion del checkout que pone Impul Pay/Whop (no se puede apagar) |
| Postcompra | 1 | bajo | ok |
| Pixel + CAPI | 1 | bajo | 0 eventos SERVER antes de trafico tomado como falla un rato (es normal) |
| Meta | 3 (7 armador, 9 auditor) | alto | borrador borrado con status=DELETED (error 1487564; va discard_draft_changes con token), catalogo de la campana, hook pide pixel + 2 mejoras IA + copy 700+ chars, id leido del borrador y no el real |
| Espera (ScheduleWakeup x68) | - | medio | sondeo por tiempo en vez de por evento |

## 2) Top 10 mejoras (impacto)
1. Ebook autochequeo antes del auditor. DONDE: agente ebook-constructor, seccion cierre. TEXTO: "Antes de devolver: corre el script de conteo (paginas = indice, 0 ilustraciones repetidas por hash, 0 paginas solo texto). Si falla, corregi vos; el auditor solo ve un ebook que ya paso."
2. Videos despues del ebook. DONDE: skill lanzar-oferta, orden de etapas. TEXTO: "D Videos arranca SOLO con ebook APROBAR (paginas finales); mientras tanto el creador prepara guiones, ganchos y clips."
3. Sello por archivo. DONDE: herramienta de sellos (sellos.json / chequeo de lanzamiento). TEXTO: "La huella se calcula por cada mp4 aprobado, nunca por carpeta; copys y notas van en otra carpeta."
4. Checklist de defaults de Impultienda al crear tienda. DONDE: agente landing-constructor, paso crear tienda. TEXTO: "Al crear: apagar widget de compradores, revisar pastillas, valor de cada bono, upsells en estado activo (no pending). La direccion del checkout la pide Impul Pay/Whop: no se toca ni se reporta."
5. Borrar borradores con discard. DONDE: CLAUDE.md regla 65 + meta-auditor. TEXTO: "Borrador sin publicar: ads_discard_draft_changes (vista previa + token), no status=DELETED (error 1487564)."
6. Payload completo al primer intento. DONDE: meta-armador inicio. TEXTO: "Antes de crear, armar en un archivo el payload con pixel, 2 mejoras IA, copy >=700 chars, url_tags, promoted_object sin catalogo; validar con el hook en seco; despues crear y releer el id REAL devuelto."
7. CAPI sin trafico. DONDE: skill lanzar-oferta paso Pixel. TEXTO: "0 eventos SERVER antes de trafico es normal; alcanza con 1 PageView de prueba o token cargado y verificado en tracking."
8. Firecrawl: rotar al primer aviso. DONDE: modelo-espia y oferta-investigador. TEXTO: "Primer 'sin creditos' = py -3 ~/herramientas/firecrawl-rotar.py y repetir; nunca seguir con datos a medias."
9. Esperas por evento. DONDE: skill lanzar-oferta. TEXTO: "No sondear con ScheduleWakeup cada pocos minutos; agentes en segundo plano avisan al terminar; max 1 chequeo cada 10 min."
10. Descargas. DONDE: agentes que bajan archivos. TEXTO: "Descargar con curl -L -o <ruta> y verificar tamano > 0; nunca a stdout."

## 3) Propuestas (formato aprendiz)

### P1 ADD - ebook se autochequea antes del auditor
- Senal: ebook-auditor da CORREGIR por paginas faltantes o ilustraciones repetidas.
- Causa raiz: el constructor entrega sin contar paginas ni ilustraciones unicas.
- Leccion (2026-11-21-ebook-autochequeo-antes-del-auditor.md):
---
type: leccion
created: 2026-11-21
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Ebook: autochequeo antes del auditor
## Punto clave
Un ebook llego a 6 vueltas de auditor por paginas faltantes e ilustraciones repetidas. El constructor cuenta paginas contra el indice y hashes de ilustraciones antes de entregar; los videos no arrancan sin ebook APROBAR.
Accion: script de conteo en el cierre de ebook-constructor; videos esperan el sello del ebook.
- INDEX: [productos-digitales] Estas por entregar un ebook al auditor o arrancar videos -> conta paginas vs indice e ilustraciones unicas; videos solo con ebook APROBAR. [[2026-11-21-ebook-autochequeo-antes-del-auditor]]
- Checklist: 2026-11-21 | ebook-constructor | Antes del auditor, contar paginas vs indice y 0 ilustraciones repetidas; videos arrancan solo con ebook aprobado | [[2026-11-21-ebook-autochequeo-antes-del-auditor]]
- Parche: ebook-constructor, seccion cierre (texto mejora 1); skill lanzar-oferta, orden de etapas (mejora 2).

### P2 ADD - sello por archivo, no por carpeta
- Senal: chequeo dice "sello EDITADO o no aprobado" sin que el video cambie.
- Causa raiz: la huella del sello cubria la carpeta y un archivo nuevo (copys.md) la cambio.
- Leccion: 2026-11-21-sello-por-archivo-no-por-carpeta.md, Punto clave: sellar cada mp4; textos en otra carpeta.
- INDEX: [cerebro-ia] Estas por sellar o guardar algo junto a piezas aprobadas -> sello por archivo; nada nuevo en la carpeta sellada. [[2026-11-21-sello-por-archivo-no-por-carpeta]]
- Checklist: 2026-11-21 | video-auditor, chequeo de lanzamiento | Sellar cada archivo aprobado por su huella, nunca la carpeta; no guardar archivos nuevos en carpetas selladas | [[2026-11-21-sello-por-archivo-no-por-carpeta]]

### P3 UPDATE - defaults del checkout de Impultienda
- Senal: landing-auditor CORREGIR por widget de compradores, upsells pending o direccion en checkout.
- Causa raiz: la tienda nueva trae defaults que nadie revisa al crearla; la direccion es del formulario de Impul Pay/Whop.
- Accion: UPDATE de la linea de INDEX de widgets (agregar "tienda nueva: widget compradores off, upsells activos, direccion = Impul Pay, no se persigue").
- Checklist: 2026-11-21 | landing-constructor | Al crear tienda apagar widget de compradores y dejar upsells activos; la direccion del checkout es de la pasarela, no se corrige | [[2026-11-21-ebook-autochequeo-antes-del-auditor]] (enlazar a la leccion de widgets existente)

### P4 UPDATE - borrador Meta se descarta, no se borra
- Ya esta en meta-armador. Falta en CLAUDE.md regla 65 (dice status=DELETED). Parche: regla 65, tras "ads_update_entity status=DELETED" agregar "; borrador sin publicar = ads_discard_draft_changes con token (DELETED da error 1487564)". Lo aprueba Franco (CLAUDE.md).

NOOP: catalogo, CAPI 0 eventos, 700 chars, curl -o, Firecrawl (ya cubiertos por regla 17, 23, hook y Vigentes); van solo como mejoras de procedimiento arriba.
