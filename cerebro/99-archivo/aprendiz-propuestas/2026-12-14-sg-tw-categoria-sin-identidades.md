# Propuesta aprendiz 2026-12-14: SG/TW con categoria regional sin identidades

Accion: UPDATE (leccion 2026-11-29-multipais-avisos-regionales-de-meta-se-revisan + 2026-12-01-meta-revisar-issues-info-y-paises-regulados; no leccion nueva).
Recurrencia: 3ra familia del mismo hueco (11-29 avisos, 12-01 error 3858817, 12-14 idioma Japones). Causa raiz = checklist en el agente, no agente nuevo.

## Senal de deteccion
Conjunto con SG o TW en geo y regional_regulated_categories marcada, pero aviso en Lugares ("lugares limitados: no seleccionaste anunciante ni pagador en Singapur") o regional_regulation_identities vacio.

## Causa raiz
Los armadores (meta-armador, armar.py de idioma) marcan la categoria regional pero no cargan identidades de beneficiario/pagador, y meta-auditor trata "no se puede leer el DSA" como ADVERTENCIA que no bloquea (linea 94), asi que nadie lo ve.

## Leccion (UPDATE de la 2026-11-29, agregar al final)
---
Punto clave: categoria regional sin identidades = campana con entrega limitada, aunque este ACTIVE y aprobada.
Accion: todo conjunto con SG o TW lleva categoria regional (SINGAPORE_UNIVERSAL / TAIWAN_UNIVERSAL) Y regional_regulation_identities con beneficiario y pagador (<TU_LLC>), cargadas al crear. Tras crear, leer el conjunto por API (ads_get_ad_entities, issues_info + regional_regulation_identities): vacio de identidades o aviso "Lugares" = corregir antes de entregar. Si la API no lo trae, Claude in Chrome (SEGURIDAD META). Ejemplo: Idioma Japones 14/12, campana <ID>.
---

## Linea INDEX
- Conjunto con SG o TW: categoria regional + identidades beneficiario/pagador cargadas y verificadas por API [[2026-11-29-multipais-avisos-regionales-de-meta-se-revisan]]

## Linea checklist (<=220)
2026-12-14 meta-armador/meta-auditor: conjunto con SG o TW = categoria regional + identidades de beneficiario y pagador cargadas; auditor las lee por API, vacias o aviso Lugares = BLOQUEAR, no advertir. [[2026-11-29-multipais-avisos-regionales-de-meta-se-revisan]]

## Moldes a cambiar (propagar-regla.py buscar SINGAPORE_UNIVERSAL)
1. .claude/agents/meta-auditor.md linea 94: cambiar "si no se puede leer, ADVERTENCIA, no bloquea" por: "SG/TW en geo: regional_regulation_identities debe traer beneficiario y pagador; vacio o aviso Lugares = BLOQUEAR. Si la API no lo expone, leer por Claude in Chrome; nunca dar por aprobado sin leerlo." Linea 96 (MULTIPAIS): sumar "identidades SG/TW vacias = BLOQUEAR".
2. .claude/agents/meta-armador.md: en la seccion de armado de conjuntos, sumar linea: "SG/TW en geo: al marcar regional_regulated_categories cargar tambien regional_regulation_identities (beneficiario y pagador <TU_LLC>); verificar por API tras crear."
3. .claude/skills/clonar-oferta/SKILL.md linea 232 (TW/SG en multipais): agregar "con identidades beneficiario y pagador; sin ellas no se suma la categoria".
4. ~/herramientas/ampliacion-idioma.prompt.md paso c (duplicado/armado de idioma): agregar la misma linea; y logs/idioma-1412/armar.py + el script base de armado: si regulado no esta vacio, enviar regional_regulation_identities.
5. .claude/agents/meta-vigia.md: revisar issues_info incluye aviso Lugares/identidades.
6. Hook: hook-armado-meta.py debe frenar crear conjunto con regional_regulated_categories sin regional_regulation_identities (regla: lo que debe pasar siempre = hook, probado con caso real).
Patron viejo para `propagar-regla.py viejo`: "ADVERTENCIA, no bloquea" (solo en la linea DSA de meta-auditor).

## Fila registro-pruebas-meta-ads
2026-12-14 | Idioma Japones S/O (<ID>) | se cayo en entrega/armado, no en embudo | categoria SG sin identidades, aviso Lugares | regla: SG/TW exige identidades, auditor bloquea.

## Pendiente de hacer sobre la campana (fuera de la leccion)
Cargar identidades en el conjunto de <ID> o quitar SG si no hay publico del idioma.
