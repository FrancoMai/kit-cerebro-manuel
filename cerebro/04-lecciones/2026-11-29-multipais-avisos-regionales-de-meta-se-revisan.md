---
type: leccion
created: 2026-11-29
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-29"
---
# Campana multipais: los avisos regionales de Meta se revisan antes de dar por lanzada

## Punto clave
Una campana por continentes (idioma) puede quedar ACTIVE y con anuncios aprobados, pero con avisos de pais en el conjunto ("Hay N tareas adicionales", "India: declarar si es de valores e inversiones", Taiwan/Singapur). La API no los muestra como error y meta-auditor no los vio. Se resuelven ANTES de activar: excluir el pais si no suma publico del idioma, o declarar (regional_regulated_categories / anunciante verificado) si suma.

## Caso
Clon Sabiduria Oculta Brasil, campana idioma pt-BR en 8 continentes: Franco vio en el Administrador el aviso de India y 2 tareas adicionales; el auditor habia dado APROBAR. Arreglo: India excluida (casi sin publico pt-BR).

## Accion
- Campana multipais o por continentes: abrir el conjunto en el Administrador (Chrome de trabajo, regla 69) y leer la seccion Lugares; cero avisos naranja ni "tareas adicionales" sin resolver.
- Paises con requisito propio vistos hasta ahora: India (valores e inversiones), Taiwan (TAIWAN_UNIVERSAL), Singapur (SINGAPORE_UNIVERSAL).
- meta-auditor lo exige en campanas multipais.

## Que significan las "2 tareas adicionales" (verificado en vivo 2026-11-29)
Son 2 preguntas del bloque Lugares, no errores: (1) anunciante/pagador UE (ya cargado: <TU_LLC>); (2) casillas "relacionado con servicios financieros / inversion": van SIN marcar (no vendemos finanzas). El cartel queda aunque esten bien. Paises que piden verificacion financiera o anunciante (India, Singapur, Taiwan, Tailandia, Malasia, Hong Kong) sin publico del idioma = se excluyen. Lectura via run.js con scroll del editor (el texto no aparece sin bajar).
