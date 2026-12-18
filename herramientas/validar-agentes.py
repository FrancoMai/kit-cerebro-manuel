"""Valida que cada .claude/agents/*.md tenga frontmatter YAML valido (name, description).
Un ':' sin comillas en description rompe el YAML y el agente NO carga (pasó 2026-11-09).
Uso: py -3 ~/herramientas/validar-agentes.py   -> exit 1 si alguno falla."""
import glob, os, sys, yaml
d = os.path.expanduser('~/cerebro/.claude/agents')
mal = 0
for f in sorted(glob.glob(os.path.join(d, '*.md'))):
    s = open(f, encoding='utf-8').read().replace('\r\n', '\n')
    try:
        y = yaml.safe_load(s.split('---\n', 2)[1])
        assert y.get('name') and y.get('description')
        assert y['name'] == os.path.basename(f)[:-3]
        assert 'atencion' in f or 'consultar-cerebro' in s, 'sin Paso 0 consultar-cerebro'
    except Exception as e:
        mal += 1
        print('FALLA', os.path.basename(f), str(e)[:100])
print('agentes ok' if not mal else '%d agente(s) roto(s)' % mal)
sys.exit(1 if mal else 0)
