# Clon Sabiduria Oculta JP -> UCRANIA (ucraniano)
origen: _staging/oferta-sabiduria-oculta-jp
orden: Franco 2026-11-30 "Clona la oferta de la sabiduria oculta de Japon en ucrania. Y lanzala para manana." -> 1 campana, solo UA, start 2026-12-01 00:00 Europe/Paris, 15 USD/dia.
id: sabiduria-oculta-ua

## 2026-11-30 Orquestador
- duplicar_tienda JP: "sin almacenamiento" -> crear_tienda (receta RS).
- STORE-UA: cec2dfdf-1237-4a2a-9a82-fe8c8d927beb | https://<tienda>.impultienda.ar | principal item 8639a35c-c8b3-4496-a106-40c4d5891417 | relleno IA: bonus f8a1ec43 5fd2edcd 01c014db, upsell e34cf76b 9acf25ae | idioma uk, multidivisa.
- Tipo de cambio 1 USD = 45,03 UAH (open.er-api 2026-11-30). Principal 849 UAH tachado 3396. Bumps 549/499/449/379/339 UAH (tachado 4x), mismos escalones que RS/JP. Post-compra: convierte la plataforma.
- Pasarela: Stripe (Ucrania no esta en la lista Impul Pay; Stripe EE.UU. cobra tarjetas Visa/Mastercard ucranianas; medio local dominante = tarjeta + Apple/Google Pay).
- Workers lanzados 2026-11-30: libros (log-libros.txt), T, C, S, M, MT (prompt-*.txt, log-*.txt).
TRAD-UA: OK

## 2026-11-30 Worker S (clon-tienda)
- LIBROS-IA-UA: EN COLA 22680-22692 (13 no principales, ucraniano; preview+confirmar de a uno: el token vence si cambia el cupo)
- PRODUCTOS-UA (base USD = JP/FR): main 8639a35c 19.99/80 | bumps: 2x1 e34cf76b 11.9 | Mente 9acf25ae 10.9 | Alim 0cf9f55c 9.9 | Tracker 86fa3fa7 8.9 | Culpa f6873488 7.9 | post A: Symb 33953f33 11.99 | 2x1 bf95d1f9 14.99 | 5en1 06762ad6 12.99 | 3x1 40fa6a43 9.99 | post B: 2x1 cfeb0c65 47 | Symb 5910560d 37 | 3x1 39b2463b 27 | 5en1 8f8c7700 17
- Bonos de relleno f8a1ec43 5fd2edcd 01c014db: sobran (JP no tiene bonos); se borran por panel.
