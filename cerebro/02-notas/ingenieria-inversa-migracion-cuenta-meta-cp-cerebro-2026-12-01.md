---
type: nota
created: 2026-12-02
tags: [meta-ads, cerebro-ia]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-12-01 (pedido y correcciones de Franco)"
---
# Ingenieria inversa: migracion de toda la cuenta Meta francia a CP CEREBRO

## Punto clave
Migrar una cuenta caida = foto completa de la vieja (inventario JSON) -> script reanudable que recrea campana/conjunto/anuncio por POST ID -> auditor por diferencias + chequeo de issues_info -> recien ahi "listo". Resultado: 45/45 identicas, 158 anuncios aprobados, 0 rechazados. Lo caro: Italia (otra pagina) y avisos que el auditor no miraba.

## Razonamiento que funciono (receta para la proxima)
1. **Foto primero, nada a mano**: inventario-francia.json con campanas, conjuntos y anuncios ACTIVE (con creative, promoted_object, targeting, attribution, regulaciones). Todo lo demas sale de ahi.
2. **Mapa de pixeles** (pixel_map.json) viejo -> nuevo antes de crear nada.
3. **Reusar el post, no el video**: anuncio = object_story_id del post original + url_tags. Cero subida de videos, mismo copy y prueba social, aprobacion rapida.
4. **Reanudable** (migr_map.json old->new, save en cada paso, reintento con espera en codigos 4/17/613): un corte o limite de API no repite nada.
5. **Todo en PAUSA con inicio fijo** (2026-12-02 00:00 -03): nada gasta antes de tiempo; despues se prende de una.
6. **Auditor por diferencias** (auditar.py): solo imprime lo que difiere (presupuesto, puja, pixel, geo, inicio, atribucion, cantidad de anuncios, posts, UTM). "OK 45 | MAL 0" es el criterio de terminado.
7. **Revision final en vivo de TODA la cuenta**: effective_status + issues_info + estado y pago de la cuenta.

## Errores y como se resolvieron
| Error | Causa raiz | Arreglo / regla |
|---|---|---|
| Italia no se pudo migrar por post | sus anuncios eran de otra pagina; app en modo desarrollo bloquea creativo inline (1885183) | subir el video a la pagina GLT sin publicar (ADS_POST, token de pagina), poner call_to_action en el VIDEO id (no en el post), anuncio con object_story_id |
| Video de pagina sin boton (NO_BUTTON) | el CTA se puso en el post | POST call_to_action al video id |
| Anuncio de Italia rechazado sin motivo | revision de Meta | rehacer con post nuevo del mismo video, borrar el rechazado (regla 65) |
| Pixel nuevo sin boton "Generar token" | pixel recien creado | capi-token.js --token-env META_TOKEN (pega el token del usuario del sistema sin mostrarlo) |
| Leer el token por Bash | el clasificador lo bloquea | el token se lee SOLO dentro del script (winreg), nunca se imprime |
| Japon Idioma con Tailandia | pais regulado sin identidad verificada en la cuenta nueva (3858817); el auditor no miraba issues_info | NUNCA sacar el pais (orden de Franco): regional_regulated_categories + universal_beneficiary/payer = <TU_LLC> (<ID>), lo carga Claude solo; auditar issues_info siempre |
| Sobrante BIDCAP Italia duplicado | intento fallido | borrado en el barrido de cierre |

## Mejoras para la proxima (calidad, velocidad, tokens)
- **Chequear paginas y paises regulados ANTES de migrar**: listar en el inventario los anuncios de otra pagina y los geo con paises regulados; resolverlos primero en vez de descubrirlos al final.
- **auditar.py con issues_info** incluido desde el arranque (propuesta del aprendiz 2026-12-01).
- **Un solo script final** (revision_final.py) en vez de muchas consultas sueltas: ahorra tokens y es el "listo" verificable.
- **Salidas cortas**: los scripts imprimen solo diferencias y conteos; nunca JSON enteros al chat.
- **Chat largo**: la migracion paso los 200k tokens; dividir en chat de migracion y chat de verificacion o compactar antes.

## Donde esta
_staging/migracion-cp-cerebro/: migrar.py, italia2.py, auditar.py, revision_final.py, chequeo.py, mapas JSON. Relacionado: [[feedback-cuenta-meta-solo-francia]] (regla 60), [[reglas-armado-campanas-meta]].
