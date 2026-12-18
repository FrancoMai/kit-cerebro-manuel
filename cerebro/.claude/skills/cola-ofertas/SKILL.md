---
name: cola-ofertas
description: Pone ofertas EN COLA para que se armen solas y salgan programadas a las 00:00 AR del dia que diga Franco. Usar cuando Franco diga "en cola", "pone en cola", "encola", "deja en cola" con uno o varios prompts de ofertas (modela/lanza/clona), juntos en un mensaje o separados en varios. Fuente de la regla: ficha-regla-anuncios-meta (regla 60: TESTEOS GLOBAL max 10 nuevas por dia, Franco 2026-12-18).
---
# Cola de ofertas (Franco 2026-12-12)

Franco solo dice "en cola" + el prompt de cada oferta + cuando quiere que salgan (dia de inicio). Nada mas.

## Pasos
1. Separar los prompts: un prompt = una oferta. Sirve igual si vienen todos juntos en un mensaje o uno por mensaje (cada llamada recalcula la hora de todas las del mismo dia).
2. Por cada oferta: guardar el prompt EXACTO (literal, sin resumir ni corregir) en un archivo temporal del scratchpad y correr
   `py -3 ~/herramientas/cola-ofertas.py agregar <nombre-kebab-oferta-pais> auto <YYYY-MM-DD inicio> <archivo>`
   - Inicio = dia en que la campana arranca a las 00:00 AR. Si Franco dice "lanzar el 14" -> 2026-12-14. Sin fecha = manana.
   - Si Franco da una hora exacta para EMPEZAR a armar, usarla en vez de `auto` ("YYYY-MM-DD HH:MM").
3. `auto` = hora de arranque calculada: rondas = ofertas del dia / 3 (redondeo arriba), arranque = 00:00 del inicio - (rondas x 6 h + 2 h), nunca antes de ahora. Ej.: 1-3 ofertas = 16:00 del dia anterior; 4-6 = 10:00; 7-9 = 04:00.
4. Si la carpeta _staging/<oferta> ya tiene DUENO.txt (otro chat la arma), no encolar: avisar en una linea.
5. Responder a Franco: lista "oferta -> arranca dd/mm HH:MM -> sale dd/mm 00:00", y que la cuenta (TESTEOS GLOBAL; S/O = ESCALA GLOBAL S/O) se elige sola al armar.

## Lo que hace sola la tarea Cerebro-Cola-Ofertas (cada 20 min, despierta la PC)
- Lanza todas las vencidas a la vez, sin tope fijo (frena solo la capacidad de la PC, capacidad.py), en sesiones de fondo (lanzar-trabajador.ps1, candado propio), con el prompt exacto de Franco.
- Cuenta (Franco 2026-12-18): TESTEOS GLOBAL act_<CUENTA_META>, MAXIMO 10 campanas nuevas por dia de inicio (la 11 no va a otra cuenta: cuenta-del-dia.py dice LLENO y la oferta pasa al dia siguiente); Sabiduria Oculta = ESCALA GLOBAL S/O act_<CUENTA_META>; replicas = ESCALA Winners act_<CUENTA_META>; via `cuenta-del-dia.py`. El resto del armado no cambia (lanzar-oferta / modelar-oferta / clonar-oferta y todas las reglas).
- Campana programada para el dia de inicio 00:00 AR; meta-vigia al final.
- Registro: ~/herramientas/logs/cola-ofertas.log. Ver cola: `py -3 ~/herramientas/cola-ofertas.py ver`.
