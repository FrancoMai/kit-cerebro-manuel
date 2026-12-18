# Propuesta aprendiz 2026-11-29: hook de garantias lee la correccion de ESTE chat

Accion: NOOP de leccion (no hay error de landing en este chat). Solo parche de herramienta.

## Senal de deteccion
El hook pide llamar al aprendiz por una frase de Franco que no aparece en el chat actual (venia de otro chat).

## Causa raiz
`correccion-pendiente.json` es UN archivo global sin session_id: modo_prompt de un chat lo escribe y modo_prompt/modo_stop de cualquier otro chat lo lee.

## Parche exacto (herramientas/hook-garantias-agentes.py; no editado por el aprendiz)
1. modo_prompt, linea 130-131: guardar `{"prompt": p[:300], "session_id": d.get("session_id",""), "ts": ahora()}`.
2. modo_prompt linea 132 y modo_stop linea 167: tras `pend = leer(...)`, si `pend.get("session_id")` existe y es distinto de `d.get("session_id")`, tratar como `pend = None` (no inyectar contexto, no frenar).
3. Mejor aun: nombre por sesion `correccion-pendiente-<session_id>.json` (borrar() igual por sesion). Las viejas sin session_id: ignorarlas.
4. Prueba: 2 chats; corregir en A; en B el Stop no debe frenar ni el prompt citar la frase de A.

## Linea de checklist (<=220)
2026-11-29 | hooks | Todo estado pendiente que escribe un hook lleva session_id y solo lo lee la misma sesion; nunca un archivo global compartido entre chats.

## INDEX / registro-pruebas
No aplica.
