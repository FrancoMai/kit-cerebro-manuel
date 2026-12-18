---
type: leccion
created: 2026-12-09
tags: [cerebro-ia]
source: "yo, sesion 2026-12-09 (Franco corrigio dos veces en chats distintos: 'hace todo vos, te corresponde y tenes el permiso')"
status: activa
recurrencias: 2
moc: moc-cerebro-ia
---

# Lo que Claude puede hacer no se le pide a Franco

## Punto clave
Antes de cerrar un lanzamiento con "necesito esto de vos", revisar cada pedido contra las reglas: si una regla dice que lo hace Claude (token CAPI = regla 23, conectar pasarela, Clarity, Utmiflow), se hace. A Franco solo se le pide lo imposible para Claude (su login con contrasena), en una linea y todo junto.

## Que paso
El 09/12 (~19:00 AR) dos chats cerraron ofertas con pasos para Franco: uno le pidio cargar el token CAPI por un link y conectar Utmiflow; otro, entrar a Impultienda y conectar Stripe en una tienda. Franco respondio en ambos "hace todo vos, te corresponde y tenes el permiso". Tras eso, Claude cargo el token CAPI solo (regla 23 ya lo decia) y los trabajadores se relanzaron para conectar Stripe/Clarity/Utmiflow sin pedirle nada. Lo unico que sí era suyo: iniciar sesion en Impultienda en el Chrome de trabajo.

## Por que paso
Se tomo "el Chrome no tiene sesion" como bloqueo de todo, sin separar que pasos dependian de la sesion y cuales tenian via propia (API, conector, regla 23).

## Como evitar
1. Listar cada pendiente y, por cada uno, buscar la via automatica (regla 48) y la regla que dice quien lo hace.
2. Hacer todo lo que tiene via; recien despues, pedir el login como UN paso.
3. Con el login hecho, terminar todo y avisar "listo" verificado (regla 76).

## Senal de deteccion
Estas por escribir "Necesito esto de vos" o "quedan cosas que solo podes hacer vos" -> detente: cada item tiene regla o via propia? Si si, hacelo.
