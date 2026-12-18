---
type: analisis
created: 2026-12-13
tags: [cerebro-ia]
status: activo
moc: pendiente
source: rutina Cerebro-Cuello-Botella (lectura de avisos.jsonl, ordenes.jsonl, bloqueos.jsonl, pendientes-chats.json, logs, diario 7 dias)
---
# Cuello de botella semanal 2026-12-13 (ventana 06-13/12)

## Punto clave
El cuello n.1 no es Franco: es el ruido de las alarmas del vigilante (315 de 345 avisos son alarmas, 188 son una sola: respaldo de cuentas Meta atrasado) y los trabajadores que se traban o quedan quietos (18 avisos). Lo que de verdad le queda a Franco es poco (24 pendientes de chat, todos cerrados); lo caro son los reintentos de las maquinas y el trabajo de evaluacion/pruebas que llena la cola de ordenes.

## 1. Donde se va el tiempo
**Franco** (fuente: _staging/torre/ordenes.jsonl, pendientes-chats.json, avisos.jsonl):
- 420 ordenes en 7 dias (pico 12/12: 202; 11/12: 111; 10/12: 86). 45 son /orden o /aprende directas; 6 son "ya recargue APIMart, segui donde lo dejaste" (corte por credito); 5 son "Franco no responde preguntas (regla 75)" (el sistema ya le contesta solo).
- 24 pendientes de chat en la torre, 24 cerrados, 0 abiertos.
- 2 avisos espera-franco por oferta (dulces GR, galletas CZ, dulces RO).
**Maquinas**:
- 51 ordenes de prueba de Claude in Chrome y 51 "prueba del set de evaluacion" + 43 "tarea automatica solo LECTURA" + 16 "juez de evaluacion": cerca de 160 de las 420 ordenes son pruebas/mediciones (regla MEJORA COMPROBADA), no negocio.
- Trabajadores: 4 caidos sin VEREDICTO-FINAL, 8 quietos, 6 trabados (avisos.jsonl 09/12-13/12).
- tareas-ejecutable.py: 34 TimeoutExpired en Get-ScheduledTask (herramientas/logs/tareas-ejecutable.log, ultimo 13/12 00:06).

## 2. Problemas repetidos (7 dias)
| Problema | Veces | Fuente |
|---|---|---|
| Respaldo de cuentas Meta atrasado (>36 h) | 188 alarmas (11/12 20:54 a 12/12 12:29); log: "Please reduce the amount of data" en creativos | avisos.jsonl, logs/respaldo-cp.log |
| Respuestas de Franco sin procesar en la torre | 67 alarmas, todas 10/12 09:50-16:29 | avisos.jsonl |
| telegram-escucha error de red/timeout/502 | ~1260 lineas | logs/telegram-escucha.log |
| Trabajador quiso tocar reglas (hook lo bloqueo) | 15 (11 de pesebre-crochet) | avisos.jsonl; bloqueos.jsonl: 3 |
| Orden sin dueno | 10 | avisos.jsonl |
| Cosas de Franco sin guardar >N horas | 7 | avisos.jsonl |
| tareas-ejecutable TimeoutExpired | 34 | logs/tareas-ejecutable.log |
| Trabajador quieto / trabado / caido | 8 / 6 / 4 | avisos.jsonl |
| Analista diario sin recolector (13/12 03:30) | 1 (y "memoria sin cambios" 12/12) | logs/analista-diario.log |
| Ampliacion de idioma: 8 anuncios con error de revision y permisos de pagina (cod 1487194) | 1 corrida | logs/ampliacion-idioma.log |

## 3. Cuello de botella n.1
**Alarmas repetidas y reintentos de maquinas, no decisiones de Franco.** 315 de 345 avisos (91 %) son alarmas del vigilante; 188 (54 %) son la misma (respaldo de cuentas) y se repitieron cada ~5 min durante 15 h porque el respaldo fallo por pedir demasiados datos de creativos a la API de Meta. Esto tapa las alarmas utiles (trabajador caido/trabado: 18) y alimenta ordenes de reparacion. Segundo: ~38 % de las ordenes son pruebas de evaluacion, que compiten por el mismo cupo de sesiones que las ofertas.

## 4. Temas que faltan en el cerebro (preguntas repetidas sin nota/skill)
1. Como pedir creativos a Meta en lotes chicos para el respaldo (error "reduce the amount of data") y como degradar sin alarmar.
2. Como se distingue una alarma real de una que se repite: regla de deduplicacion/enfriamiento por tipo de alarma en el vigilante (hoy 188 iguales).
3. Permisos de pagina para el usuario del sistema "Claude 2.0" (Good Living Today, cod 1487194) y como se reasigna sin pedirle a Franco.

## 5. Accion de esta semana
**Quien/que:** el gerente (Cerebro-Gerente-Vigilante) agrega enfriamiento a las alarmas repetidas (mismo texto: maximo 1 cada 6 h, con contador "x188") y se arregla respaldo-cp.py para pedir creativos por lotes de 25.
**Criterio de terminado:** en 7 dias (hasta 20/12) las alarmas bajan de 315 a menos de 60, ningun aviso identico se repite mas de 4 veces, y logs/respaldo-cp.log no tiene "reduce the amount of data".
