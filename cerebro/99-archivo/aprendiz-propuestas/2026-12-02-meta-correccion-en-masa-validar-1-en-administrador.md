# Propuesta aprendiz 2026-12-02: correccion de Meta en masa = validar 1 anuncio en el Administrador

Accion: UPDATE (leccion ya existe: 04-lecciones/2026-12-02-meta-multianunciante-ausente-es-prendido.md; se agrega la regla general a su "## Punto clave" y a la linea 26 del INDEX). No ADD de leccion nueva.
Recurrencia: 2da de la causa "verificar por proxy" en Meta (ver 2026-10-16-meta-bloqueos-y-soporte-verificar-en-el-artefacto). No es 3er strike.

## Senal de deteccion
Vas a cambiar una opcion de Meta (mejoras IA, formato, ubicaciones, multianunciante) en varios anuncios con un script o la API.

## Causa raiz
Se tomo la respuesta de la API como verdad sobre lo que Meta aplica; el artefacto real es el Administrador.

## Agregado a la leccion (Punto clave, 1 linea)
Regla general: toda correccion de opciones de Meta se prueba primero en 1 anuncio y se mira en el Administrador que quedo apagado; recien entonces se aplica en masa y se reverifica 1 al azar en el Administrador.

## Linea de INDEX (append a la linea 26, area meta-ads)
Y si vas a corregir opciones de Meta en muchos anuncios -> proba en 1, mira el Administrador, recien despues en masa; la API sola no alcanza [[2026-12-02-meta-multianunciante-ausente-es-prendido]]

## Linea de checklist (reglas-de-franco-para-agentes.md)
2026-12-02 | meta-armador, meta-auditor | Valida toda correccion de opciones de Meta en 1 anuncio mirando el Administrador antes de aplicarla en masa; la API sola no alcanza. [[2026-12-02-meta-multianunciante-ausente-es-prendido]]

## Parche de agentes
meta-auditor, seccion de verificacion final: agregar "Cambio aplicado a 2+ anuncios = abrir 1 en el Administrador (Chrome de trabajo, regla 69) y confirmar las opciones visibles; sin eso, CORREGIR."
