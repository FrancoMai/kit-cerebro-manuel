# Propuesta aprendiz 2026-12-02: un clon no se cierra con avisos verificables
Accion: UPDATE (leccion 2026-11-30-clon-worker-cierra-avisos-resolubles-antes-del-veredicto + su linea de INDEX). Recurrencia: 3ra (AR 11-28, UA 11-30, GB-CA 12-02) = checklist dentro de skill clonar-oferta y prompts de trabajador, no agente nuevo.

## Senal de deteccion
Worker u orquestador de clon por escribir VEREDICTO-FINAL con "SIN VERIFICAR" o "AVISO" sobre borradores Meta, idioma de libros extra o bonos de relleno.

## Causa raiz
La skill clonar-oferta (linea 259) y los prompts S/MT autorizan "AVISO con el conteo" cuando una via falla, en vez de mandar la via alternativa que si mide.

## Leccion (UPDATE del archivo existente, reemplaza Punto clave)
---
type: leccion
created: 2026-11-30
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "Franco, sesion 2026-12-02 (clon GB-CA); Claude 2026-11-30 (clon UA)"
---
# El clon no se cierra con avisos verificables
## Punto clave
3 clones seguidos cerraron LANZADA con avisos que se podian medir. Un aviso verificable no es aviso: es trabajo pendiente. Antes de VEREDICTO-FINAL: (1) borradores = contar en el Administrador por Chrome de trabajo (boton "Revisar y publicar" sin cambios; Graph no los lista) y descartar los de esta creacion; (2) TODOS los libros IA extra: bajar cada PDF por su URL de entrega y medir idioma con pypdf; (3) relleno de crear/duplicar_tienda: borrar y verificar con listar_productos (no con el panel); (4) checkout: campos VISIBLES ?country=XX.
## Accion
Si una via no mide, se usa la otra (Chrome, pypdf, listar_productos). Solo borradores de OTRO chat pueden quedar, con id. Caso: GB-CA 2026-12-02 (8 cambios sin publicar, 13 libros sin medir, bonos 771df22f/09c99755 vivos).

## Linea de INDEX (reemplaza la linea 165)
- **Clon por cerrar con AVISO** -> medir: borradores por Chrome, cada PDF extra con pypdf, relleno con listar_productos, checkout visible [[2026-11-30-clon-worker-cierra-avisos-resolubles-antes-del-veredicto]]

## Linea de checklist (<=220)
- 2026-12-02 | clonar-oferta | Sin avisos medibles: borradores por Chrome, PDF con pypdf, relleno con listar_productos [[2026-11-30-clon-worker-cierra-avisos-resolubles-antes-del-veredicto]]

## Moldes a cambiar
(buscado con `propagar-regla.py buscar "SIN VERIFICAR"` + grep borrador/pypdf/relleno en la skill)
1. `.claude/skills/clonar-oferta/SKILL.md` linea 259 (CONTRADICE): reemplazar por:
   `- **Borradores en CP CEREBRO:** Graph no los lista: contarlos en el Administrador por Chrome de trabajo ("Revisar y publicar" sin cambios) y descartar los de esta creacion. Solo los de otro chat quedan, con id.`
2. Misma skill linea 235: reemplazar "medir idioma de 1 PDF" por:
   `- **Libros IA: medir idioma de TODOS los PDF extra** (URL de entrega + pypdf) antes del auditor y del VEREDICTO; sin medir = no se cierra.`
3. Misma skill linea 248: agregar al final: `Relleno se verifica con listar_productos (el panel dice 0/5 y el conector los sigue teniendo). Lo mismo borradores (Chrome) y PDF (pypdf).`
4. Misma skill linea 214: agregar: `Borradores Meta, idioma de libros y relleno nunca van como AVISO: se miden por la via alternativa.`
5. Plantillas de prompt de trabajador S y MT (las que la skill usa para generar `_staging/<oferta>/prompt-S.txt` y `prompt-MT.txt`): agregar antes de "VEREDICTO-FINAL": `Prohibido cerrar con SIN VERIFICAR/AVISO sobre borradores (contalos por Chrome de trabajo, turnos.py), idioma de PDF (pypdf a cada uno) o relleno (listar_productos).`
6. `.claude/agents/clon-auditor.md` linea 38: agregar `Cada PDF de libro IA extra se mide con pypdf; uno sin medir = CORREGIR, no AVISO.`
7. `.claude/agents/meta-auditor.md` linea 42: agregar `Borradores: SIN VERIFICAR no vale; contar por Chrome de trabajo (Revisar y publicar).`
Patron viejo para `propagar-regla.py viejo`: `"AVISO con el conteo|medir idioma de 1 PDF"` -> vigente: "borradores por Chrome; todos los PDF con pypdf".
