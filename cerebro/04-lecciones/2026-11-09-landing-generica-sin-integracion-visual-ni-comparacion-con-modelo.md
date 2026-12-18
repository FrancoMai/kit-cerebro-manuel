---
type: leccion
created: 2026-11-09
tags: [ofertas, productos-digitales]
status: activa
recurrencias: 3
validada: 2026-11-09
moc: moc-productos-digitales
source: "yo, sesion 2026-11-09 (correccion de Franco sobre la landing del pan sin gluten PL)"
---

# Landing generica: imagenes en el codigo pero no integradas, y sin comparar contra la landing modelo

## Punto clave
La landing de Pan PL (landing-nueva.html) tenia las imagenes en el HTML pero se veia plana: bloques blancos, sin marca, iconos, divisores ni ritmo visual. Nadie aplico procedimiento-identidad-visual-landing ni midio la integracion visual, solo el conteo de imagenes. Regla: cada oferta tiene su propia identidad (paleta de su portada, tipografia, enfoque); Nuggets PL sirve como ejemplo de calidad, NO como plantilla, molde obligatorio ni fuente de colores. Antes de escribir HTML: `_staging/<oferta>/identidad.md` con paleta.py sobre SU portada; sin eso no hay HTML. Antes de entregar, revisa integracion visual por seccion, no solo conteo.

## Reflexion
- **Que paso:** Franco pidio "webs realmente buenas" (no simples, con ilustracion, identidad, imagenes donde van, apalancarse de las ganadoras). Se entrego una v1 con texto e imagenes sueltas. Franco la corrigio. v2 en `_staging/oferta-pan-pl/landing/v2/` resolvio identidad, marca, iconos, olas, tarjetas numeradas, bloque de acceso y bonos con portada, y se verifico con ojos.py (22 tiras), sin tocar Nuggets.
- **Causa raiz:** el constructor y el auditor median la landing contra la estructura y el conteo (que cumplia), no contra el modelo visual aprobado. "Tiene imagenes" se confundio con "esta integrada". La lista de referencias del constructor no exigia el paso de identidad por oferta (brief + paleta de la portada) antes de escribir HTML, ni el auditor tenia compuerta de identidad propia.
- **Recurrencia (3 strikes, causa "landing entregada sin leer ni comparar contra el modelo"):** 2026-10-30 (HTML sin leer el cerebro ni las referencias), 2026-10-31 (landing plana, Franco pidio skill visual), 2026-11-09 (imagenes sin integrar, ver [[2026-11-09-landing-sin-imagenes-en-beneficios-bonos-ni-portada-en-precio]]). Va como checklist en el agente, no como agente nuevo.
- **Regla:** (1) Identidad propia por oferta: brief de 5 lineas y paleta salida de la portada (paleta.py), guardados en _staging/<oferta>/identidad.md antes de escribir HTML; (2) elementos graficos en cada seccion segun procedimiento-identidad-visual-landing: paleta, marca, iconos, divisores o olas entre secciones, tarjetas, ritmo de fondos alternados; (3) imagen integrada: cada beneficio, bono y bloque de puente con su imagen y encuadre, no un bloque blanco con foto al pie; (4) mirar capturas en escritorio y celular (miniatura.py) antes de decir "lista".
- **Segunda vuelta (2026-11-09, correccion de Franco):** el parche propuesto fijo Nuggets PL como "molde obligatorio" (lo decia la leccion hermana `2026-11-09-landing-sin-imagenes...` y la linea de INDEX "compara con Nuggets PL"). Franco: "no quiero que hagas todas las webs como la de los nuggets... cada oferta tiene una identidad visual diferente". Y paleta.py no corria en Windows (WinError 193; usaba sips, solo macOS): la compuerta 6b no podia medirse y nadie lo marco como SIN VERIFICAR.
- **Causa raiz de la segunda vuelta:** el paso "identidad antes de HTML" vivia solo como checklist dentro del agente, mientras el indice que se lee primero y una leccion hermana mandaban comparar contra Nuggets como modelo. Un agente que lee el indice obedece el modelo y no el paso 1b. Ademas, una herramienta de medicion rota no bloqueaba la entrega.
- **Arreglo aplicado:** paleta.py corregido (sys.executable para ojos.py, Pillow en vez de sips, soporta archivo local). Verificado: mide la portada del pan, familias [20,40], DISENADA. `_staging/oferta-pan-pl/identidad.md` existe con paleta distinta de Nuggets (#E78019 / #3B2B1E / #FBEDCA / #F6DCA3 vs #FF6B2C / #2E2A4F). INDEX y lecciones hermanas quitan "contra Nuggets" como modelo.
- **Tercera vuelta (2026-11-09, correccion de Franco):** landing-constructor paso 1b y procedimiento seccion 6 ya dicen PARAR y SIN VERIFICAR si paleta.py no mide; umbral unico <=3 OK, 4 REVISAR, 5+ BLOQUEAR (procedimiento). Pendiente: landing-auditor 6b solo dice "<=3 OK; 5+ BLOQUEAR" (falta 4 = REVISAR) y el procedimiento linea 32 dice "5+ se recorta" sin BLOQUEAR; parche propuesto, no aplicado.
- **Senal de deteccion:** vas a decir "landing lista" sin identidad.md de la oferta, con paleta de otra oferta, con look de bloques blancos, o citando Nuggets PL como molde a copiar → detente: rehace el brief y la paleta, y corre el auditor de identidad antes de entregar. Si paleta.py no mide, el estado es SIN VERIFICAR: no HTML, no APROBAR.

Relacionado: [[decisiones-landings-franco-2026-10-31]], [[procedimiento-identidad-visual-landing]], [[2026-10-30-landing-leer-el-cerebro-antes-de-escribir-html]], [[2026-10-31-portada-sin-promesa-ni-producto-y-pestanias-abiertas]].
