# Propuesta aprendiz 2026-11-14: compuerta pre-lanzamiento punta a punta

Accion: UPDATE de [[2026-11-14-lanzamiento-nunca-a-medias]] (agrega pasos) + linea INDEX 14 ampliada + 4 lineas de checklist + parche a skill lanzar-oferta.
Recurrencia: 3er strike de la causa "auditor aprueba por proxy" (antes: item SIN VERIFICAR en la misma leccion; regla 9 verifica por artefacto). Va checklist dentro de los auditores y la skill, no agente nuevo.

## Senal
Estas por activar una oferta, o un auditor esta por aprobar reverificando "rapido" o porque "no cambio nada" desde la vuelta anterior.

## Causa raiz
Los auditores aprueban sobre su propio informe previo y sobre lo que el constructor dice que hizo, no sobre el artefacto final, y nadie audita la oferta entera antes de activar.

## Leccion (texto a anexar en "## Accion" de la leccion existente)
5. Compuerta pre-lanzamiento OBLIGATORIA antes de activar: un auditor recorre la oferta de punta a punta sobre los artefactos publicados (URL viva, HTML de Impultienda, videos finales), nunca sobre informes previos. Checklist: (a) upsell y downsell en HTML propio con juego y test A/B activo (regla 54); (b) carrusel del libro presente y funcionando en la landing; (c) audio de cada video transcrito (transcribir/earshot) y comparado con el guion en el idioma del mercado; (d) cada gancho con fuente TikTok/Biblioteca viral anotada y likes (regla 57); (e) portada del libro CENTRADA en la pantalla, nunca en una esquina.
6. "No cambio nada" o "ya lo vi" no es aprobacion: cada vuelta reabre el artefacto. Item sin evidencia (link, transcripcion, captura miniatura) = BLOQUEAR.
Ejemplo: higado graso PL se activo sin upsells HTML, sin carrusel, sin audio escuchado, con ganchos no virales y portada en una esquina; landing-auditor y video-auditor aprobaron igual.

## Linea INDEX (anexar al final de la linea 14)
Antes de activar: compuerta punta a punta sobre artefactos publicados (upsell HTML+juego+A/B, carrusel, audio transcrito, gancho con fuente y likes, portada centrada); "no cambio nada" no aprueba [[2026-11-14-lanzamiento-nunca-a-medias]]

## Lineas de checklist (reglas-de-franco-para-agentes.md, Checklist aprendido)
- 2026-11-14 | lanzar-oferta | Antes de activar, corre la compuerta punta a punta sobre artefactos vivos: upsell HTML+juego+A/B, carrusel, audio transcrito, gancho con fuente y likes, portada centrada. [[2026-11-14-lanzamiento-nunca-a-medias]]
- 2026-11-14 | landing-auditor | Reabri la landing publicada en cada vuelta; sin carrusel del libro funcionando o con portada fuera del centro, BLOQUEAR. "No cambio nada" no aprueba. [[2026-11-14-lanzamiento-nunca-a-medias]]
- 2026-11-14 | video-auditor | Transcribi el audio final y compara con el guion; exigi fuente viral del gancho con likes y portada centrada desde 0 s; sin evidencia, BLOQUEAR. [[2026-11-14-lanzamiento-nunca-a-medias]]
- 2026-11-14 | congruencia-auditor | Recorre anuncio, landing, upsells y producto vivos juntos; falta upsell HTML con juego y A/B o portada no centrada = BLOQUEAR. [[2026-11-14-lanzamiento-nunca-a-medias]]

## Parche (no aplicado; lo aplica el orquestador si PASA)
- skill lanzar-oferta, seccion de cierre/activacion, ANTES del paso que prende la campana: insertar "Compuerta pre-lanzamiento: correr congruencia-auditor en modo punta a punta con el checklist 5(a)-(e); sin PASA, no se activa."
- landing-auditor, video-auditor, congruencia-auditor: agregar en su checklist la linea respectiva de arriba y la regla "cada vuelta reabre el artefacto; prohibido aprobar por informe previo".
- Regla de portada (D31 / regla 55): agregar "portada en la MITAD de la pantalla, siempre".
