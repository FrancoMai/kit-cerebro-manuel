---
type: leccion
created: 2026-11-17
tags:
  - meta-ads
moc: moc-meta-ads
status: vigente
source: "yo, sesion 2026-11-17 (correccion de Franco sobre Fegato IT)"
---

# Anuncio de Meta: un payload dorado, un solo paso (2026-11-18)

## Punto clave
Todo anuncio se crea de una vez con el payload completo de [[payload-dorado-anuncio-meta]], se publica y se lee lo PUBLICADO con UNA lista de 15 items. Si algo falla se reenvia el creativo completo; nunca un campo suelto. Reemplaza la config de 5 puntos, el "patron que funciona" y el metodo de la UI (todo vive ahora en esa nota).

## Error
Fegato IT: 5+ vueltas (flex, mejoras IA, revelar detalles, link/boton, Instagram, 6 anuncios, titulo sin emoji, hora -0300, candado). Cada arreglo suelto desacomodaba otro campo (update parcial pisaba lo ya puesto) y cada vuelta se verifico con un proxy distinto (API, borrador, editor, publicado).

## Accion
1. Armar: copiar la plantilla; los valores salen de la ficha, no se retipea.
2. Orden: cuenta/zona -> campana -> conjunto -> anuncios -> publicar (solo con "lanza X", tras chequeo-lanzamiento.py) -> leer.
3. Verificar una vez, sobre lo publicado, con la lista de la nota; meta-armador y meta-auditor usan la MISMA lista. Borrador vacio en el editor NO es falla.
4. Correccion = creativo completo con image_url, nunca update parcial. Si el anuncio ya gasto o es de oferta activa: crear nuevo y borrar el viejo (regla 65).
5. Hora = zona de la cuenta (francia +0100), no AR.
6. Caso: Fegato IT (camp <ID>).
