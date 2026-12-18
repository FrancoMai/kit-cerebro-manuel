---
type: leccion
created: 2026-11-04
tags: [productos-digitales]
status: activa
recurrencias: 1
validada: 2026-11-04
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-11-04"
---

# El Chrome de trabajo puede estar en otra cuenta de Impultienda que el conector

## Punto clave
- Antes de una compra o cambio de plan en el panel, abrir la tienda del conector (`/dashboard/<subdominio>`) y comprobar que carga; si redirige al panel general, es otra cuenta. - Si es otra cuenta, no comprar: login es de Franco, informarlo como dato.


## Qué pasó
Franco autorizó comprar upsells extra y dijo "hacelo con el Chrome de trabajo". El navegador estaba logueado en una cuenta con 5 tiendas y renovación el 2 de diciembre; el conector ve 3 tiendas y renovación el 14 de diciembre. Comprar ahí habría cobrado a la cuenta equivocada.

## Cómo evitar
- Antes de una compra o cambio de plan en el panel, abrir la tienda del conector (`/dashboard/<subdominio>`) y comprobar que carga; si redirige al panel general, es otra cuenta.
- Si es otra cuenta, no comprar: login es de Franco, informarlo como dato.

## Señal de detección
- **Estás por comprar o cambiar el plan desde el navegador → detente: confirmá que la tienda del conector abre en esa sesión.**
