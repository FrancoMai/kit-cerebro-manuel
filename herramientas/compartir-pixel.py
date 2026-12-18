"""Comparte un pixel con una cuenta publicitaria (Graph API). Uso: py -3 compartir-pixel.py <pixel_id> <account_id sin act_>
Autorizado por Franco 2026-12-14 (todo automatico, sin pedirle nada del pixel)."""
import sys
sys.path.insert(0, r"~\herramientas")
import meta_ads as m
px, cuenta = sys.argv[1], sys.argv[2]
r = m._pedir("GET", f"/{px}", params={"fields": "owner_business{id},name"})
biz = r["owner_business"]["id"]
print(m._pedir("POST", f"/{px}/shared_accounts", params={"account_id": cuenta, "business": biz}))
print(m._pedir("GET", f"/{px}/shared_accounts", params={"business": biz, "fields": "id,name"}))
