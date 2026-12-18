SENAL: Claude afirmo "el checkout pide direccion/ciudad/CP" leyendo texto de un scrape (los campos estaban ocultos 0x0) y repitio en varios chats un dato de estado de un conector ("verificacion vencida") que Franco ya declaro irrelevante. Ademas, reglas nuevas en CLAUDE.md duplicaban existentes.

CAUSA RAIZ: se tomo un proxy (texto del HTML, estado reportado por una API) como hecho, sin medir lo que ve el usuario ni contrastar con lo que Franco ya dijo ni con las reglas ya escritas.

ACCION: UPDATE/ADD (nueva, sin match en consultar-cerebro). Recurrencia: refuerza regla 9 (artefacto, no proxy); 2 casos hoy, no es 3er strike.

--- LECCION (archivo 04-lecciones/2026-11-26-medir-visibilidad-real-y-no-repetir-estado-descartado.md) ---
---
type: leccion
created: 2026-11-26
tags: [cerebro-ia, productos-digitales]
status: activa
moc: pendiente
---
# Medir visibilidad real y no repetir lo que Franco descarto

## Punto clave
Que un campo exista en el HTML no significa que el cliente lo vea: puede estar oculto (0x0, display:none). Y un dato de estado de un conector que Franco declaro irrelevante no se repite como problema.

## Accion
1. Antes de afirmar que un checkout o pagina pide un campo: medir tamano y display real (DOM/captura del checkout real, no el texto del scrape). Oculto = no se pide.
2. Si Franco dijo "esto esta bien / no lo menciones", se guarda y no se vuelve a nombrar como pendiente ni riesgo, en ningun chat.
3. Antes de escribir una regla en CLAUDE.md: grep de 3 palabras en CLAUDE.md; si existe, se actualiza en el mismo lugar y el cambio se anota en claude-md-texto-movido-2026-11-19.md (Cambios de reglas), nunca duplicar.

--- LINEA DE INDEX (len 213) ---
- [cerebro-ia] Estas por afirmar que un checkout/pagina pide un campo, o por repetir un dato de estado de un conector -> medi visibilidad real (tamano/display); no repitas lo que Franco descarto; grep CLAUDE.md antes de escribir reglas [[2026-11-26-medir-visibilidad-real-y-no-repetir-estado-descartado]]

--- LINEA DE CHECKLIST (len ~200) ---
2026-11-26 | todos los agentes | Medi tamano/display real antes de afirmar que una pagina pide un campo; no repitas estados que Franco descarto; grep CLAUDE.md antes de crear regla | [[2026-11-26-medir-visibilidad-real-y-no-repetir-estado-descartado]]

PARCHE a agentes/skills: ninguno (CLAUDE.md ya actualizado por Claude principal).
Registro de pruebas Meta: no aplica.
