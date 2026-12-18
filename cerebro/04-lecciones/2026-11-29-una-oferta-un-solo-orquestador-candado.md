---
type: leccion
created: 2026-11-29
tags: [cerebro-ia, productos-digitales]
status: activa
moc: moc-cerebro-ia
validada: 2026-11-29
---
# Una oferta, un solo orquestador (candado por carpeta)

## Punto clave
Un trabajador `claude -p` que se compacta retoma por lo que ve en disco. Si su prompt dice "crea/renombra la carpeta" y hay otra oferta-* reciente, puede adoptarla y armar la oferta de OTRO chat. Candado DUENO.txt por carpeta + carpeta fija en el prompt.

## Que paso
2026-11-28: chat A pidio modelar la oferta del bebe (BR, pagina 2046...); chat B la Biblia en Comic. El trabajador de A hizo el espia del bebe, se compacto y siguio sobre _staging/oferta-biblia-en-comic: landing pisada, pixel duplicado, ebook doble, y la oferta del bebe nunca se armo.

## Regla
1. El chat crea la carpeta y la pone FIJA en el prompt del trabajador, con el link de Franco.
2. `candado-oferta.py tomar` al arrancar; OCUPADA = no trabajar.
3. `candado-oferta.py verificar` tras compactar y antes de escribir.
4. Prohibido elegir carpeta por "la mas reciente" o leer otra oferta-*.

## Actualizacion 2026-11-29 (auditoria del candado)
- Causa raiz medida: el prompt del trabajador del bebe decia "crea/renombra _staging/oferta-<slug-del-nombre>" (carpeta elegida tarde); el trabajador murio, el orquestador escribio ruta.txt = oferta-biblia-en-comic y el worker2 "continuo" la Biblia. Ademas otro chat (cerebro-10) armaba la Biblia: dos landings en la misma tienda.
- El candado v2 no frenaba nada de eso: DUENO.txt de la Biblia sin v=2 (ignorado), solo Write/Edit (los trabajadores escriben por Bash), sin tiendas de Impultienda, vencia a 24 h, y los alias inventados (bebezen-m1) bloqueaban al propio chat dueno.
- v3: hook en Read/Bash/PowerShell/Write/Edit/Impultienda, cualquier version, 72 h, sesion real + alias, comandos mia/tienda/liberar. 11/11 casos probados.
