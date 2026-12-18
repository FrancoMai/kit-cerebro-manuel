# Propuesta aprendiz 2026-12-01: markets-auto no carga bonos y el auditor repite CORREGIR

Accion: UPDATE (markets-auto.prompt.md ya pide bonos en linea 24/27, pero el bot no lo cumple) + ADD leccion. Recurrencia: 1ra vez de la causa (3 CORREGIR seguidos = un solo caso).

## Senal de deteccion
Markets-Auditor da el mismo CORREGIR (bonos sin precio fijo) en 2+ corridas seguidas y markets-auto no cambia nada.

## Causa raiz
El prompt del bot pide "bonos" pero no dice de donde sacarlos ni contra que contar; el bot cuenta solo productos de listar_productos y da por cerrado, y nadie convierte el CORREGIR repetido en un cambio del bot.

## Leccion (04-lecciones/2026-12-01-markets-bot-sin-bonos-auditor-repite.md)
---
type: leccion
created: 2026-12-01
tags: [productos-digitales]
status: aplicada-2026-12-02
moc: moc-productos-digitales
---
# Bot de Markets no carga bonos y el auditor repite CORREGIR
## Punto clave
Un mercado nuevo no esta completo hasta que tiene tantos precios fijos como el mercado hermano mas completo de la misma tienda (bonos incluidos). Si un auditor repite el mismo CORREGIR 2 veces, se corrige el bot/prompt que lo produce, no se vuelve a correr igual.
## Caso (ejemplo)
2026-12-01: BR en tienda Portugal y AO en tienda Brasil quedaron sin valor fijo redondo de bonos; 3 CORREGIR seguidos sin cambio.
## Accion
markets-auto: al crear mercado, copiar la lista de item_id con precio fijo del mercado hermano (impultienda_ver_markets) y cargar cada bono con valor redondo; cierre = precios_fijos nuevo >= hermano. Orquestador: CORREGIR igual 2 veces = parche al bot.

## Linea INDEX (productos-digitales)
- **Mismo CORREGIR de Markets 2 veces o mercado nuevo** -> precios fijos >= mercado hermano (bonos incluidos); CORREGIR repetido = parchar el bot. [[2026-12-01-markets-bot-sin-bonos-auditor-repite]]

## Linea checklist (reglas-de-franco-para-agentes.md)
- 2026-12-01 | markets-auto | Cargar precio fijo redondo de bonos al crear mercado y contar contra el hermano; mismo CORREGIR 2 veces = parchar el bot. [[2026-12-01-markets-bot-sin-bonos-auditor-repite]]

## Parche exacto
~\herramientas\markets-auto.prompt.md, linea 24, reemplazar la frase "Contar al final: ..." por:
"Fuente de la lista: impultienda_ver_markets del mercado hermano con mas precios_fijos en ESTA tienda (sus item_id, bonos incluidos). Cargar todos, bonos con valor redondo en moneda local. Contar al final: precios_fijos del mercado nuevo >= los del hermano; si da menos, nombrar el item_id que falta y cargarlo antes de cerrar."
Orquestador de Markets (markets-auto.ps1): si el informe de markets-auditor del dia anterior trae CORREGIR, pasarlo como entrada al bot en la siguiente corrida.
