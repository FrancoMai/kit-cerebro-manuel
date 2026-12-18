---
type: leccion
created: 2026-11-09
tags: [ofertas]
status: activa
recurrencias: 2
validada: 2026-11-09
moc: moc-productos-digitales
source: "yo, sesion 2026-11-09 (correccion de Franco sobre la landing del pan sin gluten PL)"
---

# Landing mostrada en capturas por partes: entregar HTML local que abre entera

## Punto clave
Para mostrarle una landing a Franco no se mandan capturas por partes: se entrega un HTML simple que abre entero en su navegador local. Las capturas gastan muchos tokens y no dejan verla completa. Vale para cualquier landing o pieza web que haya que revisar.

## Reflexion
- **Que paso:** la landing del pan sin gluten PL se mostro con capturas de pantalla troceadas. Franco no pudo verla entera y el chat se llenó de imagenes.
- **Causa raiz:** se eligio el formato de evidencia (captura) por costumbre de verificacion, sin mirar el costo ni la forma en que Franco la iba a revisar.
- **Regla:** la landing se entrega como un unico archivo HTML (landing.html, con sus imagenes ya integradas o referenciadas en la misma carpeta) que Franco abre con doble clic. Se le pasa la ruta absoluta en una linea. Nada de capturas troceadas en el chat.
- **Ampliacion (Franco, 2026-11-09):** siempre pasarle la URL directa (file:///~/cerebro/_staging/<oferta>/landing/<version>/landing.html), porque no tiene otra forma de llegar. Siempre, en cada entrega.
- **Ampliacion 2 (Franco, 2026-11-09, recurrencia 3):** no alcanza con pasar el enlace: ABRIRLA directo en Edge con `Start-Process msedge "file:///..."` en cada entrega, despues de que los auditores pasaron.
- **Verificacion:** la verificacion la hago yo por artefacto (que el archivo exista, que las imagenes carguen, que la paleta y el conteo de img por seccion esten bien), no mostrando capturas a Franco.
- **Senal de deteccion:** vas a mostrar una landing o pieza web a Franco con capturas de pantalla, o a pedirle que la mire en partes → detente: genera el HTML local y pasale la ruta.

Relacionado: [[2026-11-09-landing-sin-imagenes-en-beneficios-bonos-ni-portada-en-precio]], [[2026-11-07-capturas-png-completas-queman-contexto]].
