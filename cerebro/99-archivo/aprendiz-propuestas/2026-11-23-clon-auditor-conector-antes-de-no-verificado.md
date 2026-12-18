# Propuesta: clon-auditor verifica por conector antes de NO VERIFICADO; excepcion de Franco solo para la linea nombrada

Fecha: 2026-11-23
Accion: ADD (relacionada con [[2026-11-10-bloquear-auditor-excepcion-franco-por-oferta]], que cubre excepcion por oferta; esta cubre excepcion por linea. Si Franco prefiere, fusionar como UPDATE de esa).
Recurrencia: 1 (primera vez con esta causa).

## Senal de deteccion
Auditoria de clon (vuelta 1) con puntos marcados "sin verificar" que el conector Impultienda podia leer; y un texto legal (Whop, bajo el boton de pagar) tratado como parte de la excepcion "Powered by Whop" de Franco.

## Causa raiz
El auditor no uso el conector antes de dejar un punto pendiente, y leyo una excepcion nombrada como si cubriera el bloque legal vecino.

## Leccion
---
type: leccion
created: 2026-11-23
tags: [productos-digitales, ofertas]
status: propuesta
moc: moc-productos-digitales
source: "Correccion de Franco, 2026-11-23, sobre la auditoria de clon vuelta 1"
---
# Auditoria de clon: verificar por conector antes de "sin verificar"; la excepcion de Franco cubre solo la linea nombrada

## Que paso
En la vuelta 1 de un clon a otro mercado, el auditor dejo sin verificar puntos que el conector Impultienda si podia leer: estado de la pasarela, tests A/B, HTML de postcompra y mercados. Ademas, el texto legal de Whop bajo el boton de pagar se mezclo con la excepcion "Powered by Whop" de Franco y no se marco como falla propia.

## Punto clave
- Antes de marcar NO VERIFICADO, consultar el conector. Queda sin verificar solo lo que el conector no puede leer, y se dice el motivo.
- Una excepcion de Franco cubre solo la linea que nombra. Las frases legales vecinas se auditan como falla aparte.

## Accion
1. Verificables por conector (estado_pasarela, listar_tests_ab, leer_html_postcompra, ver_markets) se consultan antes del informe.
2. Cada texto legal, aviso o frase cerca del boton de pagar se evalua por separado contra la regla vigente. La excepcion se aplica solo al texto citado.
3. NO VERIFICADO solo con motivo de conector o de vista del pais.

## Caso
Clon de una oferta a otro mercado, 2026-11-23. El caso queda como ejemplo; la regla vale para todas las ofertas.

## Linea de INDEX (propuesta)
- [productos-digitales] Auditas un clon -> consulta el conector antes de NO VERIFICADO; excepcion de Franco = solo la linea nombrada. [[2026-11-23-clon-auditor-conector-antes-de-no-verificado]]

## Linea de checklist (propuesta, sin nombre de oferta)
- 2026-11-23 | clon-auditor | Antes de marcar NO VERIFICADO, consultar el conector Impultienda; la excepcion de Franco cubre solo la linea nombrada. [[2026-11-23-clon-auditor-conector-antes-de-no-verificado]]

## Parche exacto
Agente clon-auditor (.claude/agents/clon-auditor.md), seccion de verificacion que empieza en la linea 18 ("Verifica por artefacto"): agregar un paso previo: "Antes de NO VERIFICADO, llamar al conector para cada punto verificable (estado_pasarela, listar_tests_ab, leer_html_postcompra, ver_markets). Las excepciones de Franco se aplican solo a la linea citada; frases legales vecinas (ej. texto bajo el boton de pagar) son falla separada."

## Riesgo
Bajo. Es una regla de procedimiento de auditoria. No mueve plata ni cambia precios.
