---
type: nota
created: 2026-11-02
tags: [productos-digitales]
source: "paquete de Enzo (amigo de Franco), recibido 2026-11-05; criterio y pruebas de Enzo, NO de Franco hasta que lo confirme (regla 11)"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Precios oficiales de APIMart"]
---

# Precios oficiales de APIMart (plan Gold)

## Punto clave
APIMart cobra por uso con saldo prepagado, sin planes ni mínimo mensual. Para una tanda de 5 videos de 8 s con Omni, el costo es de ~1,20 USD. Los precios de las notas viejas no coinciden con la página: verificar con el costo real de la primera tarea antes de presupuestar.

## Detalle

**Video (USD por segundo, plan Gold)**
- Gemini Omni 1.1 Flash: 0,0296/s (el de `/metodo-6c`). A 8 s, ~0,24 por clip.
- Gemini Omni 1.1 Flash Ext: 0,04 por generación.
- Kling V2.6: 0,0368/s · Kling V3: 0,0672/s · Kling V4: 0,084/s · Kling 3.0 Turbo: 0,1144/s.
- Veo 3.1 Fast oficial: 0,064/s · Veo 3.1 Quality oficial: 0,16/s.

**Imagen (USD por imagen, plan Gold)**
- gpt-image-2-ext: 0,0085 (1K) · 0,015 (2K) · 0,022 (4K).
- Nano Banana 2 ext: 0,012 · Nano Banana Pro ext: 0,02 · Seedream 5.0 Pro: 0,0146.

**Conflictos con notas del vault (no corregidos todavía)**
- [[metodo-6c-persona-ia-habla-a-camara]] dice ~0,30-0,35 USD por clip de 8 s. La página da ~0,24 con Omni.
- `apimart_imagen.py` dice ~0,05 USD por imagen. La página da 0,0085 en 1K.
- [[ugc-ia-dopaminico-procedimiento]] dice ~40 USD por 12 UGC. Con precios de la página serían unos 10 USD.

**Cómo verificar:** `apimart_video.py` devuelve `costo_usd` en cada tarea. Con el primer clip queda el costo real.

**Medido el 2026-11-04 (costo_usd de cada tarea):** imagen gpt-image-2 1K = 0,0085 (confirma la página, no los ~0,05 del script). Kling V3 de 5 s = 0,336 (0,0672/s, coincide). Kling V3 de 5 s con `audio: true` = 0,504 (+50 %). Kling genera mudo por defecto. El README de `/metodo-6c` habla de 4 a 5 USD por minuto de video, no de ~0,03 USD/s: Omni sin medir todavía. Detalle: [[procedimiento-anuncio-animado-apimart-2026-11-04]].

## Aplicación
- Tanda de 5 videos (D21, 3 de oferta y 2 de prospección): ~1,20 USD, o ~5 con margen para repetir clips.
- El uso de saldo requiere OK del dueño por cada tanda (regla de creativos).
- No cubre el ebook ni las imágenes de Higgsfield, que cobran en créditos aparte.
