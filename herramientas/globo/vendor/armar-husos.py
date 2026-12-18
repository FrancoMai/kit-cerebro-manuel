"""Arma vendor/husos.json: el huso horario de cada país, para la hora local del globo.

Sale de la tabla de husos del sistema (/usr/share/zoneinfo/zone.tab): un huso por país
(el primero de la tabla). Los países grandes con varios husos llevan las ciudades a mano.
Formato: {"IT": [["", "Europe/Rome"]], "US": [["Nueva York", "America/New_York"], ...]}
Uso: python3 vendor/armar-husos.py
"""
import json
import pathlib

AQUI = pathlib.Path(__file__).parent
VARIOS = {  # el primero es el que se muestra como hora del país
    "US": [["Nueva York", "America/New_York"], ["Chicago", "America/Chicago"],
           ["Denver", "America/Denver"], ["Los Ángeles", "America/Los_Angeles"]],
    "MX": [["Ciudad de México", "America/Mexico_City"], ["Cancún", "America/Cancun"], ["Tijuana", "America/Tijuana"]],
    "BR": [["São Paulo", "America/Sao_Paulo"], ["Manaos", "America/Manaus"]],
    "CA": [["Toronto", "America/Toronto"], ["Vancouver", "America/Vancouver"]],
    "AU": [["Sídney", "Australia/Sydney"], ["Perth", "Australia/Perth"]],
    "RU": [["Moscú", "Europe/Moscow"]],
    "UA": [["", "Europe/Kiev"]],
    "UZ": [["", "Asia/Tashkent"]],
    "XK": [["", "Europe/Belgrade"]],  # Kosovo no está en la tabla
}

husos = {}
for linea in (pathlib.Path("/usr/share/zoneinfo/zone.tab")).read_text().splitlines():
    if linea.startswith("#") or not linea.strip():
        continue
    cc, _, tz = linea.split("\t")[:3]
    husos.setdefault(cc, [["", tz]])
husos.update(VARIOS)
(AQUI / "husos.json").write_text(json.dumps(husos, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
print("[ok]", len(husos), "países ->", AQUI / "husos.json")
