# Propuesta aprendiz 2026-12-01: mercado nuevo sin valor de bonos

Accion: UPDATE (no ADD). Amplia la propuesta 2026-11-30-markets-bono-valor-redondo (misma regla, linea 27 de markets-auto.prompt.md). Recurrencia: 2 dias seguidos (11-30 PF/NC y NO; 12-01 BR y AO). Al 3ro = checklist fijo en el prompt del bot, no agente nuevo.

Senal de deteccion: Markets-Auto crea un mercado y reporta "no tengo su valor base en USD" para bonos; el mercado queda con precios fijos pero sin valor_mostrado y el bono sale con conversion no redonda (ej. 9 306 Kz) y total tachado raro.
Causa raiz: la linea 27 del prompt dice "su valor convertido" sin decir DE DONDE sale el valor del bono, y el bot no tiene fuente, asi que lo saltea.

## Parche exacto
- Archivo: ~\herramientas\markets-auto.prompt.md, linea 27. Reemplazar "(su valor convertido, sin centavos raros)" por: "(fuente del valor: el valor_mostrado del bono en el mercado principal de la tienda, o en cualquier mercado que ya lo tenga, via impultienda_ver_markets; si no hay ninguno, el valor del producto bono en impultienda_listar_productos; convertir y redondear. Nunca dejar un bono sin valor_mostrado: 'no tengo valor base' = FALLA, no omision)".
- Linea 24 (conteo): bonos cuentan solo si tienen valor_mostrado cargado.
- Linea 34: cada valor de bono redondo en landing y checkout; uno no redondo = FALLA y se corrige antes de cerrar.

## Leccion (UPDATE de la de 11-30, cuerpo final)
---
type: leccion
created: 2026-12-01
tags: [productos-digitales]
status: aplicada-2026-12-02
moc: moc-productos-digitales
---
# Mercado nuevo: el bono toma su valor del mercado principal y va redondo
## Punto clave
Al crear un mercado, el valor_mostrado de cada bono se copia del mercado principal (o de otro mercado que lo tenga), se convierte y se redondea. Faltar el valor base no es motivo para saltearlo. Ejemplo: 2 dias seguidos quedaron bonos sin valor y totales tachados raros.
Accion: leer valor_mostrado en ver_markets antes de crear; cargar con precio_por_pais; verificar cada bono redondo en el checkout del pais.

## Linea de INDEX
- **Estas por crear un mercado de Markets en una tienda** -> cada bono lleva valor_mostrado redondo copiado del mercado principal y convertido; "sin valor base" = FALLA. [[2026-11-30-markets-bono-valor-redondo]]

## Linea de checklist
- 2026-12-01 | markets-auto | Al crear mercado, copia el valor_mostrado de cada bono del mercado principal, convertilo redondo y verificalo en el checkout; nunca lo saltees. [[2026-11-30-markets-bono-valor-redondo]]

## Agregado (vuelta 2, 2026-12-01)
- Senal extra: el auditor pidio lo mismo en vuelta 1 y 2; el bot no lee la LISTA PARA EL BOT del auditor para bonos.
- Parche extra en markets-auto.prompt.md (inicio): "Antes de crear, lee la LISTA PARA EL BOT del ultimo informe del auditor y cumple cada item, bonos incluidos."
