"""Molde de tanda UGC (metodo 6C + edicion dopaminica). Escenarios variados, persona real, producto en la mano.
Crea las carpetas del metodo 6C (persona, voz, idioma, cola, guion, manos, encuadre) y fotos-<tanda>.json.
Uso: TANDA=<carpeta-en-_staging> python3 v3_proyectos.py
Antes de correrlo: completa PRODUCTO (como se ve lo que sostiene), REF (foto real del producto subida a ApiMart),
PERSONAS y G (guiones) con los datos de la oferta. Nada de esto se inventa: sale de la oferta y de sus winners."""
import json, os, re

PROY = os.path.expanduser("~/herramientas/metodo-6c/proyectos")
STG = os.path.expanduser("~/cerebro/_staging/" + os.environ.get("TANDA", "ugc-tanda"))
REF = "<URL de la foto real del producto en ApiMart (dorso de la carta, tapa, mockup)>"
COLA = open(os.path.join(PROY, "..", "plantillas", "cola.txt")).read().strip()
PRODUCTO = ("<describe en ingles el producto que sostiene, exactamente como la imagen de referencia: forma, colores, "
            "bordes, emblema; sin texto>")

ESC = {
    "selfie": {
        "camara": "Vertical 9:16 front-camera selfie taken at arm's length, slightly above eye level, her near arm extending toward the camera and cut by the frame edge (the phone itself is never visible); her head about 24% of the picture height, background visible around her head.",
        "encuadre": "Vertical 9:16 front-camera selfie framing at arm's length, slightly above eye level, shallow depth of field, warm evening lamp light.",
        "manos": "One of her arms extends toward the camera out of frame (she is filming herself) and stays still; her other hand holds the product near her cheek, its back to the camera, and may move a little with small natural gestures. The camera is never visible: no phone, no camera and no tripod anywhere in the frame.",
        "pose": "She lies propped on one elbow on her bed against soft pillows, holding the product near her cheek",
    },
    "restaurante": {
        "camara": "Vertical 9:16 medium close-up from across the restaurant table at eye level (not a selfie), the camera far enough that her head is about 23% of the picture height, background visible around her head.",
        "encuadre": "Vertical 9:16 medium close-up from across the restaurant table at eye level, the camera is fixed, shallow depth of field, warm candlelight.",
        "manos": "She holds the product in one hand near her face, its back to the camera; her other hand rests on the table near her wine glass. Small natural gestures only. The camera is fixed and never visible: no tripod, no phone and no camera anywhere in the frame.",
        "pose": "She sits at a small candlelit restaurant table, leaning slightly toward the camera, holding the product up near her face",
    },
    "podcast": {
        "camara": "Vertical 9:16 medium close-up from a fixed camera at eye level (not a selfie), her head about 23% of the picture height, background visible around her head.",
        "encuadre": "Vertical 9:16 medium close-up of a podcast host from a fixed camera at eye level, shallow depth of field, warm moody studio light.",
        "manos": "A black broadcast microphone on a boom arm sits in front of her, to the side of her mouth (never covering her lips). She holds the product in one hand, its back to the camera; her other hand rests on the desk. Small natural gestures. No phone and no camera anywhere in the frame.",
        "pose": "She sits at a podcast desk wearing over-ear headphones around her neck, a black broadcast microphone on a boom arm beside her mouth, holding the product up",
    },
    "pareja": {
        "camara": "Vertical 9:16 medium shot from a fixed camera at eye level (not a selfie), both of them in frame, her head about 20% of the picture height.",
        "encuadre": "Vertical 9:16 medium shot of a couple on a sofa from a fixed camera at eye level, shallow depth of field, warm evening lamp light. Only she talks.",
        "manos": "She holds the product in one hand near her chest, its back to the camera. Her partner sits close beside her with his arm around her shoulders, smiling and glancing at her; he never speaks and barely moves. No phone, no camera and no tripod anywhere in the frame.",
        "pose": "She sits on a velvet sofa with her partner close beside her, his arm around her shoulders, he smiles at her with curiosity; she holds the product near her chest",
    },
    "auto": {
        "camara": "Vertical 9:16 front-camera selfie taken at arm's length inside a parked car, slightly above eye level, her near arm extending toward the camera and cut by the frame edge (the phone itself is never visible); her head about 24% of the picture height.",
        "encuadre": "Vertical 9:16 front-camera selfie framing at arm's length inside a parked car, shallow depth of field, soft dusk light through the windows.",
        "manos": "She sits in the driver's seat with the seatbelt on; one arm extends toward the camera out of frame (she is filming herself) and stays still; her other hand holds the product near her face, its back to the camera. No phone and no camera anywhere in the frame.",
        "pose": "She sits in the driver's seat of a parked car at dusk with the seatbelt on, holding the product near her face",
    },
    "chimenea": {
        "camara": "Vertical 9:16 medium close-up from a fixed camera at eye level (not a selfie), her head about 23% of the picture height, background visible around her head.",
        "encuadre": "Vertical 9:16 medium close-up from a fixed camera at eye level, shallow depth of field, warm firelight and candlelight.",
        "manos": "She holds the product in one hand near her chin, its back to the camera; her other hand rests on the armrest. Slow, magnetic, small gestures. No phone, no camera and no tripod anywhere in the frame.",
        "pose": "She sits in a dark velvet armchair next to a lit fireplace and candles, holding the product near her chin",
    },
}

PERSONAS = {
    # nombre del proyecto: (idioma, escenario, descripcion de la persona en ingles: edad, rasgos, pelo, ojos, labios,
    # piel con poros, ropa vestida y sin escote). Una persona distinta por video.
    "ejemplo-01-selfie": ("en", "selfie", "<Name>, a strikingly attractive woman in her late 20s with a magnetic gaze: <rasgos>"),
}

# guiones: (escrito, dicho|None). 5 frases de 16-20 palabras; frase 1 = GANCHO con el producto en la mano.
# Citar contenido REAL del producto. Sin escasez ni testimonios inventados. Ultima frase = CTA.
G = {
 "ejemplo-01-selfie": [
  ("<gancho: prohibicion, reto o pregunta, con el producto en la mano>", None),
  ("<contenido real del producto, 1>", None),
  ("<contenido real del producto, 2>", None),
  ("<que es el producto, con la marca local>", None),
  ("<CTA: Tap the button below...>", None)],
}

IDIOMA = {
 "en": {"codigo": "en", "nombre": "English", "acento": "Accent: native General American English, natural and clear pronunciation.",
        "inicio": "Umm, so, the the game, I- I mean, uh, you know, verbatim with repeats."},
 "fr": {"codigo": "fr", "nombre": "French", "acento": "Accent: native French from France (Paris), natural and clear pronunciation.",
        "inicio": "Euh, alors, le, le jeu, je- je veux dire, euh, tu vois, mot pour mot avec des répétitions."},
}
VOZ = ("Voice: a female {lengua} voice in her {edad}, medium pitch, warm, friendly and confident, natural brisk delivery at "
       "roughly 2.7 words per second, no long pauses, no breaths between sentences, never salesy. The same voice in every clip.")
ENC_BASE = ("IDENTICAL framing to the reference image in every clip: same distance to the camera, same head size, the same "
            "objects in the same places behind her; the camera does not move, zoom or reframe. {esc} She speaks directly to "
            "the camera like a friend sharing a secret, warm, confident and magnetic, no dead air. She starts speaking "
            "immediately, from the first frame.")


def duracion(f):
    pal = len(f.split()); pa = len(re.findall(r"[,.?!;:](?=\s+\S)", f)); ef = pal + 2 * pa
    return 4 if ef <= 7 else 6 if ef <= 13 else 8


fotos = []
for nombre, (lang, esc, persona) in PERSONAS.items():
    c = os.path.join(PROY, nombre)
    os.makedirs(c, exist_ok=True)
    e = ESC[esc]
    per = persona + f". {e['pose']}: {PRODUCTO}."
    open(os.path.join(c, "persona.txt"), "w").write(per + "\n")
    edad = re.search(r"in her (late 20s|early 30s|mid 30s|around 30|late 20s)", persona)
    edad = edad.group(1) if edad else "early 30s"
    edad = "early 30s" if edad == "around 30" else edad
    open(os.path.join(c, "voz.txt"), "w").write(VOZ.format(lengua="American English" if lang == "en" else "French", edad=edad) + "\n")
    json.dump(IDIOMA[lang], open(os.path.join(c, "idioma.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(c, "cola.txt"), "w").write(COLA + "\n")
    open(os.path.join(c, "manos.txt"), "w").write(e["manos"] + "\n")
    open(os.path.join(c, "encuadre.txt"), "w").write(ENC_BASE.format(esc=e["encuadre"]) + "\n")
    clips = []
    for i, (esc_txt, dicho) in enumerate(G[nombre]):
        d = dicho or esc_txt
        clips.append({"escrito": esc_txt, "dicho": d, "duracion": max(6, duracion(d))})
    json.dump({"nota": f"{nombre}", "tramos": [clips[:3], clips[3:]]}, open(os.path.join(c, "guion.json"), "w"),
              ensure_ascii=False, indent=1)
    prompt = ("There is NO reference image for the person: create her from this description. The reference image shows ONLY "
              "the product she holds: copy it exactly as in the reference.\n"
              "iPhone photo, a still from a vertical 9:16 front-camera video, candid, real UGC vibe, slight grain, natural "
              "colors, no beauty filter; she is gorgeous but real.\n"
              + persona + ". Visible skin detail with pores, small natural asymmetry, a few loose hairs; no smoothing.\n"
              "TEETH: real natural teeth, slightly ivory/off-white with soft shadows between them; NOT bright white, NOT veneers.\n"
              + e["camara"] + " " + e["pose"] + ": " + PRODUCTO + ". Mouth slightly open mid-sentence, looking straight into the "
              "lens with a magnetic, knowing look, head level, no closed-lip smirk. Five natural fingers.\n"
              "Warm, moody evening light from one side, gentle shadows, no blown highlights. Everyone fully clothed, no "
              "lingerie, no cleavage.\nNo camera, no phone, no tripod anywhere in the picture. No text, no letters, no logos "
              "on any object, no watermark, no distortion.")
    for v in ("a", "b"):
        fotos.append({"slug": f"{nombre}-{v}", "prompt": prompt, "size": "9:16", "resolution": "2k", "refs": [REF]})
    print(nombre, [len(c["dicho"].split()) for c in clips], [c["duracion"] for c in clips])
os.makedirs(STG, exist_ok=True)
json.dump(fotos, open(os.path.join(STG, "fotos-" + os.path.basename(STG) + ".json"), "w"), ensure_ascii=False, indent=1)
print(len(fotos), "fotos")
