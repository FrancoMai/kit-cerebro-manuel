---
type: leccion
created: 2026-11-28
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Apelacion abierta en Meta: el anuncio sigue diciendo DISAPPROVED

## Punto clave
Con la apelacion abierta, effective_status sigue en DISAPPROVED; no es un nuevo rechazo. El estado real y el motivo
solo se leen en el editor standalone de Ads Manager: "El <fecha> solicitaste una revision de tu anuncio" = pendiente.
ads_get_errors y Graph (ad_review_feedback) no traen el motivo.

Accion: todo vigia de apelacion decide asi: pendiente = texto "solicitaste una revision" en el editor; aprobado =
effective_status ACTIVE/en entrega; rechazado = editor sin ese texto y con rechazo nuevo posterior a la fecha de la
solicitud. Probar el marcador contra el anuncio real antes de dejar la tarea programada.
Caso: anuncio apelado 2026-11-28, el primer marcador ("En revision") dio falso RECHAZADO.


## Recurrencia 2026-12-05: quien vigila los rechazos (Franco)
Que paso: cada apelacion armaba un vigia suelto por oferta (RO 28/11, EE 04/12); 2 rechazos de otras campanas (Grecia, Rumano) no los miraba nadie y los vio Franco. Al corregir, apague por error el vigia de Estonia (lanzamiento).
Regla (dos capas): campana de menos de 72 h = la cuida el meta-vigia de SU lanzamiento, nunca se apaga. Despues, y todo lo demas = Cerebro-Vigia-Rechazos (~/herramientas/vigia-rechazos.py, cada 10 h, CP CEREBRO + CP CEREBRO 2): 1 sola apelacion por anuncio (Claude in Chrome, 09-21 AR); rechazado otra vez = trabajador lo rehace tapando el autor abajo. Registro: _staging/vigia-rechazos/registro.json.
Senal: estas por apelar o armar un vigia de rechazos -> anota la apelacion en el registro; no crees scripts vigia-apelacion-<pais> ni apagues el vigia de un lanzamiento.
