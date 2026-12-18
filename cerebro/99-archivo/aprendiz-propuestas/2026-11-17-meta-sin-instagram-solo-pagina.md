ANULADA 2026-11-17 (NO APLICAR): leia "sin Instagram" como ubicacion apagada. Vale [[2026-11-17-meta-instagram-siempre-prendido-con-pagina-facebook]]: Instagram SIEMPRE prendido con la pagina de FB; solo se descarta la CUENTA de IG.

# Propuesta aprendiz: Meta sin Instagram, solo pagina de Facebook
Accion: UPDATE (leccion nueva corta + UPDATE INDEX linea 77 y 15 + parches). Recurrencia: 2da vez (INDEX 77 ya decia "Duda de Instagram: no preguntar"); se vuelve codigo (verificador ya corregido).

## Senal
Estas por preguntar, pedir OK o marcar falla por Instagram (IG sin elegir, instagram_user_id, "Selecciona una cuenta de Instagram", "no se entregara en 1 ubicacion") al armar o auditar anuncios de Meta.

## Causa raiz
Reglas viejas (D-identidad "1 Instagram por nicho", meta-armador, meta-auditor, leccion 2026-11-17, HOT y verificador) seguian tratando el IG como obligatorio y contradecian la orden de Franco.

## Leccion propuesta: 04-lecciones/2026-11-17-meta-sin-instagram-solo-pagina-facebook.md
---
type: leccion
created: 2026-11-17
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-17"
---
# Meta: sin Instagram, solo la pagina de Facebook
## Punto clave
Los anuncios usan SOLO la pagina de Facebook. Instagram no va: no se asigna, no se pide, no se pregunta, no es falla. Franco lo dijo dos veces.
## Que paso
Se le pregunto a Franco si asignar el IG a la cuenta francia; ya lo habia decidido. HOT, verificador y agentes lo trataban como obligatorio.
## Accion
- object_story_spec solo con page_id; NUNCA instagram_user_id ni actor_id de IG.
- "Instagram sin elegir" / "no se entregara en 1 ubicacion" = dato aceptado, no falla.
- Nunca dejar en HOT ni en tareas "falta OK de Franco para IG".

## Linea INDEX (reemplaza el final de la linea 77 "Duda de Instagram: no preguntar, usar solo la pagina.")
Instagram NO va (Franco x2): solo pagina de Facebook, sin instagram_user_id; IG sin elegir o "no se entregara en 1 ubicacion" no es falla ni pregunta. [[2026-11-17-meta-sin-instagram-solo-pagina-facebook]]

## Linea checklist (meta-armador y meta-auditor)
2026-11-17 | meta-armador, meta-auditor | Arma y audita anuncios solo con la pagina de Facebook; no uses instagram_user_id ni preguntes por Instagram; IG sin elegir no es falla. [[2026-11-17-meta-sin-instagram-solo-pagina-facebook]]

## Parches exactos
1. .claude/agents/meta-armador.md linea 36: "1 pagina de Facebook + 1 Instagram generico en ingles por NICHO" -> "1 pagina de Facebook (Good Living Today); SIN Instagram".
2. meta-armador.md linea 54, punto 2): reemplazar todo el punto por "2) Solo pagina de Facebook; Instagram NO va (Franco 2026-11-17): sin instagram_user_id/actor_id IG; no preguntar ni anotar como pendiente."
3. .claude/agents/meta-auditor.md linea 22: -> "6. Identidad: solo pagina de Facebook; object_story_id coherente; sin instagram_user_id. IG ausente NO es falla."
4. meta-auditor.md linea 30: "Instagram: acepta el default (pagina de Facebook) y lo registra como dato" -> "Instagram no va: IG sin elegir o 'no se entregara en 1 ubicacion' no es falla".
5. 04-lecciones/2026-11-17-meta-anuncios-simples-nunca-flexibles.md linea 35: borrar el paso de ads_get_ig_accounts; poner "Identidad solo pagina de Facebook; el aviso de IG del editor se ignora." y sacar instagram_user_id del object_story_spec si figura.
6. INDEX linea 15 ya dice "sin instagram_user_id": sin cambio.
7. CLAUDE.md Vigentes y regla 44 ("+ 1 Instagram generico") contradicen: advertencia para Franco/orquestador, no lo edita el aprendiz.
8. HOT.md hilo FEGATO IT: quitar "Falta OK de Franco para asignar el IG" al cierre (/orden).
