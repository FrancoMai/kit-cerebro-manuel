# Caso de referencia: Nuggetsy PL (tanda ya escrita, NO cargada en Meta)

Ejemplo para entender el flujo. No es criterio de otro negocio ni se copia tal cual.

## Dónde está cada cosa (cerebro de Franco)
- PDF del producto (libro aprobado, 69 págs.): `_staging\ebook-muestra-nuggets\libro-completo\libro-nuggets-pl.pdf`
- Portada y páginas ya extraídas: `_staging\ads-nuggets-pl\producto\` (portada.png, pagina-baza.png, pagina-pasos.png, pagina-receta.png)
- Guion de los 5 anuncios con ES al lado: `_staging\ads-nuggets-pl\guion-anuncios.md`
- Clips de Pexels con licencia: `_staging\ads-nuggets-pl\fuentes\clips\` (+ `fuentes.json`)
- Música (CC BY 4.0, atribución obligatoria): `_staging\ads-nuggets-pl\musica\`. Usar solo si Franco la pide.
- Render previo: `_staging\ads-nuggets-pl\video\out\`
- Mercado: Polonia, en polaco, voz `pl-PL-ZofiaNeural`, misma voz en los 5.

## Avisos ya abiertos (no aplicados; regla 10)
1. La portada del ebook dice "Dziecko zjada warzywa bez negocjacji" (el niño come verduras sin negociar). Es promesa de resultado: por eso los videos NO usan la portada. Franco decide si cambia el titular.
2. Medido con `voz_edge.py`: el gancho de PS1 ("Szósta czterdzieści pięć. Lunchbox na jutro.") dura 3,43 s aun a +30% de velocidad, y su tramo es de 3 s. Hay que acortar la frase o alargar el tramo (sin cortar la voz).
3. Las dos historias de prospección son ficción armada desde el avatar: no cuentan cifras ni resultados personales.
4. Compliance-checker: pendiente, no corrido sobre el guion.
5. Bloqueos para publicar (no los resuelve la skill): página de Facebook de Polonia (la crea Franco); pixel asignado a la cuenta; token CAPI (regla 23); landing publicada por orden de Franco; cobro por mercado Polonia (regla 16).
