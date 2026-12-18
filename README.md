# Kit del cerebro de Franco: segundo cerebro autonomo para vender productos digitales

Copia completa, al 2026-12-18, del sistema con el que Franco opera productos digitales (ebooks) con Meta Ads + Impultienda, manejado por Claude Code. Trae todo: reglas, notas, lecciones, diario de trabajo, skills, agentes, hooks, scripts y la lista de tareas automaticas.

Se quito lo sensible: tokens y claves, mails, telefonos, IDs de cuentas, pixeles, campanas y tiendas, URLs de terceros, nombres de personas y datos de clientes. Donde estaba aparece `<TOKEN_META>`, `<ID>`, `<EMAIL>`, `<URL>`, `act_<CUENTA_META>`, `<tienda>.impultienda.ar`, etc. **Cada `<...>` se reemplaza por lo tuyo.**

## Instalar (para el Claude que lo reciba)

```bash
git clone https://github.com/<usuario-github>/kit-cerebro-manuel.git ~/kit-cerebro
```

Despues decile a tu Claude Code: **"Lee ~/kit-cerebro/README.md y ~/kit-cerebro/cerebro/CLAUDE.md e instala este cerebro para mi."** Ese Claude tiene que hacer esto:

1. **Carpetas.** `cerebro/` va a `~/cerebro` (es el vault y la carpeta de trabajo de Claude Code). `herramientas/` va a `~/herramientas`. `claude-usuario/` (skills, commands, agents, settings.json) va a `~/.claude/`, fusionando con lo que ya exista sin pisar nada.
2. **Requisitos.** Claude Code (CLI o extension de VS Code), Python 3.12 (`py -3` en Windows), Node 20+, git, ffmpeg (videos) y Obsidian (opcional: el activo es el markdown).
3. **Conectores (MCP / claude.ai).** Impultienda (`https://mcp.impultienda.ar/mcp`), Meta Ads, Firecrawl, Google Drive y Playwright. Opcionales: Claude in Chrome y Microsoft Clarity.
4. **Secretos como variables de entorno**, nunca en markdown: `META_TOKEN` (Graph API, system user), token de Impultienda, `FIRECRAWL_API_KEY` (el sistema rota varias cuentas con `firecrawl-rotar.py`), APIMart (imagenes y video), Gemini (voz y traducciones), bot de Telegram (`TELEGRAM_TOKEN` y chat id), tokens de Clarity y Utmiflow. Los scripts leen de `~/herramientas/secretos/` (no viaja) o del entorno: crear esa carpeta con tus propios valores.
5. **Rellenar lo tuyo.** En `cerebro/CLAUDE.md` y en `herramientas/cuentas_meta.py`, `luca-bot-plan.json` y `paginas-por-dominio.json`: tus cuentas publicitarias, paginas, pixeles y moneda. Buscar con `grep -r "<ID>\|act_<CUENTA_META>" ~/cerebro ~/herramientas`.
6. **Rutas.** Los scripts usan `~` (antes era la carpeta de usuario de Franco en Windows). En Mac o Linux, revisar los `.ps1` (PowerShell) y los `py -3`.
7. **Tareas automaticas.** Recrear las de [TAREAS-PROGRAMADAS.md](TAREAS-PROGRAMADAS.md) con el Programador de tareas de Windows (o cron / launchd). Las marcadas "tarea puntual de una oferta" eran de un solo uso: no se recrean. **Las que mueven plata (`escala-vuelta.ps1` / `luca_bot.py --vivo`) se prenden recien despues de probarlas sin `--vivo`.**
8. **Personalizar.** El dueno del cerebro es quien lo usa: reemplazar "Franco" por tu nombre en CLAUDE.md y en las fichas, o dejarlo como referencia. Los criterios son de Franco: confirmalos o cambialos.

## Como funciona (mapa)

- `cerebro/CLAUDE.md`: la constitucion. Todas las reglas en su nucleo, con enlace a la ficha completa (`02-notas/ficha-regla-*.md`). Es lo primero que hay que leer.
- `cerebro/HOT.md`: los hilos abiertos. `01-diario/`: lo que se hizo cada dia desde el dia 1. `04-lecciones/` + `INDEX.md`: errores convertidos en reglas. `03-mocs/`: indices por area.
- `cerebro/.claude/` y `claude-usuario/`: skills (lanzar-oferta, modelar-oferta, clonar-oferta, cola-ofertas, investiga-oferta, gerente, escala-vertical, meta-ads, creativos, anuncios-video, ebook-apimart, postcompra, pricing, etc.), agentes (constructores y auditores por etapa), comandos (/orden, /aprende, /jardin...) y hooks (guardianes: freno de plata, armado de Meta, regla 77, candados, etc.).
- `herramientas/`: el motor.
  - `luca_bot.py`: bot de presupuesto diario (apagar / clavar / escalar / BIDCAP por ROAS real de Impultienda), regla 45.
  - `replica_auto.py` y `ampliacion_idioma.py`: replica automatica de ganadoras y ampliacion por idioma.
  - `cola-ofertas.py` y `lanzar-trabajador.ps1`: cola de ofertas y una sesion de Claude por oferta.
  - `gerente/`: la torre (panel en 127.0.0.1:8787), vigilante, autoresolutor y despertar.
  - `meta_ads.py`, `cuentas_meta.py`, `vigia-rechazos.py` y `blindaje_meta.py`: Meta por API oficial.
  - `telegram*.py`: avisos y reporte de las 06:00.
  - `clarity/`, `aov_diario.py` y `upsells-ab-diario.ps1`: mejora diaria de landing y ticket.
  - Atencion al cliente y contracargos: `*-diario.ps1` con su `.prompt.md`.
  - `salud-tareas.py`, `autorreparar.py` y `reintentar.py`: lo que corre solo se arregla solo.

## Flujo de una oferta
"investiga X" (valida con datos) -> "modela X + link" o "lanza X" (oferta, ebook, landing de 8 bloques, 5 bumps, 4 upsells y 4 downsells, pixel y CAPI, Clarity, creativos, campana 1-1-3 a 15 USD) -> auditores aprueban -> meta-vigia hasta que los anuncios queden aprobados -> el bot decide cada noche -> la ganadora se replica sola en 5 mercados -> ampliacion de idioma -> renovaciones.

## Lecciones caras (leer antes de tocar Meta)
- No hacer miles de cambios en un dia: 3.038 cambios y 407 rechazos tumbaron cuentas y pagina (16-17/12). Maximo ~200 anuncios activos por pagina. 5 o mas rechazos en un dia = frenar.
- Nunca Whop como tarjeta en Meta. Solo API oficial: nada de navegador por script en Facebook.
- Las ventas reales son las de Impultienda. Meta solo da el gasto.

Contenido de origen: parte del kit base es de Lautaro Cuvalo (2docerebro); el resto lo construyeron Franco y Claude.
