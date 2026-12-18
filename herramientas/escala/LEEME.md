# Bots de escala (version de referencia)
Son los bots reales del sistema, limpiados de datos. NO corren solos tal cual: los arma y adapta a tu negocio la skill `/bot-de-escala` (los usa como molde).
- radar_escala.py: busca anuncios que cumplen las 4 condiciones (CPA 45-60 % del ticket, ROAS >= 1,8, 4+ dias, 5+ ventas).
- escala_ejecutor.py: arma la campana de escala (CBO / COSTCAP / BIDCAP) en la cuenta destino.
- escala_tramo.py: mueve el presupuesto de las CBO cada 15 min segun ventas de TIENDA por UTM.
- escala_subas.py: sube/baja pujas y presupuestos (ROAS < 1,0 -> x0,6; < 1,15 -> x0,8; piso 20 USD).
- escala_lector.py: lee gasto de Meta (solo lectura).
Config: copiar escala-config.ejemplo.json a ~/herramientas/escala-config.json.
