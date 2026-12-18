"""Reglas de atencion al cliente (offline). Sin red, sin credenciales, sin envios.

Sirve para decidir, no para enviar. Ver 02-notas/atencion-*.md.
Ejecutar el chequeo: py -3 reglas.py
"""
import re
from datetime import datetime, timedelta

ACCIONES = ("contestar_directo", "respuesta_estandar", "escalar_franco", "ignorar")
TOPE_ENVIOS_DIA = 60  # ponytail: tope fijo; subir solo si Franco lo pide


def ventana_abierta(ultimo_msg_cliente, ahora, origen="normal"):
    """origen: 'normal' (24 h), 'ctm_ad' o 'privado_comentario' (7 dias)."""
    horas = 24 if origen == "normal" else 24 * 7
    return ahora - ultimo_msg_cliente <= timedelta(hours=horas)


def clasificar_mail(texto, *, es_cliente=True, pide_reembolso=False,
                    insiste=False, amenaza=False, compro_dos_veces=False,
                    ya_respondido_24h=False, envios_hoy=0):
    """Devuelve (accion, motivo). Nunca devuelve 'reembolsar': la plata es de Franco."""
    t = texto.lower()
    if not es_cliente:
        return "ignorar", "no es cliente (aviso, agencia o spam)"
    if amenaza or insiste or compro_dos_veces:
        return "escalar_franco", "amenaza, insistencia o compra doble"
    if ya_respondido_24h:
        return "escalar_franco", "ya se contesto en las ultimas 24 h"
    if envios_hoy >= TOPE_ENVIOS_DIA:
        return "escalar_franco", "tope diario de envios alcanzado"
    if pide_reembolso or re.search(r"reembols|devoluci|refund|me devuelvan", t):
        return "respuesta_estandar", "pide reembolso: estandar sin reembolso, decide Claude (regla 34)"
    return "contestar_directo", "pregunta obvia"


def filtrar_respuesta_publica(texto):
    """True si la respuesta publica puede salir. Descarta links, precios y 'por privado'."""
    t = texto.lower()
    if re.search(r"https?://|www\.|\.com\b|\.ar\b", t):
        return False
    if re.search(r"(us\$|usd|\$|€|ars|\d+\s?(usd|€|ars))", t):
        return False
    if "por privado" in t or "escribinos" in t:
        return False
    return True


def _demo():
    ahora = datetime(2026, 11, 7, 12, 0)
    # ventanas
    assert ventana_abierta(ahora - timedelta(hours=23), ahora)
    assert not ventana_abierta(ahora - timedelta(hours=25), ahora)
    assert ventana_abierta(ahora - timedelta(days=6), ahora, "ctm_ad")
    assert not ventana_abierta(ahora - timedelta(days=8), ahora, "privado_comentario")
    # triage: nunca reembolsar
    assert clasificar_mail("quiero un reembolso") == ("respuesta_estandar", "pide reembolso: estandar sin reembolso, decide Claude (regla 34)")
    assert clasificar_mail("como pago", amenaza=False)[0] == "contestar_directo"
    assert clasificar_mail("oferta", es_cliente=False)[0] == "ignorar"
    assert clasificar_mail("x", insiste=True)[0] == "escalar_franco"
    assert clasificar_mail("x", envios_hoy=60)[0] == "escalar_franco"
    # filtro publico
    assert filtrar_respuesta_publica("Gracias! te paso el detalle en tu bandeja")
    assert not filtrar_respuesta_publica("Mira <URL>")
    assert not filtrar_respuesta_publica("Cuesta 20 USD")
    assert not filtrar_respuesta_publica("escribinos por privado")
    print("reglas.py: chequeo OK")


if __name__ == "__main__":
    _demo()
