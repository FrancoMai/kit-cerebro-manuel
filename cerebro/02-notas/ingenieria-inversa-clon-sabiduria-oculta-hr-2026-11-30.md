---
type: nota
created: 2026-11-30
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo (Claude), sesion 2026-11-30, clon S/O Japon -> Croacia"
---
# Ingenieria inversa: clon Sabiduria Oculta Croacia (2026-11-30)

## Punto clave
Record: 49 min de la orden a VEREDICTO-FINAL LANZADA, 1 sola corrida claude -p, auditores APROBAR en 1 vuelta, 4/4 anuncios aprobados por Meta en 15 min, 0 rechazos. Chat principal: 6 llamadas propias. Molde nuevo: `_staging/oferta-sabiduria-oculta-hr/worker-clon.txt`.

## Razonamiento que funciono (repetir)
1. Molde = worker del ultimo clon aprobado en 1 vuelta (SK), adaptado con `sed` + grep de restos del pais viejo (0 restos antes de lanzar).
2. Se agregaron al prompt las 3 trampas que el molde SK no tenia: precio = mismo USD del original VIVO (trampa BG), worker NO lanza meta-vigia (trampa AR) y linea VEREDICTO-FINAL.
3. Candado tomado antes de escribir; estado.md con `origen:` y la frase literal de Franco.
4. Idioma cercano ya clonado (RS serbio ~ croata, SK latino con diacriticos) indicado como molde de scripts y fuentes.
5. Chat principal: lanza, espera con UN `until grep` de fondo, lee estado.md (no el log), lanza meta-vigia y reporta. No verifica por su cuenta.

## Fallas y mejoras (aplicar desde el proximo clon)
1. **Pasarela sin comparar:** se eligio Impul Pay (solo tarjeta en HR) sin probar que cobre igual que Stripe (regla UNA SOLA PASARELA). El prompt debe pedir: "si Impul Pay, escribi en cobro-<pais>.md la comparacion de medios contra Stripe para ese pais (doc oficial); sin eso no se activa".
2. **Idioma de libros IA sin medir (2da vez, JP y HR):** auditor lo deja AVISO porque el conector no lee el PDF. Mejora: el worker baja 1 PDF por URL publica de entrega y corre pypdf + deteccion de idioma; escribe LIBROS-EXTRA-<PAIS>: idioma OK.
3. **"Pedir direccion" en Diseno de checkout sin verificar:** medir campos VISIBLES en el checkout (regla checkout) en la misma pasada de cobro.
4. **Worker llego a ~204k de contexto** (su mensaje final lo dice): repartir libros principales en un `claude -p` aparte desde el minuto 1 (ya hay worker-libros en FI) y que el jefe solo espere LIBRO-PRINCIPAL-<PAIS>.
5. **Aviso inofensivo en el log:** regla `Write(...)` en settings.json no aplica (debe ser `Edit(...)`); ensucia el log de cada worker. Arreglar con /update-config cuando Franco quiera.
6. **Borradores de otra oferta (Corea) en la cuenta:** el vigia no los toca (correcto); quedan para el chat de Corea.
7. **Texto heredado incoherente ("70 % popusta" con -75 %):** el original lo trae; va como aviso de 1 linea, no se corrige (regla 10).

## Numeros
Orden 08:53 -> tienda + cobro 09:15 -> landing 09:27 -> libros 09:33 -> auditores 09:40 -> LANZADA 09:42 -> Meta 4/4 ACTIVE 09:57. Chat principal ~165k por contexto fijo (CLAUDE.md + memoria + skill), no por trabajo.
