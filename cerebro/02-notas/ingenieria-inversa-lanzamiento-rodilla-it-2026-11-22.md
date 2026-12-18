---
type: nota
created: 2026-11-22
tags:
  - productos-digitales
  - meta-ads
status: vigente
moc: moc-productos-digitales
source: "yo, sesion 2026-11-22 (lanzamiento Rodilla IT, ingenieria inversa pedida por Franco)"
---

# Ingenieria inversa: lanzamiento Rodilla IT (2026-11-22)

## Punto clave
Salio LANZADA (camp <ID>, 1-1-5, 15 USD). Tardo ~13 vueltas de agentes y ~300k tokens para un tramo que debia ser 3 pasos (conjunto, anuncios, activar). Causa comun: se SALTEARON herramientas que ya existian (payload-meta.py, meta-armador) y 3 auditores nunca habian corrido antes del ultimo dia. Con el orden correcto: ~4 vueltas y <120k.

## Que se trabo y por que (causa raiz)
| Traba | Vueltas | Causa raiz | Arreglo (aplicado) |
|---|---|---|---|
| Anuncios hechos a mano: CTA LEARN_MORE, titulo/descripcion fuera de molde, sin destination_spec, tracking_specs, conversion_domain ni mejoras IA | 1 CORREGIR + 10 llamadas de update | el orquestador creo los anuncios el mismo en vez de payload-meta.py / meta-armador (regla ya escrita en meta-armador) | lanzar-oferta: crear en Meta SOLO con payload-meta.py, tambien cuando el pedido trae los datos ya masticados |
| Inicio del conjunto con -03:00 | 0 (paso) | escrito a mano; la cuenta francia es +0100 | lo mismo: payload-meta.py pone T00:00 de la zona de la cuenta |
| landing, checkout, dominio y postcompra nunca auditados | 4 auditorias + 3 correcciones | estado.md tenia las filas en blanco y nadie corrio chequeo-lanzamiento.py hasta el final | correr `chequeo-lanzamiento.py <oferta>` ANTES de tocar Meta: lista lo que falta auditar y se lanza todo en paralelo |
| Upsells con 0% (sin tachado) | 2 vueltas | oferta postcompra creada por conector descuenta sobre el precio de venta | postcompra-constructor: al crear, precio base (USD y fijo del mercado) = tachado y descuento 75%; downsell = mismo precio final con su % real; textos solo con tokens |
| Downsells con "metà prezzo / 50%" fijo | 2 vueltas | texto escrito a mano con numero | ningun % ni "mitad" escrito a mano en postcompra: solo {discount}/{compare}/{price} |
| Checkout con barra "3 persone stanno acquistando" | 1 | opcion por defecto de la tienda nueva | landing-constructor: ocultar_barra_compradores=true al crear la tienda |
| Carrusel con 3 paginas repetidas y de otro libro | 1 | imagenes no comparadas con el ebook real | landing-constructor: carrusel con 6 paginas interiores distintas del PDF real, comparadas por hash |
| Portada hero con recuadro crema | 1 | chequeo da OK por extension .png | landing-constructor: verificar alfa 0 en las 4 esquinas del PNG vivo |
| APROBAR de landing no grabado | 3 auditorias extra | el hook graba solo cuando el auditor TERMINA como agente nuevo; re-auditar con SendMessage (reanudar) no deja el sello | re-auditoria = SIEMPRE Agent nuevo con prompt angosto, nunca SendMessage |
| Chat de ~300k | - | todo en un chat | al pasar 150k con etapas abiertas: /orden y seguir en chat nuevo leyendo estado.md |

## Orden optimo la proxima vez (tramo Meta + activar)
1. `chequeo-lanzamiento.py <oferta>` -> lanzar EN UNA TANDA los auditores que falten (landing, postcompra, video, congruencia).
2. Mientras auditan: `payload-meta.py` -> meta-armador crea conjunto + anuncios + mejoras IA (o el orquestador copia los JSON literal).
3. meta-auditor (agente nuevo). Fallas -> constructor -> agente auditor NUEVO.
4. chequeo verde -> activar -> leer en vivo -> barrido regla 65 -> estado.md.

## Lo que salio bien (repetir)
- Auditores en paralelo con prompt angosto y salida corta.
- Precios decididos por Claude sin frenar (regla Vigentes): camino (a) ejecutado en una vuelta.
- No se sello nada a mano: el permiso que lo freno estuvo bien.
- Barrido regla 65 en 2 lecturas (draft vacio + 1 campana).

Relacionadas: [[ingenieria-inversa-lanzamiento-habla-ninos-it-2026-11-22]], [[ingenieria-inversa-lanzamiento-fegato-uomini-it-2026-11-21]].
