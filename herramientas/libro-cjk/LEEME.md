# Libro traducido a idioma sin espacios (chino, japones, tailandes)
Molde del clon S/O Taiwan-HK (2026-11-24). 358 paginas, 45 MB.
1. traducir.py: saca los bloques de texto del PDF fuente a en/<vol>_<pag>.json (posicion, fuente, tamano, color).
2. TRADUCIR con ~/herramientas/traducir-gemini.py (empaqueta muchas paginas por pedido; NO usar traducir_zh.py, que va pagina por pagina y gasta la cuota).
   Modelo: gemini-flash-lite-latest o gemini-3.1-flash-lite (los flash comunes dan 429 sin cupo gratis).
3. montar_zh.py: tapa el ingles y escribe la traduccion con insert_htmlbox (corta bien CJK; insert_textbox no) + subset_fonts (sin eso 14 MB por pagina). Fuente msjh.ttc (chino trad.); japones: msgothic/YuGothM; cambiar CSS y titulo.
Las rutas fijas de traducir.py (B, LIB) se ajustan a cada libro.
