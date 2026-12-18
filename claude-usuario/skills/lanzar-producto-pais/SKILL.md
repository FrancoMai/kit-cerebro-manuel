---
name: lanzar-producto-pais
description: Checklist maestro y autodiagnostico para lanzar un producto digital en un pais o idioma nuevo (producto traducido, tienda, Meta, creativos, campana). Usar cuando el dueno diga /lanzar-producto-pais, "lanza X en <pais>", "que falta para lanzar", "estado del lanzamiento", "autodiagnostico", o antes de prender cualquier campana de un mercado nuevo. Crea o actualiza el archivo de estado del lanzamiento y corre diagnostico-lanzamiento.py para decir que esta hecho y que falta.
---
**PRIMER PASO OBLIGATORIO (PLAN-FICHAS, Franco 2026-12-11):** antes de cualquier otra cosa correr `py -3 ~/herramientas/ficha.py clonar pasarelas-cobro anuncios-meta --pieza skill-lanzar-producto-pais` y seguir esas reglas; si imprime FALTA FICHA o sale con error, NO se trabaja. Si algo de esta skill choca con la ficha, manda la ficha.


# Lanzar un producto digital en un pais nuevo

1. Copiar `checklist.md` (en esta carpeta) a `~/cerebro/05-proyectos/lanzamiento-<producto>-<pais>.md` si no existe.
2. Verificar EN VIVO lo que se pueda antes de marcar nada: `ads_get_ad_accounts`, `ads_get_datasets`, `ads_get_ad_account_pages`, `ads_get_creatives`, Shopify/Impultienda por el Chrome de trabajo (puerto 9333), archivos en disco.
3. Marcar `[x]` solo con evidencia (ID o ruta) al lado de la linea.
4. Correr `python -I ~/herramientas/diagnostico-lanzamiento.py <archivo>`: lista lo hecho, lo que falta por seccion y el veredicto. Las lineas (DURA) pendientes = NO PRENDER.
5. Al terminar la sesion, guardar con /orden.

Reglas que mandan: [[reglas-armado-campanas-meta]], [[transcreacion-landings-y-anuncios-por-idioma]], [[medios-de-pago-locales-por-pais]]. Nunca prender una campana ni mover presupuesto sin orden explicita del dueno.
