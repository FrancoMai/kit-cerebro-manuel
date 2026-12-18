---
type: ficha-regla
created: 2026-12-11
version: 2026-12-11
tags: [cerebro-ia]
status: activa
moc: pendiente
source: "CLAUDE.md vigente, literal (generar-fichas.py v2); texto largo en [[claude-md-texto-completo-2026-12-11]]"
aliases: [Ficha Oferta, promesa, precios y ticket]
---
# Ficha de reglas: Oferta, promesa, precios y ticket

## Punto clave
Reglas operativas de oferta, promesa, precios y ticket, LITERAL de CLAUDE.md; cada regla vive en UNA sola ficha. Manda lo vigente.
Cambiar una regla = CLAUDE.md + su ficha (propagar-regla.py). Historia y texto largo: [[claude-md-texto-completo-2026-12-11]].

## Reglas

### Vigentes (2026-10-31): leer esto primero
- NOMBRE Y PROMESA (Franco, 2026-11-20): nombre exacto y promesa de Franco (sin promesa = nombre), literales en todo; prohibido acortar o inventar. Excepcion (2026-12-02): en la landing la promesa suma un plazo si Franco no lo dio. [[2026-11-19-nombre-del-producto-es-el-que-dio-franco]]
- PRECIOS (Franco, 2026-11-09): los fija Claude sin pedir OK, metodo de Luca (D5: moneda local, ~19,90 EUR oeste de Europa, ~27 USD EE.UU., piso 17,99 USD; tachado = precio/0,25); van al diario. Clones: precio del original vivo (2026-11-28), piso 19,99 USD si es ganadora.
- REDONDEO (Franco, 2026-12-11): precio local de front, clones, bumps y adicionales = convertir y redondear SIEMPRE HACIA ARRIBA en moneda local (nunca bajar del piso; ej. 49,3 -> 50, no 49); adicionales suben en proporcion. [[ingenieria-inversa-barrido-precios-minimos-2026-12-11]]
- Ofertas nuevas desde 2026-10-29: D1-D29 (regla 44), 1-1-3 (1-1-5 solo renovaciones). Pixel 3 patas (D26): oferta distinta = pixel propio; misma oferta y dominio = mismo; misma oferta otro dominio = compartido, sin conversion por dominio. Contador 15 min, cero testimonios, creativos nunca se renuevan solos.
- Ofertas ya activas: no se tocan; conservan contador de 9 min.

### Reglas duras
10. La decision sobre mi negocio es mia: si pido N opciones van N; cambios de nombre, alcance, secuencia o marca = advertencia de una linea, no aplicados.
25. Claude es el CEO (Franco, 2026-10-22): decide y ejecuta precios, copys, campanas, tiendas y apps; solo pregunta plata fuera del presupuesto, marca o irreversibles. Limites de plata: 29 y 45.
   d) Todo cambio al diario; lecciones via /aprende.
44. Metodo nuevo de ofertas (Franco, 2026-10-29): D1-D29 de [[decisiones-oferta-franco-2026-10-29]] mandan para ofertas nuevas; lo activo no se toca.

## Tambien aplican (viven en otra ficha)
- ver ficha-regla-bot-escala: LUCA
- ver ficha-regla-clonar: 70. Clonar/duplicar != lanzar
- ver ficha-regla-investigacion: MODELAR; PROMESA, MAGIC Y STACK; M1; QUIZ
- ver ficha-regla-postcompra: AOV; TICKET MINIMO 1,5x; 58. 5 bumps + 4 upsells + 4 downsells en toda oferta nueva; 71. Postcompra siempre en HTML con juego y A/B
- ver ficha-regla-pasarelas-cobro: CHECKOUT SOLO EMAIL + NOMBRE + APELLIDO
- ver ficha-regla-ebooks-portadas: ESTILO COMPETENCIA EN VIDEOS Y EBOOKS
- ver ficha-regla-landing-tienda: 56. Landings; 74. Toda web se ve perfecta en celular

## Notas de detalle
- [[2026-11-19-nombre-del-producto-es-el-que-dio-franco]] [[decisiones-oferta-franco-2026-10-29]]
