#!/usr/bin/env python3
"""hook-antes-de-afirmar.py — UserPromptSubmit.

POR QUE EXISTE
  Una vez el dueño preguntó si se podían cargar videos a Meta Ads vía MCP.
  Se revisó su máquina (~/.claude.json, ~/herramientas, la lista de tools) y se
  contestó "no existe un MCP oficial de Meta". Falso: Meta abrió los Ads AI
  Connectors el 29/04/2026 y el endpoint estaba vivo. No se corrió NI UNA
  búsqueda. Se respondió una pregunta sobre el mundo con evidencia sobre su
  disco.

  Es hermano de [[2026-07-28-cerebro-ia-cero-resultados-no-es-no-existe]], un
  paso más atrás: allá la búsqueda dio cero, acá no hubo búsqueda.

  Y es hermano de [[2026-07-28-cerebro-ia-compuerta-antes-de-entregar]] en cómo
  se resuelve: una lección que depende de que el agente se acuerde de leerla no
  es una compuerta. Esto lo ejecuta el harness, en cada prompt.

QUE HACE
  Si el prompt huele a pregunta sobre qué soporta HOY una plataforma de
  terceros, inyecta la regla antes de que el modelo empiece a pensar.
  Nunca bloquea: sale 0 siempre. Si no matchea, calla y no cuesta nada.

POR QUE EN PYTHON Y NO EN BASH
  El dueño puede dictar por voz: los prompts llegan con tildes y sin ellas, indistinto.
  `sed y///` de BSD no transforma multibyte — falla en silencio y el hook queda
  mudo sin que nadie se entere. unicodedata lo hace bien.
"""
import json
import re
import sys
import unicodedata

# Windows: con la salida redirigida (así la lee Claude Code) Python escribe en
# cp1252: revienta al imprimir ✓ o →, y lee mal (o se cae) con el texto en UTF-8.
for _flujo in (sys.stdin, sys.stdout, sys.stderr):
    try:
        _flujo.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


# Eje 1 — se nombra una plataforma o superficie de terceros.
PLATAFORMA = r"""
meta|facebook|instagram|whatsapp|shopify|google|tiktok|youtube|stripe|paypal|
mercadopago|mercado pago|zoom|notebooklm|higgsfield|elevenlabs|eleven labs|miro|
openai|chatgpt|gemini|claude|anthropic|cursor|n8n|zapier|make|drive|gmail|skool|
\bapi\b|\bmcp\b|\bsdk\b|\bcli\b|webhook|oauth|graph|pixel|dominio|hosting|\bdns\b|
liquid|dawn|wordpress|klaviyo|hotmart|clickbank
"""

# Eje 2 — la pregunta es sobre capacidad, límite, precio o existencia.
CAPACIDAD = r"""
se puede|se pueden|se podria|podemos|podes|puedo|podria|hay forma|hay manera|
hay modo|existe|existen|hay algun|hay alguna|hay algo|soporta|soportan|permite|
permiten|acepta|aceptan|deja|dejan|sirve para|funciona con|se conecta|conexion|
conectar|integrar|integracion|limite|limites|cuota|cupo|precio|cuesta|gratis|
requisito|requisitos|hace falta|necesito|necesita|version|actualiz|novedad|
nuevo|nueva|ahora|todavia|ya se puede|disponible
"""


def pelar(texto):
    """Minúsculas y sin tildes: con dictado por voz llega de las dos formas."""
    plano = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in plano if unicodedata.category(c) != "Mn")


def limpiar(bloque):
    # Las alternativas vienen en varias líneas por legibilidad; se re-arman
    # respetando los espacios internos ("mercado pago", "ya se puede").
    partes = [p.strip() for p in bloque.strip().replace("\n", "").split("|")]
    return re.compile("|".join(p for p in partes if p))


RE_PLATAFORMA = limpiar(PLATAFORMA)
RE_CAPACIDAD = limpiar(CAPACIDAD)

AVISO = """
COMPUERTA · esta pregunta es sobre el MUNDO, no sobre la máquina del dueño.

1) Revisar su disco (config, ~/herramientas, la lista de tools) responde "¿lo
   tengo conectado?". NO responde "¿existe?" ni "¿se puede?". Son dos preguntas
   distintas y la segunda NUNCA se contesta de memoria.

2) Antes de escribir "no existe", "no se puede", "no hay", "X no publica",
   "todavía no lo soportan": buscar. Fuente oficial primero (doc del proveedor,
   changelog, blog de developers), y si se puede, tocar el endpoint real. Estas
   superficies cambian todos los meses; el corte de conocimiento del modelo no
   es evidencia de nada.

3) Marcar la procedencia de cada afirmación fuerte, para que el dueño la pueda
   auditar sin tener que creer en la palabra:
     · verificado en vivo  — lo probé contra el endpoint / lo corrí
     · doc oficial         — está en la documentación del proveedor
     · terceros            — blog o artículo, sin confirmar en la doc
     · de memoria          — NO ENTREGAR ASÍ si la respuesta depende de eso
   Si algo queda en "de memoria" y la decisión cuelga de ahí, buscalo antes.

4) Una respuesta larga y bien armada no se auto-delata como desactualizada.
   Cuanto más completa te salga, más vale chequear el cimiento.
"""


def main():
    try:
        prompt = json.load(sys.stdin).get("prompt", "")
    except (json.JSONDecodeError, ValueError):
        return
    if not prompt:
        return
    p = pelar(prompt)
    if RE_PLATAFORMA.search(p) and RE_CAPACIDAD.search(p):
        print(AVISO)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass  # un hook que rompe la sesión es peor que un hook que no avisa
    sys.exit(0)
