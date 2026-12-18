---
type: leccion
created: 2026-11-30
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "Claude, sesion 2026-11-30"
---
# El worker del clon cierra los avisos resolubles antes del veredicto
## Punto clave
Clon UA: el worker dio LANZADA con 2 avisos ("checkout pide direccion", "3 bonos de relleno") y hubo que lanzar otra corrida. Uno era falso (campos ocultos en el HTML) y el otro se arreglaba por panel en minutos. Regla: antes de VEREDICTO-FINAL el worker mide campos VISIBLES del checkout ?country=XX y borra los bonos de relleno de duplicar_tienda; aviso no medido no se reporta.
[[ingenieria-inversa-clon-sabiduria-oculta-ua-2026-11-30]]
