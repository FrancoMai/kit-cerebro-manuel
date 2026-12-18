# Propuesta aprendiz 2026-11-17: anuncio de Meta se verifica en el Administrador, no por el conector

Accion: UPDATE de [[2026-11-17-meta-anuncios-simples-nunca-flexibles]] (misma causa, 2do strike en el mismo lanzamiento) + UPDATE de la linea 86 del INDEX + linea nueva de checklist. No se crea leccion nueva.

## Senal de deteccion
Vas a decir "anuncios listos/verificados" de un borrador de Meta, o corregiste un anuncio con ads_update_entity.

## Causa raiz
Se tomo la lectura del conector (DRAFT) como prueba del anuncio, y el conector no refleja lo que muestra el Administrador (flexible, sitio web, advertencias); verificacion por proxy (regla 9).

## Texto a agregar a la leccion (seccion nueva, <1.500 car.)
```
## Recurrencia (2do strike, 2026-11-17)
Se corrigio con ads_update_entity (creative inline) y se leyo el DRAFT: decia 1 video y link, pero el Administrador seguia con 4 videos flexibles, sin Sitio web, 1 advertencia y "Revisar opciones predeterminadas (3)". Franco: "todo esta mal configurado".

## Accion (se suma)
- El conector NO es prueba. Antes de "listo": abrir CADA anuncio en el Administrador (Chrome de trabajo oculto) y comprobar: 1 solo video; formato "Imagen o video unico"; Sitio web = URL de la landing; Parametros de URL con los UTM; 0 advertencias; "opciones predeterminadas" revisadas (0 pendientes).
- Anuncio que nacio flexible NO se parcha por ads_update_entity (no limpia el flexible): se borra y se crea de nuevo simple, o se corrige en la UI, y se vuelve a mirar en el Administrador.
- is_creative_flex_feature_aware=false en el DRAFT es condicion necesaria, no suficiente.
```

## Linea de INDEX (reemplaza la linea 86)
- **Estas por crear, corregir o dar por listo un anuncio en Meta** -> simple, is_creative_flex_feature_aware=false, 1 video del ultimo render; el que nacio flexible se borra y se recrea (update no lo limpia); "listo" solo tras abrirlo en el Administrador: 1 video, Imagen o video unico, Sitio web, UTM, 0 advertencias. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Linea de checklist (reglas-de-franco-para-agentes, Checklist aprendido)
- 2026-11-17 | meta-armador, meta-auditor | Abri cada anuncio en el Administrador antes de "listo": 1 video, Imagen o video unico, Sitio web, UTM, 0 advertencias; flexible se recrea, no se parcha. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Parches de agentes (no aplicados)
- meta-armador, seccion de cierre/verificacion: agregar paso "Si un anuncio salio flexible: borrar y recrear simple con ads_create_ad (flex=false, 1 video_data, link y url_tags); nunca ads_update_entity para sacar el flexible."
- meta-auditor, compuertas: nueva compuerta BLOQUEA "Sin verificacion en el Administrador (Chrome de trabajo oculto) por anuncio: formato Imagen o video unico, 1 video, Sitio web = landing, UTM, 0 advertencias, 0 opciones predeterminadas pendientes. La lectura del conector sola no aprueba."

## Recurrencia
2 strikes (mismo lanzamiento). Al 3ro: checklist obligatorio por script/hook dentro de meta-auditor (no agente nuevo).
