---
type: nota
created: 2026-11-25
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "sesion 2026-11-25, logs de _staging/oferta-sabiduria-oculta-se"
---
# Ingenieria inversa clon Sabiduria Oculta Suecia (2026-11-25)

## Punto clave
De la orden (07:28) a campana ACTIVA programada (08:54) en 86 min, 1 trabajador orquestador + ~16 claude -p. Lo caro no fue el clon: fue la traduccion de libros (Gemini sin cupo por 4 clones en paralelo), 5 vueltas de clon-auditor por una herramienta que le faltaba, y el chat principal inflado por un listado de procesos.

## Que salio bien
- Molde worker-clon.txt del clon JP adaptado con sed: 1 sola orden lanzo todo; el chat solo leyo el cierre.
- Tienda, cobro, UTMIFLOW, landing mobile, libros IA, portadas, 4 A/B, Meta 1-1-4 y vigia: todo en una pasada, meta-auditor 1 vuelta.

## Errores medidos y arreglo
1. Gemini 429 en las 11 claves (~1.100 lineas de 429): 4 clones (SE, DK, FI, NO) traducian a la vez con las mismas claves y el mismo modelo. Arreglo aplicado: traducir-gemini.py rota MODELOS (cada modelo tiene cupo propio; gemini-3.1-flash-lite y gemini-3-flash-preview dieron 200 cuando el resto daba 429). Regla: clones en paralelo = escalonar la traduccion o repartir modelos.
2. Trabajo duplicado: lance 3 traductores Claude mientras el trabajador ya traducia los mismos archivos (parte-02 lo detecto). Regla: antes de lanzar un ayudante, mirar estado.md / procesos del MISMO clon; un solo dueno por tarea.
3. clon-auditor 5 corridas (AC-AC5): marcaba CORREGIR porque no tenia impultienda_listar_tests_ab. Arreglo aplicado: herramienta agregada al agente.
4. Sello del hook no se escribio: la ruta auditoria-clon.md contiene "auditor" y el hook no resolvio la oferta. Regla: el veredicto va a veredicto-clon.md (sin "auditor" en el nombre).
5. Copy de anuncios cambio "PayPal/Apple Pay" por "medios seguros" (desvio del original, regla 62a). Aceptable porque SE no tiene PayPal en Stripe, pero debe ir como aviso, no decidirlo el traductor solo.
6. Anuncios usan avatares.webp de la tienda FR: el manifiesto debe listar URLs de imagenes del ORIGINAL vivo, no de otro clon.
7. Chat principal: listar procesos con CommandLine completo metio ~20k tokens de prompts ajenos. Regla: listar procesos solo con PID + filtro estricto (ej. Where CommandLine -like '*ebook/sv*' | select ProcessId).
8. Swish: no en Stripe (cuenta EE.UU., doc oficial) ni Whop (requiere habilitacion). Suecia queda Stripe con Klarna.

## Mejoras para el proximo clon
- Paso 0: chequear `ps` de traducir-gemini; si hay otro clon traduciendo, arrancar con --modelo distinto.
- Libros: la traduccion es la ruta critica (lanzarla en el minuto 1 ya estaba; ahora con rotacion de modelos).
- Objetivo: <=10 claude -p, 1 vuelta de clon-auditor, chat <60k.
