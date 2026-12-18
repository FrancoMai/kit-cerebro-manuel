---
type: nota
created: 2026-11-04
tags:
  - meta-ads
  - productos-digitales
  - cerebro-ia
status: activa
moc: moc-productos-digitales
source: "paquete anuncios-video-paquete.zip (construido en el cerebro de Enzo, 2026-11-04)"
---

# Skill anuncios-video (tanda de 5 videos para Meta)

## Punto clave
La skill `anuncios-video` produce tandas de 5 videos 9:16 para productos digitales: 3 Problema → Solución y 2 Prospección, con la vista previa REAL del PDF, subtítulos y CTA sin precio. No sube ni prende nada en Meta. Está instalada, su motor probado con un render de prueba, pero todavía no se hizo ningún anuncio real.

## Dónde vive
- Instalada (la que usa Claude): `~\.claude\skills\anuncios-video\`
- Copia guardada en el cerebro: `_adjuntos/anuncios-video/` (fuente, con el fix de setup) y el zip original en `_adjuntos/anuncios-video-paquete.zip`.
- Si se pierde la instalación: copiar `_adjuntos/anuncios-video/` a `~/.claude/skills/anuncios-video/` y correr `scripts/setup.sh`.
- Biblioteca de anuncios ganadores (vacía): `_adjuntos/anuncios-ganadores/`.

## Fusión con anuncios-video-remotion (2026-11-04)
Franco eligió la skill nueva como principal y pidió fusionar la vieja (`~/.claude/skills/anuncios-video-remotion`) solo con lo que no contradiga la nueva. Pasó a la nueva:
- Disparadores de la vieja ("hace los ads", "videos para la oferta", "anuncios en video", "usa remotion").
- Clips de Pexels como B-roll: `scripts/bajar_clips.py` (probado).
- Voz en off con edge-tts y ajuste de velocidad: `scripts/voz_edge.py` (probado; el gancho PL de 3 s no entra, medido).
- Límites: Remotion gratis hasta 3 personas.
- Caso real Nuggets PL: `references/caso-nuggets-pl.md` (rutas al PDF, guion, clips y música).
NO pasó (contradice la nueva o no aplica): el parseo de `ads.ts` de la vieja, su plantilla propia, la música automática (la nueva dice que va solo si el dueño la trae), el formato 4:5 por defecto.
Cerrado 2026-11-04: Franco pidió borrar la vieja (`~/.claude/skills/anuncios-video-remotion`, que tenía solo su SKILL.md). Borrada. Ya no hay solapamiento.

## Próximo paso (pedido de Franco, 2026-11-04)
Antes de crear videos: buscar en la Biblioteca de Anuncios de Meta anuncios de productos digitales en Polonia, Golfo Árabe y Brasil, con formato problema-solución, corriendo hace al menos 1 semana. Franco va a pasar parámetros y reglas para los videos: dinámicos, que frenen el scroll, gancho = promesa como dolor en problema-solución, guion acorde al avatar.
- `editor-video-ia`: edita grabaciones a cámara. Otro trabajo, no se tocó.

## Qué se probó (2026-11-04)
- `setup.sh` completo: venv con faster-whisper, numpy, opencv; Remotion 4.0.530. Exit 0.
- Hueco encontrado y corregido: `setup.sh` no instalaba `pypdfium2` ni `pillow` (sin Pillow, `pdf_a_png.py` falla). Agregados en la copia instalada y en `_adjuntos/anuncios-video/`.
- `pdf_a_png.py` con `libro-nuggets-pl.pdf` (69 pp): portada y páginas a 1400x2109.
- Render de prueba: 13,4 s, audio a -13,2 LUFS, fotogramas revisados: la portada real aparece. Usó el template con marcadores ("Frase del dolor", "NOMBRE DEL PRODUCTO") y `DURATION=10`, así que no es un anuncio.
- Render a media escala (RSCALE=0.5): 540x960. El final es 1080x1920.

## Qué NO se probó
- Modo persona de IA (`MODO="video"`), Whisper con voz real (`palabras.py`), música con ducking, una tanda real de 5 videos, cualquier anuncio ganador, subir a Meta.
- Los scripts `cut.py`, `prep.py`, `reel_prep.py`, `logo.py` son del motor original y esperan otra carpeta: no usar sin adaptar. `logo.py` llama a sitios externos.

## Reglas que aplica
- 3 PS + 2 prospección, 5 anuncios en un conjunto, sin renovación sola (D12, D13, D21).
- Cero testimonios, sin precio, sin promesas de resultado, sin urgencia falsa.
- Subir a Meta es otro paso: `/meta-ads`, en pausado, con UTM (regla 20) e Instagram (regla 18).
- Verificar por fotograma (regla 9): el render terminar no prueba que el video sea bueno.

## Pendiente de Franco
Producto y PDF, nombre del método tal cual está en la landing, garantía real, idioma y mercado, cuántos ángulos, voz en off o persona de IA, colores de su marca (`theme.ts`).
