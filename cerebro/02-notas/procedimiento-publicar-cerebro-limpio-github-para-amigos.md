---
type: procedimiento
created: 2026-11-25
tags: [cerebro-ia]
status: activo
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-25"
---

# Publicar el cerebro limpio en GitHub para que amigos lo repliquen

> VIGENTE (Franco, 2026-11-26; torre 2026-12-10): la copia para terceros va a un repo PRIVADO PROPIO de Franco, nunca al repo del kit de Lautaro (2docerebro-lautaro-cuvalo es SOLO LECTURA). Y solo cuando Franco lo pide: nada del kit sin consultarle. Donde abajo dice "repo del kit", leer "repo privado propio".

## Punto clave
Cuando Franco pida "subi los cambios del cerebro a GitHub / el repo de Lautaro para mis amigos": se sube una COPIA limpia con marcadores, a una rama nueva, y se le da SIEMPRE a Franco un prompt corto para que sus amigos lo pasen a su Claude. Nada del cerebro real cambia (Franco, 2026-11-25). Herramienta: `py -3 -I ~/herramientas/publicar-kit-limpio.py <carpeta_salida>`.

## Pasos
1. Clonar el repo del kit en la carpeta temporal de la sesion (NO usar la carpeta 2docerebro-lautaro-cuvalo: es solo lectura, regla 36). Crear la rama `franco-mejoras`. Probar permiso con `git push --dry-run` a una rama de prueba.
2. Correr `publicar-kit-limpio.py <clon>/version-franco`. Copia CLAUDE.md, agentes, skills propias, comandos, herramientas (codigo) y 04-lecciones, y reemplaza: IDs de 13+ digitos -> `TU_ID`, claves -> `TU_CLAVE_SECRETA`, mails -> `<EMAIL>`, ofertas/niches/tiendas -> `<TU_OFERTA>` / `<URL>`, empresa -> `<TU_EMPRESA>`, ruta de PC -> `C:\Users\TU_USUARIO`, personas -> `el-dueno`, `el-mentor`, `el-creador-del-kit`, `otra-persona`.
3. Excluye siempre: notas, diario, memoria, HOT, `_staging`, `.env`, perfil del navegador (chrome-ojos, ~390 MB con cookies), estado de turnos, planes y tokens json, imagenes/videos, skills de terceros (synced, emilkowalski-skills), package-lock.
4. Escaneo estricto de la SALIDA (no de la fuente): grep de nombres de ofertas y personas, `[0-9]{13,}`, mails, prefijos de claves (sk-, AIza, eyJ, EAA, ghp_). Si queda algo real, ampliar la lista OFER del script y regenerar. Falsos positivos conocidos: "Vanilagy" (sponsor de una libreria).
5. Escribir `LEEME-PRIMERO.md` dentro de la carpeta (tabla de marcadores y como replicar), commit local, `git push -u origin franco-mejoras`. Verificar que `git rev-parse HEAD` y `git ls-remote` den el mismo hash. NUNCA push a main.
6. Avisar a Franco con el link de la rama y darle el PROMPT PARA AMIGOS (abajo). Es parte obligatoria de la entrega.

## Prompt para amigos (copiar tal cual)
```
Entra al repo privado de GitHub 2docerebro-lautaro-cuvalo, rama franco-mejoras, carpeta version-franco (clonalo en una carpeta aparte, SOLO LECTURA: no copies ni cambies nada de mi cerebro todavia). Lee primero LEEME-PRIMERO.md y despues analiza todo: cerebro/CLAUDE.md, claude/agents, claude/skills, claude/commands, herramientas y cerebro/04-lecciones.

Despues compara contra MI cerebro (mi CLAUDE.md, mis skills, agentes y herramientas) y explicame en palabras simples:
1. Que hay y para que sirve cada parte.
2. Que choca con lo mio o lo contradice (reglas, flujos, precios, metodos).
3. Que ya tengo igual o parecido.
4. Que me conviene sumar y que no, con el motivo.
5. Que marcadores (TU_ID, <TU_OFERTA>, TU_CLAVE_SECRETA, etc.) tengo que completar con lo mio.

No apliques nada. Mostrame el informe y espera mi OK antes de copiar o modificar cualquier archivo.
```
Requisitos del amigo: invitacion al repo en GitHub y git con su sesion iniciada.

## Hecho la primera vez
2026-11-25: rama `franco-mejoras`, commit e7774c9, 618 archivos en `version-franco/`; `main` de Lautaro intacto. Las reglas muestran el metodo (precios, presupuestos, horarios) pero ningun dato de ofertas.
