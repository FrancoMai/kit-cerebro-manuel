# Propuesta aprendiz: issues_info y paises regulados (ADD)

Senal: conjunto ACTIVE que no entrega en un pais; issues_info error 3858817 SOFT_ERROR; cuenta sin anunciante/pagador verificado.
Causa raiz: el control de migracion/armado solo miraba effective_status, no issues_info ni paises regulados vs identidad verificada de la cuenta.

## Leccion propuesta: 04-lecciones/2026-12-01-meta-revisar-issues-info-y-paises-regulados.md
---
type: leccion
created: 2026-12-01
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Revisar issues_info y paises regulados al crear o migrar campanas
## Punto clave
effective_status ACTIVE no prueba que entregue. Leer issues_info de conjuntos y anuncios: debe dar vacio. Pais regulado (TH, TW, SG, AU, IN...) sin regional_regulation_identities verificadas en la cuenta = sacarlo del geo o verificar.
## Accion
Al crear, clonar o migrar a otra cuenta: (1) GET issues_info en cada conjunto y anuncio; (2) cruzar paises del geo con regulados y la identidad de la cuenta; (3) sin identidad: quitar el pais y anotarlo. Ejemplo: migracion a cuenta nueva, conjunto de idioma con TH, error 3858817, se quito TH.

## Linea INDEX (meta-ads)
- Conjunto activo sin entrega / error 3858817 -> leer issues_info y quitar paises regulados sin identidad verificada [[2026-12-01-meta-revisar-issues-info-y-paises-regulados]]

## Linea checklist (meta-armador, meta-auditor, script de migracion)
- 2026-12-01 meta-armador/meta-auditor: al crear o migrar, exigi issues_info vacio en conjuntos y anuncios y quita paises regulados sin identidad verificada [[2026-12-01-meta-revisar-issues-info-y-paises-regulados]]

## Parche
meta-auditor y meta-armador, seccion CERO BORRADORES (linea 83/90): agregar la linea de checklist despues. auditar.py de migracion: sumar fields=issues_info y fallar si no esta vacio.
Accion: ADD. Recurrencia: no (1ra vez).
