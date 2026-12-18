---
type: nota
created: 2026-11-28
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-28 (clon S/O JP -> Argentina)"
---
# Ingenieria inversa: clon Sabiduria Oculta Argentina 2026-11-28

## Punto clave
Orden 08:39 -> campana ACTIVA 10:02 (~83 min) con 1 sola corrida `claude -p` y APROBAR en la 1ra vuelta. Pero se entrego con 3 cabos sueltos que Franco tuvo que marcar: el vigia murio con el worker (no hubo aviso de anuncios activos), mobile SIN VERIFICAR por Firecrawl sin creditos, y una rama del funnel distinta del original dejada como AVISO. Mas 2 precios con centavos. Regla: el clon se entrega con CERO "SIN VERIFICAR" y CERO "AVISO resoluble".

## Lo que salio bien (repetir)
- Molde `_staging/oferta-sabiduria-oculta-ar/worker-clon.txt` (copia del de IL): 1 worker, auditores dentro, marcas en estado.md.
- Paso manual de Franco (Mercado Pago) resuelto sin frenar: el worker escribe `PASO-FRANCO-MP: <link>` apenas existe la tienda, el chat espera esa marca con `until grep` y se la pasa a Franco; el worker sigue y solo activa cuando `estado_pasarela` da operativa.
- Cambio de orden a mitad (Transferencia) llego bien: linea `CAMBIO DE ORDEN` en estado.md y el worker la respeto (leccion IL aplicada).
- Pais de habla hispana: los libros I-II YA existen en espanol original (Descargas, Activos/Sabiduria Oculta): 0 traduccion, 0 Gemini. Buscar antes de traducir.
- Original sin voz (solo musica): no se agrega voz.

## Errores y causa raiz
1. **Vigia muerto**: se lanzo con Agent dentro del worker; al terminar el proceso murio. Fix: el worker escribe LISTO-ANUNCIOS, el chat principal lanza meta-vigia y espera `ADS-<PAIS>` (UPDATE en [[2026-11-24-tras-lanzar-agente-vigila-aprobacion-cada-15-min]]).
2. **Cierre con SIN VERIFICAR/AVISO**: el worker no roto Firecrawl (regla FIRECRAWL ya lo exigia) y dejo el funnel como AVISO aunque el panel por Chrome de trabajo lo resolvia (el 2do worker lo hizo en minutos). Ya cubierto por [[2026-11-24-controles-sin-verificar-los-cierra-el-orquestador]]: falta que el worker lo cumpla -> grep `SIN VERIFICAR|AVISO` en estado.md antes de escribir AUDITORES OK; si hay algo resoluble, se resuelve.
3. **Precios con centavos en post-compra**: Impultienda guarda la oferta como % sobre la referencia (tachado del producto o su precio, segun como se creo la oferta) con 2 decimales; un precio_final redondo vuelve a dar centavos. Fix: elegir precio base/tachado y % que den entero (ej. 68.000 x 17,5% = 11.900; 16.800 x 87,5% = 14.700). Script de 3 lineas para buscar la combinacion. Chequeo al cierre: ver_postcompra sin decimales en `precio_que_ve_el_comprador`.
4. **Funnel recreado distinto**: crear_tienda (sin espacio para duplicar) obliga a rearmar ramas; el conector no cambia ramas sin borrar. Ir directo al panel en la 1ra vuelta.

## Mejoras para el proximo clon (calidad, velocidad, tokens)
- Prompt del worker: sumar (a) "no lances meta-vigia; escribi LISTO-ANUNCIOS", (b) "antes de cerrar: grep SIN VERIFICAR|AVISO = 0 o justificado", (c) "Firecrawl sin creditos = firecrawl-rotar.py y seguir", (d) "ver_postcompra: 0 precios con decimales".
- Chat principal: 2 `until grep` en segundo plano (paso de Franco y ADS-<PAIS>), nada mas; no releer logs largos.
- El hook de aprendiz se disparo 3 veces seguidas por la misma correccion: 1 llamada a aprendiz alcanza; si el hook insiste, es el hook (ver herramientas/hook-garantias-agentes.py, marca correccion-pendiente.json).
- Este chat llego a ~185k: por las cargas de schemas y una lectura de ver_postcompra/listar_productos completas. Para un ajuste puntual, pedir al worker en vez de leer catalogos enteros desde el chat.

## Razonamiento que sirvio
- "Lo que el original no tiene no se agrega" (voz) y "lo que Franco cambia a proposito no es falla" (Transferencia): el original manda salvo orden escrita de Franco.
- Ante una herramienta que redondea mal, cambiar la variable que si controlo (precio base) en vez de reintentar la misma llamada.
