# Propuesta aprendiz 2026-11-29: aviso de hook de otro chat
Accion: UPDATE de [[2026-11-29-estado-de-hook-por-sesion-y-desinstalar-entero]] (INDEX linea 151). Recurrencia: 2da (misma causa: estado comun entre chats).
Senal: un aviso de hook cita una frase de Franco que este chat no recibio.
Causa raiz: el hook guardaba la correccion en un archivo comun (sin session_id) y la inyectaba en todos los chats.
Punto clave (agregar): aviso de hook con texto de Franco que no es de ESTE chat = no se usa ni se le menciona a Franco. Todo archivo de marca de hooks va por session_id; sin id = sin marca (nunca "sin-sesion" comun). Probar: A recibe, B no.
INDEX L151: - **Chat frenado o con correccion de otro chat, o ECONNREFUSED** -> marca de hook por session_id; aviso ajeno se ignora; desinstalar entero [[2026-11-29-estado-de-hook-por-sesion-y-desinstalar-entero]]
Checklist (2026-11-29, todo hook y todo chat): Aviso de hook con texto de Franco que no es de este chat: ignoralo y no lo menciones; toda marca de hook va por session_id, sin id no se marca.
