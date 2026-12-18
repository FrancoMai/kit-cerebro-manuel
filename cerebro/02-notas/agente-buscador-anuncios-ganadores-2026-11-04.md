---
type: nota
created: 2026-11-04
tags: [meta-ads, ofertas, cerebro-ia]
source: "paquete de Enzo (amigo de Franco), recibido 2026-11-05; criterio y pruebas de Enzo, NO de Franco hasta que lo confirme (regla 11)"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Agente buscador de ganadores", "Stock de referencia problema solucion"]
---

# Agente buscador de anuncios ganadores (problema → solucion)

## Punto clave
El agente `buscador-anuncios-ganadores-ps` (en `~/.claude/agents/`) arma un stock de referencia: anuncios de video con 30 o mas dias y 10 o mas anuncios prendidos, con el gancho y la voz verificados en el video real. Ganador es un proxy de escala, no de ventas. La primera corrida entrego 2 de los 5 pedidos, los dos del mismo nicho: el stock esta incompleto.

## Detalle
- Resultado (perfil, sin datos del anunciante): tienda argentina de probioticos para perros, ~156 videos activos, 237 dias. Pieza 1: 52 s, veterinaria y pregunta escrita sobre el intento fallido ("por que le funciona un tiempo y despues vuelve"), gancho 5 de 5, un mismo hook repetido ~35 veces. Pieza 2: 13 s, antes y despues sin voz. Las fichas viven en el banco de trabajo.
- Las paginas semilla medidas no pasaron el eje de dias: la busqueda por palabra devuelve lo mas nuevo primero, asi que no sirve para ver antiguedad. Hay que consultar por pagina.
- Sin verificar: el agente dice que la URL web de la Biblioteca ordena por impresiones (`sort_data[mode]=total_impressions`). La skill `espia-ofertas` dice que la Biblioteca no muestra impresiones: tratarlo como pista hasta probarlo.
- Transcripcion gratis con Gemini; las palabras por minuto son estimadas.

## Aplicacion
Falta una segunda tanda en otros nichos (espalda, sueno, finanzas, idiomas) para completar 5. Los anuncios ajenos sirven para estudiar y para calibrar [[jurado-clientes-ideales-argentina-2026-11-04]]: no se remontan ni se copian.
