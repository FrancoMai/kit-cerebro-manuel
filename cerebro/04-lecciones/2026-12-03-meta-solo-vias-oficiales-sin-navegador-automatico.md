---
type: leccion
created: 2026-12-03
tags: [meta-ads, cerebro-ia]
status: activa
moc: moc-meta-ads
source: "Franco, sesion 2026-12-03 (aviso de Meta: actividad sospechosa, cambiar contrasena) + doc oficial de Meta"
---
# Meta: solo vias oficiales, nunca el navegador manejado por script con la cuenta de Franco

## Punto clave
Meta le aviso a Franco "actividad sospechosa" en su cuenta personal. Los Terminos de Meta (3.2.3) prohiben entrar a sus productos por medios automaticos sin permiso, aunque sea con la sesion iniciada. La politica de Integridad de cuentas suma el scripting fuera de las vias autorizadas. Nosotros manejabamos el Administrador de anuncios con su sesion desde el Chrome de trabajo, por script y en una ventana oculta.

## Accion
- Todo lo de Meta va por la API oficial (Graph, token del usuario del sistema de la app). El navegador con la sesion de Franco no se automatiza en facebook.com ni en adsmanager: ni lecturas, ni capturas, ni clicks por CDP.
- Lo que la API no hace: SOLO por Claude in Chrome (extension en el Chrome diario de Franco: mismo equipo, ventana visible, permisos por sitio y revision de cada accion; doc oficial de Anthropic). Pocas acciones, ritmo humano, nunca en lote ni en tareas de madrugada. El Chrome de trabajo (perfil aparte, puerto de depuracion 9333, ventana oculta) nunca entra a Facebook. EXCEPCION: Biblioteca de Anuncios = Chrome de trabajo SIN login, en ventana privada (`turnos.py pestana` la abre asi solo; cdp-page.js frena si hay sesion); nunca loguearse para eso (Franco 2026-12-03). Borradores = 100% API; apelaciones = Claude in Chrome en Chrome (Inicio de ayuda para empresas > Solicitar revision; Graph no apela, Franco 2026-12-04); solo CONTAR borradores (la API no los muestra todos) va por Claude in Chrome. Sigue siendo automatizacion para Meta: baja el riesgo, no lo borra.
- Medidores de la API en cada respuesta (x-business-use-case-usage): con 25% o mas, frenar. La app esta en development_access, el nivel con menos cupo (verificado en vivo 2026-12-03).
- Nunca usar otra cuenta, portfolio o pagina para seguir con lo mismo despues de una baja: la politica de Integridad de cuentas lo cuenta como evadir la sancion. Primero se averigua el motivo y se apela.
- CERRADO (Franco 2026-12-03): la cuenta "francia" quedo dada de baja por actividad sospechosa, muy probablemente por nuestros accesos de mas a Meta; no hay apelacion ni pedido de motivo pendiente. Franco ya tiene verificacion en 2 pasos y NO cambia la contrasena: no volver a pedirselo ni listarlo como pendiente. La unica respuesta es ser mas rigurosos (esta leccion).
- Token CAPI sin navegador: el del usuario del sistema sirve en todos los pixeles (17/17 con evento de prueba, 2026-12-03); se carga por el conector de Impultienda.
- Fuentes: facebook.com/terms (3.2.3), transparency.meta.com/policies/community-standards/account-integrity, developers.facebook.com/docs/graph-api/overview/rate-limiting, facebook.com/business/help/<ID>.
Relacionadas: [[2026-12-02-meta-cambios-masivos-de-a-uno-con-medidores]]
