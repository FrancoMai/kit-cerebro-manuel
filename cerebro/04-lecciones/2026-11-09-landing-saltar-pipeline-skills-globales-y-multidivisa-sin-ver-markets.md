---
type: leccion
created: 2026-11-09
tags: [ofertas, cerebro-ia]
status: activa
recurrencias: 4
validada: 2026-11-09
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-09 (correccion de Franco sobre la landing de Pan PL)"
---

# Landing armada saltando el pipeline, skill global no buscada y multidivisa mal diagnosticada

## Punto clave
En Pan PL arme y publique la landing con gen.py, sin landing-constructor, landing-auditor, evaluar-landing ni congruencia-auditor. Dije que no encontraba evaluar-landing (es skill GLOBAL en `~\.claude\skills\evaluar-landing\SKILL.md`; busque solo en el .claude del proyecto) y reporte "la tienda muestra USD" cuando Pan PL tiene mercado Polska PLN con 5 precios fijos (mi IP era argentina). Causa raiz: reglas sin compuerta medible y sin router de donde se guarda cada cosa. 4a vez del patron landing (ver [[2026-11-09-landing-sin-imagenes-en-beneficios-bonos-ni-portada-en-precio]] y [[2026-11-09-landing-generica-sin-integracion-visual-ni-comparacion-con-modelo]]).

## Reflexion
- **Skills:** buscar una skill = proyecto `.claude/skills` Y global `~\.claude\skills`. "No existe" solo despues de mirar ambos.
- **Multidivisa (corregido por Franco el mismo dia):** Markets NO es requisito. Con multidivisa activa la tienda convierte sola a la moneda del pais del visitante (S/O Italia con IP de Italia muestra euros: esta bien). Markets solo sirve para precio fijo redondo. Se verifica con IP del pais, no con ver_markets. Segundo error mio: invente el requisito 'Markets activo' tras ver Markets apagado, lo escribi en 5 archivos y lo reporte como 'fallo real' sin probarlo. Una regla nueva se prueba con el artefacto real ANTES de guardarla como compuerta.
- **Pipeline:** landing = landing-constructor -> landing-auditor -> evaluar-landing (compuertas 13 y 14) -> congruencia-auditor. gen.py solo arma, no reemplaza.
- **Router:** cada correccion se guarda segun la seccion "DONDE SE GUARDA CADA CORRECCION" de [[reglas-de-franco-para-agentes]].
- **Recurrencia:** 4a vez. Ya hay checklist dentro de agentes/skills (compuertas 13/14 en evaluar-landing, 14/14b en landing-auditor, bloque "no se negocian" en landing-constructor); no crear agente nuevo.
- **Senal de deteccion:** vas a publicar o decir "landing lista", "no encuentro la skill" o "la tienda muestra USD" → busca en ambos .claude, corre el pipeline completo y prueba la moneda con IP del pais (no supongas por ver_markets) y no guardes como compuerta lo que no verificaste.
