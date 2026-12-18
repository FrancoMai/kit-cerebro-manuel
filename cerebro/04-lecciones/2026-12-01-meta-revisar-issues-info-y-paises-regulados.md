---
type: leccion
created: 2026-12-02
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-12-01 (correccion de Franco 2026-12-02)"
validada: 2026-12-02
---
# Revisar issues_info y paises regulados al crear o migrar

## Punto clave
Un conjunto ACTIVE no prueba que entregue en todos sus paises. Al crear, clonar o migrar: leer issues_info de conjuntos y anuncios (debe dar vacio). Pais regulado sin identidad (error 3858817): NO se saca del geo (Franco 2026-12-02); lo resuelve Claude solo, sin pedirselo a Franco: SG/TW con la identidad del portfolio (singapore_/taiwan_universal_* = <ID>); Tailandia y el resto ("Otras ubicaciones") con <TU_LLC>: regional_regulation_identities universal_beneficiary y universal_payer = <ID> (Franco 2026-12-02: 'lo haces vos').

## Caso
Migracion a CP CEREBRO: Japon Idioma incluia TH. SG y TW aceptan la identidad del portfolio por API; TH no acepta thailand_universal_*; va por universal_beneficiary/payer = <TU_LLC> (verificado: issues_info vacio). El original en francia tenia la misma situacion.
