---
type: nota
created: 2026-11-30
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-30 (clon S/O JP -> KR, pedido de Franco: ingenieria inversa)"
---
# Ingenieria inversa: clon Sabiduria Oculta Japon -> Corea del Sur (2026-11-30)

## Punto clave
Orden a campana publicada: ~68 min (08:56 -> 10:04 AR); Meta aprobo los 4 anuncios a los 15 min, sin rechazos. 1 corrida `claude -p` (adentro abrio 6 trabajadores), clon-auditor en 2 vueltas y meta-auditor en 1. El chat principal hizo 8 llamadas. El molde SK + sed funciona: hay que repetirlo, con 3 arreglos.

## Razonamiento que llevo al resultado
1. Antes de escribir nada, buscar si ya existia una carpeta KR (no habia) y cual era el ultimo molde aprobado en 1 vuelta y con 1 solo pais: SK, que tambien venia de JP.
2. Clon = skill clonar-oferta. Nunca lanzar-oferta.
3. Tomar el candado con el id del chat y dejar la frase literal de Franco en estado.md. "Para manana" = start 01/12 00:00 Paris.
4. Hacer el worker adaptando el de SK con sed/py: pais, idioma, moneda, fechas, marcas. Encima, 3 decisiones propias de KR: fuentes CJK (pero sin `<wbr>`, porque el coreano usa espacios), KRW sin decimales, y el vigia lo lanza el chat (no el worker).
5. El chat principal no hace trabajo pesado: lanza el worker, espera su notificacion, lee CIERRE-KR y VEREDICTO-FINAL, lanza meta-vigia y libera el candado.

## Errores y costo
- **Start-Process con texto concatenado con `+`** dio error de parametro (1 llamada perdida). Lo que si anduvo: llamar directo `$null | & claude.exe -p ... *> log` con run_in_background del tool.
- **El sed dejo 4 restos de SK** ("voz eslovaca", fecha 11-29) y hubo que hacer una 2da pasada. Grep de restos (pais, idioma, fecha y moneda viejos) en el MISMO comando que el sed.
- **clon-auditor vuelta 1: formato de moneda.** La landing mostraba "253.400 KRW" (estilo europeo) y lo correcto es "₩253,400". Regla: los montos se escriben con el simbolo y el separador de miles del idioma local, nunca con el codigo ISO (`Intl.NumberFormat(locale, currency)` como verdad).
- **duplicar_tienda "sin almacenamiento"**: esperado hasta el plan Unlimited (2026-12-14). crear_tienda funciono sin perder tiempo.
- **Contexto:** el chat llego a ~165k casi solo por el contexto fijo (CLAUDE.md, MEMORY y hooks). Lo propio de la tarea fue poco: orquestar con worker sigue siendo el camino barato.
- **Ruido:** stderr del worker con "Permission allow rule..." (una advertencia de settings, no un error). Ignorarlo; mirar la marca en estado.md.

## Mejoras para el proximo clon
1. Mandar al worker con el formato de moneda local ya escrito (simbolo, separador y decimales; ej. KRW/JPY sin decimales).
2. Sed + grep de restos en un solo paso, con `grep -c` en 0 antes de lanzar.
3. Lanzar siempre con la linea que anduvo (punto de arriba); nunca Start-Process.
4. Barrido previo al auditor: grep del codigo ISO de la moneda en la landing publica = 0.
5. Molde vigente para destinos CJK: `_staging/oferta-sabiduria-oculta-kr/worker-clon.txt`; para el resto, SK.

Relacionado: [[ingenieria-inversa-clon-sabiduria-oculta-sk-2026-11-28]] [[procedimiento-clonar-oferta-otro-mercado]]
