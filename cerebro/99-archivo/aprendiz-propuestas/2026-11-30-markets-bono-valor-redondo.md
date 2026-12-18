# Propuesta aprendiz 2026-11-30: bono con valor no redondo al crear mercado

Accion: UPDATE (no ADD). La regla ya existe en herramientas/markets-auto.prompt.md linea 27 ("BONOS: cargar valor_mostrado redondo"). El bot no la cumplio: falta un control de salida que lo detecte.

Senal de deteccion: mercado nuevo creado por Markets-Auto y la landing/checkout del pais muestra el valor del bono con decimales o cifra rara (ej. 22,799 FCFP; 2,388 kr).
Causa raiz: la verificacion final (paso firecrawl, linea 34) solo exige redondo en principal y total tachado, no en cada valor de bono, asi que el olvido del bono pasa sin falla.

## Parche exacto
- Archivo: ~\herramientas\markets-auto.prompt.md, linea 34 (verificacion). Agregar al final de "Tiene que verse:": "y cada valor de bono en moneda local redondo (sin centavos ni miles raros); un bono no redondo = FALLA y se corrige con valor_mostrado antes de cerrar."
- Linea 24 (conteo): dejar explicito "bonos = filas con valor_mostrado cargado, no solo precio".

## Leccion (si el auditor pide guardarla)
---
type: leccion
created: 2026-11-30
tags: [productos-digitales]
status: aplicada-2026-12-02
moc: moc-productos-digitales
---
# Al crear mercado, el bono tambien lleva valor fijo redondo
## Punto clave
Crear un mercado de Markets no termina con principal y bumps: el valor mostrado de cada bono sale convertido (no redondo) si no se carga a mano. Se verifica en la landing del pais cada bono, no solo el precio.
Accion: impultienda_precio_por_pais con valor_mostrado redondo por bono; verificar con firecrawl ?country=XX que todo valor de bono sea redondo. Ejemplo: mercados XPF y NOK del 2026-11-30.

## Linea de INDEX
- **Estas por crear o revisar un mercado de Markets** -> cada bono con valor_mostrado redondo en moneda local y verificado en la landing del pais; principal y bumps solos no alcanzan. [[2026-11-30-markets-bono-valor-fijo-redondo]]

## Linea de checklist (<=220)
- 2026-11-30 | markets-auto | Al crear mercado, carga valor_mostrado redondo de cada bono y verifica en la landing del pais que ningun valor de bono salga convertido. [[2026-11-30-markets-bono-valor-fijo-redondo]]

Recurrencia: 1ra vez registrada de esta causa (no 3 strikes).
