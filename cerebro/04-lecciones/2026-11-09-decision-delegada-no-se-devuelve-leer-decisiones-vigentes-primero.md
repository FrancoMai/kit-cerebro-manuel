---
type: leccion
created: 2026-11-09
tags: [cerebro-ia, ofertas]
status: activa
recurrencias: 1
validada: 2026-11-09
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-09 (correccion de Franco en la auditoria del cerebro)"
---

# Una decision ya delegada no se devuelve a Franco: leer lo vigente (metodo de Luca D1-D29) antes de decir "queda para tu decision"

## Punto clave
Claude detecto una contradiccion (regla 10/24 "precio es del dueno" vs lanzar-oferta "precio lo decide Claude, regla 25") y se la devolvio a Franco. Pero Franco ya la habia resuelto: el cerebro vigente es el del metodo de Luca (2026-10-29) y los PRECIOS los fija siempre Claude, solo, con D5. Ademas, los margenes de error deben tender a cero: "limite honesto" no es excusa.

## Reflexion
- **Causa raiz:** ante una contradiccion entre reglas viejas (kit de Lautaro) y nuevas (metodo de Luca), Claude no contrasto contra `02-notas/decisiones-oferta-franco-2026-10-29.md` ni contra la capa vigente; trato la regla vieja como igual de valida y devolvio la decision. Al restaurar cosas perdidas se guio por lo viejo en vez de por la vision vigente.
- **Senal:** vas a escribir "queda para tu decision", "decide vos" o "limite honesto" sobre precio, estructura, modelo o validadores; o dos reglas se contradicen y una viene del kit original.
- **Accion:** (1) Grep en decisiones-oferta-franco-2026-10-29 (D1-D29), CLAUDE.md "Vigentes" y reglas-de-franco-para-agentes ANTES de consultar. (2) Si la vigente ya cubre el caso, aplicala y corregi la regla vieja (no la dejes en conflicto). (3) Al restaurar algo perdido, guiate por el metodo vigente, no vuelvas atras. (4) Precios: los fija Claude con D5 (moneda local, ~19,90 EUR oeste de Europa, ~27 USD EE.UU., piso 17,99 USD este (Franco 2026-12-02; precio fijado por Franco en el pedido manda); -75%, tachado = precio/0,25), se registran en el diario, sin pedir OK. (5) Un fallo o riesgo se resuelve o se reduce a cero, no se declara "limite".
- **Modelo por defecto:** settings.json = haiku (Franco, 2026-11-09).
