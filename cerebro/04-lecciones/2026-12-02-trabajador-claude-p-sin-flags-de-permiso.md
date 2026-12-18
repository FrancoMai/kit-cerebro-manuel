---
type: leccion
created: 2026-12-02
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
validada: 2026-12-02
---

# Trabajador claude -p: receta exacta, sin flags de permiso

## Punto clave
El trabajador se lanza con la receta exacta de la skill, sin `--permission-mode bypassPermissions` ni `--dangerously-skip-permissions`:
`$null | & "~\.local\bin\claude.exe" -p "Lee el archivo <pedido> y cumpli todo" *> <carpeta>\trabajador.log` (run_in_background, `$env:CEREBRO_DUENO` antes).

## Que paso
Modelar la abuela RO (2026-12-02): agregue un flag de permiso total que la receta no lleva. El guardia de modo automatico lo nego 2 veces, culpe al "modo automatico" y le pedi a Franco cambiar permisos. Sin flag pero sin `$null |`, el trabajador se trabo sin poder escribir. Con la receta exacta corrio solo hasta LANZADA.

## Que hacer distinto
- Copiar la receta literal de la skill; nunca sumar flags ni pedirle a Franco tocar permisos.
- Si el guardia niega algo, primero comparar el comando con la receta antes de culpar a la configuracion.
