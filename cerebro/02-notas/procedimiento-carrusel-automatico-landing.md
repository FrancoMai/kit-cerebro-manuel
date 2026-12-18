---
type: nota
created: 2026-11-15
tags: [productos-digitales, ofertas]
status: activa
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-11-15 (Franco: el carrusel de la landing de fegato era estatico; debe deslizarse solo como articolazioni, en TODAS las landings de TODAS las ofertas)"
aliases: ["Carrusel automatico de landing"]
---

# Carrusel automatico de landing (obligatorio)

## Punto clave
Todo carrusel de toda landing se desliza SOLO, en bucle, con el mismo marquee de articolazioni-leggere. Cero carruseles estaticos o con scroll-snap. Si la landing sale sin el marquee, no se publica (checklist punto 21, landing-auditor).

## Regla
- Aplica a TODAS las ofertas, nuevas y las que se toquen. Franco (2026-11-15): "asi deberian ser TODOS los carruseles de TODAS las landings de TODAS las ofertas siempre".
- Referencia viva: https://<tienda>.impultienda.ar/ (copiar la receta, no el contenido).
- Franco pide, tambien para el libro: lo que dice el carrusel son paginas del ebook de la oferta (ver [[carrusel-paginas-ebook-automatico]]).

## Codigo canonico (verificado en vivo 2026-11-15, fegato-grasso-senza-fame)
CSS (agregar al `<style>`; si hay un `.car` viejo con scroll-snap, reemplazarlo):
```css
.car{position:relative;width:100vw;left:50%;transform:translateX(-50%);overflow:hidden;touch-action:pan-y;padding:6px 0 18px}
.track{display:flex;width:max-content;will-change:transform}
.grp{display:flex;gap:18px;padding-right:18px;flex-shrink:0}
.grp img{width:230px;aspect-ratio:2/3;object-fit:cover;border-radius:12px;box-shadow:0 10px 26px rgba(0,0,0,.12);background:#fff}
```
HTML (dentro de la seccion del carrusel; las imagenes son las paginas del ebook, 6 a 10, con width/height y loading="lazy"):
```html
<div class="car" id="car"><div class="track" id="trk"><div class="grp">
<img src="..." alt="Pagina 1 de la guia" width="642" height="909" loading="lazy">
<!-- ... resto de paginas ... -->
</div></div></div>
```
JS (antes de `</body>`; SEG=34 = velocidad, no tocar sin orden de Franco):
```html
<script>
(function(){var trk=document.getElementById('trk'),car=document.getElementById('car');if(!trk||!car)return;var g=trk.firstElementChild;trk.appendChild(g.cloneNode(true)).setAttribute('aria-hidden','true');if(matchMedia('(prefers-reduced-motion: reduce)').matches){car.style.overflowX='auto';return}var pos=0,last=0,pause=false,drag=null,SEG=34;car.addEventListener('mouseenter',function(){pause=true});car.addEventListener('mouseleave',function(){pause=false});function dn(x){drag={x:x,p:pos}}function mv(x){if(drag){pos=drag.p-(x-drag.x)}}function up(){drag=null}car.addEventListener('mousedown',function(ev){dn(ev.clientX)});addEventListener('mousemove',function(ev){mv(ev.clientX)});addEventListener('mouseup',up);car.addEventListener('touchstart',function(ev){dn(ev.touches[0].clientX)},{passive:true});car.addEventListener('touchmove',function(ev){mv(ev.touches[0].clientX)},{passive:true});car.addEventListener('touchend',up);function step(ts){var dt=Math.min(100,ts-(last||ts));last=ts;var gw=g.offsetWidth;if(!pause&&!drag)pos+=gw*dt/(SEG*1000);if(gw){while(pos>=gw)pos-=gw;while(pos<0)pos+=gw}trk.style.transform='translate3d('+(-pos)+'px,0,0)';requestAnimationFrame(step)}requestAnimationFrame(step)})();
</script>
```

## Como aplicarlo en Impultienda
1. Leer el HTML editable con impultienda_leer_html (nunca el renderizado).
2. impultienda_guardar_html con reemplazos: CSS viejo de `.car` y `.car img` por el de arriba; `<div class="car">` (y su `<!--CARRUSEL-->`) por el wrapper con id="car" y id="trk"; cerrar con dos `</div>` extra; insertar el script antes de `</body>`.
3. Preview con token, luego confirmar:true con el mismo token. Si el vendedor no confirma, nada se publica.
4. Verificar por artefacto: `curl -s -L <url> | grep -o -E 'id="trk"|SEG=34|scroll-snap-type'` debe dar trk y SEG=34, y NO scroll-snap. Esperar un par de minutos si la tienda todavia muestra la version vieja.

## Señal de deteccion
Carrusel de paginas, carrusel de landing, "no se desliza", "es estatico", "scroll-snap", "automatico".

Ver [[carrusel-paginas-ebook-automatico]], [[checklist-landing-terminado]], [[reglas-de-franco-para-agentes]].
