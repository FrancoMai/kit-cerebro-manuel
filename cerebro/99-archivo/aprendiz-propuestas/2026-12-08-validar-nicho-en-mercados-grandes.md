# Propuesta aprendiz 2026-12-08: validar nicho en mercados grandes

Accion: ADD (leccion) + UPDATE moldes. Recurrencia: 1ra vez.
Senal: investigar/validar un nicho u oferta en la Biblioteca de Anuncios y estar por buscar solo en el pais donde se lanzaria (CPM bajo).
Causa raiz: se mezclo "donde se valida el nicho" (volumen masivo) con "donde se lanza" (CPM bajo).

## Leccion propuesta (04-lecciones/2026-12-08-validar-nicho-en-mercados-grandes-lanzar-en-cpm-bajo.md)
---
type: leccion
created: 2026-12-08
tags: [ofertas, meta-ads]
status: propuesta
moc: pendiente
source: "Franco, correccion 2026-12-08"
---
# Validar el nicho en mercados grandes; elegir pais despues

## Punto clave
Para saber si un nicho es ganador se mira primero la Biblioteca de Anuncios en mercados grandes (EE.UU., Brasil, Espana, etc.), donde hay volumen. Recien despues se revisan los mercados de lanzamiento (CPM bajo) para elegir pais. Los angulos se eligen con datos masivos: saturados, ganadores y vacios para destacarnos.

Accion: paso 1 = mercados grandes (validar + mapa de angulos); paso 2 = mercados candidatos (competencia local y eleccion de pais). Nunca validar con un solo mercado chico.
Caso: diseno de skill investiga-oferta, se propuso buscar solo en Rumania.

## Linea INDEX
- Validar nicho/oferta en Biblioteca de Anuncios -> primero mercados grandes, angulos por datos masivos; pais de CPM bajo recien despues [[2026-12-08-validar-nicho-en-mercados-grandes-lanzar-en-cpm-bajo]]

## Linea checklist (len 196)
- 2026-12-08 | oferta-investigador, investiga-oferta | Valida el nicho en mercados grandes primero; elegi angulos con datos masivos (saturado/ganador/vacio); el pais CPM bajo va despues.

## Moldes a cambiar (propagar-regla.py buscar "biblioteca de anuncios")
- .claude/skills/investiga-oferta/SKILL.md linea 20: YA APLICADO (Paso 1 mercados grandes).
- .claude/agents/oferta-investigador.md linea 24, agregar al final: " Para VALIDAR nicho: Biblioteca primero en mercados grandes (EE.UU., Brasil, Espana); angulos por datos masivos (saturados/ganadores/vacios); despues los mercados de lanzamiento (Franco 2026-12-08)."
- .claude/agents/oferta-investigador.md linea 29 (2b Mercado): sumar "El pais CPM bajo se elige DESPUES de validar el nicho en mercados grandes."
- Patron viejo para `propagar-regla.py viejo`: ninguno textual (el error fue de diseno, no esta escrito en otro molde).
