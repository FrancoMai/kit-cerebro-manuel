# Propuesta 2026-11-24: clon, precios del original VIVO y widgets postcompra verificados

Accion: UPDATE de [[2026-11-19-clonar-no-es-lanzar-el-original-manda]] (match en INDEX: "clonar ... el original manda"). No es lecion nueva.
Recurrencia: 1ra vez de esta causa (precios copiados de otro clon). No hay 3 strikes; parche en el agente, no agente nuevo.

## Senal de deteccion
clon-auditor devuelve CORREGIR: precios del clon (bumps, postcompra, 3x1) no son proporcionales al original vivo, o widgets de plantilla de postcompra "SIN VERIFICAR".

## Causa raiz
clon-traductor tomo la tabla de precios de OTRO clon (ya desactualizada) en vez de medir el original vivo, y el auditor no pudo leer por conector los textos de los widgets de la plantilla.

## Leccion (agregar a la existente, "## Trampas")
Precios del clon = proporcion medida del ORIGINAL VIVO hoy: listar_productos y checkout del original (firecrawl con location del pais original), nunca la tabla de otro clon ni una nota. Caso: bumps 13,90/12,90/14,90/11,90/9,90 copiados del clon DE, el original vivo tenia 11,90/10,90/9,90/8,90/7,90; Symb A 15,90 vs 11,99; 3x1 A 11,90 vs 9,99; descuento 3x1 16,8% vs 10,01%. Verificar tambien el % de descuento de cada 3x1/2x1, no solo el precio. Widgets de plantilla postcompra: sus textos no salen por conector; abrirlos en el panel (Chrome de trabajo, turnos.py) y traducirlos antes de auditar; si no se leyeron, el clon no se da por APROBADO.

## Linea de INDEX
- [productos-digitales] Estas por fijar precios de un clon o auditar postcompra clonada -> medi precios y % del original VIVO (listar_productos/checkout), no de otro clon; widgets de plantilla se leen en el panel antes de auditar. [[2026-11-19-clonar-no-es-lanzar-el-original-manda]]

## Linea de checklist (len 211)
2026-11-24 | clon-traductor, clon-auditor | Clon: medi precios y % del original VIVO, no de otro clon; lee widgets de postcompra en el panel antes de auditar. [[2026-11-19-clonar-no-es-lanzar-el-original-manda]]

## Parches exactos (los aplica el orquestador, no el aprendiz)
1. clon-traductor.md, linea 20 (Precio): reemplazar "Bumps y postcompra: misma proporcion que el original." por "Bumps, postcompra y 2x1/3x1: proporcion medida HOY del original vivo (listar_productos + checkout con firecrawl location del pais original); prohibido usar la tabla de otro clon. Anotar en precios.md la fuente y la hora de cada medida y el % de descuento de cada pack."
2. clon-traductor.md, tras la linea 20: "Widgets de plantilla de postcompra: leer sus textos en el panel (turnos.py) y traducirlos; nunca dejarlos SIN VERIFICAR."
3. clon-auditor.md, linea 23 (punto 5 Precio): agregar "Recalcular cada precio y % (bumps, upsells, downsell, 2x1/3x1) contra el original vivo; si precios.md cita otra fuente = CORREGIR. Widgets de postcompra SIN VERIFICAR = CORREGIR (no pasan a APROBAR)."

APRENDIZAJE: en un clon, precios y % de descuento se miden del checkout/listar_productos vivo del original (con location del pais original), nunca de la tabla de otro clon; y los widgets de plantilla de postcompra se leen en el panel antes de auditar.
