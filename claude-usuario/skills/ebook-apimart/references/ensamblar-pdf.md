# Ensamblar el PDF del ebook

Las paginas ya renderizadas (PNG, una por pagina, en orden) se juntan en un PDF.
Requiere Pillow y pypdf. Instalar solo si faltan (`py -3 -m pip install pillow pypdf`).

```python
# py -3 ensamblar_pdf.py <carpeta_render> <salida.pdf>
import io
import sys
from pathlib import Path

from PIL import Image
from pypdf import PdfReader, PdfWriter

carpeta, salida = Path(sys.argv[1]), sys.argv[2]
paginas = sorted(p for p in carpeta.iterdir() if p.suffix.lower() == ".png")
if not paginas:
    sys.exit(f"No hay PNG en {carpeta}")

writer = PdfWriter()
for ruta in paginas:
    buf = io.BytesIO()
    Image.open(ruta).convert("RGB").save(buf, format="PDF", resolution=150)
    buf.seek(0)
    writer.add_page(PdfReader(buf).pages[0])

writer.add_metadata({"/Title": Path(salida).stem})
with open(salida, "wb") as f:
    writer.write(f)
print(f"PDF: {salida} ({len(paginas)} paginas)")
```

## Notas
- Los nombres de archivo llevan prefijo de orden: `p001_portada.png`, `p002_indice.png`, etc.
- No usar el script de Higgsfield tal cual: tenia metadatos de otro libro ("La Mundialera") y su instalacion usaba `--break-system-packages`, que no aplica en Windows.
- Despues de armar el PDF, abrirlo y revisar cada pagina. Un "PDF listo" del script no prueba que este bien.
