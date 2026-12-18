# Planes de edicion dopaminica (molde). Un plan por video; armar3.py lo lee por nombre.
# Insertos por palabra: (frase, "inicio de la palabra"); frase 0 = gancho, las frases son las del guion.json
# del proyecto (tramo 1 + tramo 2 en orden). Las cartas/mazos copian el diseno REAL del producto: textos reales,
# nunca inventados. Reemplaza todo lo que esta entre <...> con los datos de la oferta antes de armar.
MARCA = "<MARCA LOCAL DE LA OFERTA>"  # la del mercado, nunca la de otro pais ni la de la referencia
CTA = ["👇 TAP THE\nBUTTON BELOW 👇", f"Get {MARCA} today 🔥"]  # traducir al idioma del video
MAZOS = dict(tipo="mazosReal", nombres=["<MAZO 1>", "<MAZO 2>", "<MAZO 3>"], paquete="DECK", marca=MARCA,
             iconos=["gota", "gotaLlena", "gota"])


def carta(numero, icono, titulo, texto, pie):
    """Replica de una carta real del producto. icono: gota | gotaLlena | corazon."""
    return dict(tipo="cartaReal", marca=MARCA, numero=numero, icono=icono, titulo=titulo, texto=texto, pie=pie)


def base(proy, **k):
    return dict(proy=proy, velocidad=1.25, badge="<N> IN 1", cta=CTA,
                banner_cuerpo=k.pop("banner_cuerpo", f"🔥 {MARCA} · <CATEGORIA DEL PRODUCTO>"),
                recordatorio={"texto": "👇 TAP THE BUTTON TO GET IT", **k.pop("recordatorio")}, **k)


PLANES = {
 # Ejemplo de estructura (no se sube): proyecto "ejemplo-01-selfie" creado con v3_proyectos.py.
 "ejemplo-01-selfie": base("ejemplo-01-selfie",
    banner_gancho="<GANCHO CORTO EN MAYUSCULAS> 😈",
    claves="<palabras del guion que se resaltan en el subtitulo>".split(),
    emojis={"<palabra>": "🔥", "button": "👇"},
    recordatorio={"en": (3, "<palabra>"), "dur": 2.2},
    timer={"en": (3, "<palabra>"), "hasta": (3, "<palabra>"), "desde": 120, "etiqueta": "<ETIQUETA>"},
    inserts=[
     {**carta("I", "gota", "<Titulo real de la carta>", "<Texto real de la carta>", "<PIE DE LA CARTA>"),
      "en": (1, "<palabra>"), "hasta": (1, "<palabra>")},
     {"tipo": "imagen", "src": "img/<imagen>.jpg", "modo": "blur", "sticker": "🔥", "en": (2, "<palabra>"), "hasta": (2, "<palabra>")},
     {**MAZOS, "en": (3, "<palabra>"), "hasta": (3, "<palabra>"), "marcas": [(3, "<palabra>"), (3, "<palabra>")]},
    ]),
}
