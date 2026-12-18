# Propuesta aprendiz 2026-12-02: VEREDICTO-FINAL LANZADA con 0 avisos resolubles

Accion: UPDATE de [[2026-11-30-clon-worker-cierra-avisos-resolubles-antes-del-veredicto]] (INDEX linea 165). Recurrencia: 2da vez (UA 2026-11-30, GB-CA 2026-12-02); a la 3ra = checklist en meta-armador.
Senal: estado.md o el cierre del chat dicen LANZADA y a la vez listan AVISO/pendiente (borradores sin identificar, idioma sin medir, relleno sin borrar).
Causa raiz: la regla vieja nombraba 2 avisos concretos (checkout, relleno) y no prohibia el GENERICO; con una via fallida se declaro aviso en vez de cambiar de via.

## Texto a agregar en la leccion (UPDATE, <=1.500 car.)
## Punto clave
LANZADA exige 0 avisos resolubles. Aviso resoluble = lo que Claude puede medir o arreglar (borradores, idioma de libros, bonos de relleno, campos del checkout). Via que falla 2 veces (MCP no habilitado, Graph no lista borradores, tabla virtual) = cambiar de via (Chrome de trabajo, panel de Impultienda/Administrador, script) antes de declarar. Solo va a Franco lo que es de su cuenta o decision (regla 75).
Caso: clon GB-CA: 8 borradores en CP CEREBRO, 13 libros con idioma sin medir y 2 bonos de relleno quedaron como aviso; Franco: "corregi los errores que tuviste sin terminar".

## Linea de INDEX (reemplaza la 165)
- **Worker/chat por cerrar lanza/clona/modela con AVISOS** -> 0 avisos resolubles antes de LANZADA (borradores, idioma libros, relleno, checkout); via que falla 2 veces = otra via [[2026-11-30-clon-worker-cierra-avisos-resolubles-antes-del-veredicto]]

## Linea de checklist (fecha 2026-12-02, agentes: trabajador clonar/lanzar/modelar-oferta, clon-auditor, meta-auditor)
- 2026-12-02 · clon-auditor/meta-auditor · No des LANZADA con un aviso que Claude pueda medir o arreglar; si una via falla 2 veces, usa otra (Chrome de trabajo, panel) antes. [[2026-11-30-clon-worker-cierra-avisos-resolubles-antes-del-veredicto]]

## Moldes a cambiar
- .claude/skills/clonar-oferta/SKILL.md:249 -> reemplazar "Aviso re..." por: "Antes del VEREDICTO-FINAL: 0 avisos resolubles (borradores CP CEREBRO identificados y descartados, idioma de TODOS los libros medido, relleno borrado, campos visibles del checkout). Via que falla 2 veces = Chrome de trabajo o panel. Aviso resoluble en LANZADA = NO LANZADA."
- .claude/skills/clonar-oferta/SKILL.md:203, lanzar-oferta/SKILL.md:331, modelar-oferta/SKILL.md:69 -> agregar tras "VEREDICTO-FINAL: LANZADA": "(solo con 0 avisos resolubles; si quedan, es NO LANZADA con la lista)".
- herramientas/lanzar-trabajador.ps1:30 (mensaje de retomar) -> sumar "Nunca cierres con AVISO resoluble: resolvelo por otra via."
- Patron viejo para `propagar-regla.py viejo`: "LANZADA.*AVISO" / "queda como aviso".
