---
type: leccion
created: 2026-11-28
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-28"
---
# Conjunto sin anunciante y pagador no publica

## Punto clave
Todo conjunto nuevo, duplicado o editado (sobre todo multipais/Idioma con paises de la UE) lleva elegidos el ANUNCIANTE (beneficiario) y el PAGADOR en TODOS los campos donde Meta los pide (conjunto y, si aparece, anuncio). Sin eso Meta marca "Faltan cumplir requisitos: verificacion incompleta", el conjunto queda en "Lugar limitado" / "Cambios sin publicar" y no entrega.

## Que paso
CONJUNTO 1 IDIOMA JAPONES (2026-11-27/28): Claude lo armo sin elegir anunciante y pagador en todos los sectores. Meta lo freno por requisitos normativos (DSA de la UE). Lo detecto Franco.

## Como aplicar
- Al crear/duplicar: completar dsa_beneficiary y dsa_payor (por API) o elegir "Anunciante" y "Pagador" en cada sector del Administrador. Valor: la entidad de siempre de las campanas vivas de la cuenta francia (copiarla de un conjunto activo).
- Antes de decir "publicado": el conjunto no debe mostrar "Faltan cumplir requisitos" ni "Cambios sin publicar"; entrega activa.
- Lo revisa meta-auditor y meta-vigia.
