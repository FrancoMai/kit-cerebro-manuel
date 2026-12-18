Accion: UPDATE (no ADD). Ya existen: skill clonar-oferta L126 (A/B no se copian), L140 (Claude ultimo recurso) y leccion 2026-11-24-clon-pre-vuelo. Fallan por no estar como chequeo de cierre.
Recurrencia: A/B tras duplicar = 2da vez (la linea existe y no se aplico). Proxima = 3 strikes.

Senal: clon con libro a medias tras 429 de Gemini, nombre/checkout en el idioma del original, o tienda clonada sin tests A/B.
Causa raiz: las reglas viven como notas sueltas en la skill y nadie las verifica al cierre; el worker da por terminado lo que el proceso no termino.
Evidencia (2026-11-25): tras el 429 de Gemini, Claude con agentes en paralelo tradujo las 328 paginas faltantes y el libro quedo cargado: el relevo a Claude funciona.

## Parche (orquestador aplica tras PASA)
1. clon-auditor, checklist de cierre, agregar 3 items:
   - Libro: paginas traducidas = paginas del original; si no, CORREGIR (Claude traduce el resto).
   - Idioma: nombre del producto principal, titulo del checkout y agradecimiento en el idioma del mercado (leer listar_productos + checkout).
   - A/B: listar_tests_ab de la tienda nueva = cantidad del original; si falta, CORREGIR.
2. traducir-gemini.py / worker de libros: si todas las claves dan 429/403, salir con codigo != 0 y "PASAR A CLAUDE: paginas N-M"; el orquestador lanza la traduccion por Claude en el mismo turno.

Linea checklist (len 196):
2026-11-25 clon-auditor: al cerrar un clon contar paginas traducidas = original, nombre y checkout en el idioma del mercado y tests A/B = original; Gemini sin cupo = Claude traduce el resto.

Linea INDEX (UPDATE de la leccion 2026-11-24-clon-pre-vuelo, agregar al final):
 + cierre: paginas traducidas = original (Gemini sin cupo -> Claude), nombre/checkout traducidos, tests A/B recreados.
