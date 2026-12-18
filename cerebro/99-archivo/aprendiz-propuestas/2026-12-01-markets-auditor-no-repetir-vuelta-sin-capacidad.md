# Propuesta aprendiz 2026-12-01: auditor no repite vueltas si el bot no tiene la capacidad

Accion: UPDATE (complementa 2026-12-01-markets-bot-valor-bonos-desde-mercado-principal.md, que ya trae el parche de fondo al bot; NO duplicar esa leccion). Recurrencia: 3+ vueltas iguales el mismo dia = checklist dentro del auditor, no agente nuevo.

Senal de deteccion: un auditor de bucle (Vuelta N de 3) devuelve CORREGIR con la MISMA falla que la vuelta anterior y el log del trabajador dice que no puede hacerlo ("no tengo su valor base").
Causa raiz: el lazo auditor->trabajador reintenta igual cuando la falla es una capacidad que falta en el prompt del trabajador, y eso no se arregla repitiendo.

## Parche exacto (no aplicado)
1. markets-auto.prompt.md linea 27: aplicar el parche de la propuesta hermana (valor base del bono = valor_mostrado del mercado principal -> moneda local -> redondo; contar precios_fijos = productos + bonos).
2. markets-auditor.prompt.md, despues de la linea 1, agregar:
"Si esta falla es IGUAL a la de la vuelta anterior y el log del bot dice que no puede hacerla, no pidas otra vuelta: cerra CORREGIR con 'CAPACIDAD AUSENTE: <que falta en el prompt del bot>' para el aprendiz."

## Linea de checklist (reglas-de-franco-para-agentes)
- 2026-12-01 | auditores en bucle | Misma falla 2 vueltas y el trabajador no puede = cerrar con CAPACIDAD AUSENTE y parchear su prompt. [[2026-12-01-markets-valor-de-bonos-sale-del-mercado-principal]]

Leccion e INDEX: los de la propuesta hermana (agregar al Punto clave una linea: "falla repetida por capacidad ausente = parche al prompt, no otra vuelta").
Nota: el prompt del auditor llego cortado al orquestador; revisar que {{VUELTA}} y el cuerpo se pasen completos.
